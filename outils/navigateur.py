"""Lancer le serveur local 8081 puis python3 outils/navigateur.py chemin/axe.min.js."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import sys, shutil

base = 'http://localhost:8081/'
files = [*Path('.').glob('*.html'), *Path('en').glob('*.html'), *Path('assets').glob('*.html')]
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=shutil.which('chromium'))
    a = browser.new_page(reduced_motion='reduce')
    errors = []
    a.set_default_timeout(8000)
    a.on('pageerror', lambda e: errors.append(str(e)))
    a.on('response', lambda r: errors.append(r.url) if r.status >= 400 else None)
    for path in files:
        a.goto(base + str(path))
        for width in [320,360,390,768,1024,1101,1440]:
            a.set_viewport_size(dict(width=width,height=850))
            assert a.evaluate('document.documentElement.scrollWidth<=innerWidth'), (path,width)
            if width == 360 and a.locator('#menu').count():
                a.focus('#menu')
                a.keyboard.press('Enter')
                assert a.is_visible('nav')
                a.keyboard.press('Escape')
                assert not a.is_visible('nav')
        if a.locator('.lang').count():
            other = path.name if path.parent.name=='en' else 'en/'+path.name
            assert a.locator('.lang').evaluate('e=>e.href') == base+other
            assert a.locator('footer a[href^="tel:"]').count()==1
            assert a.evaluate("""[...document.querySelectorAll('[data-request],[data-requests] a[href^="mailto"]')].every(a=>a.href.startsWith('mailto:') && new URL(a.href).searchParams.has('subject'))""")
        if path.name == 'prototype.html':
            assert a.locator('.gallery button').count()==11
            a.locator('.gallery button').first.click()
            a.keyboard.press('ArrowRight')
            assert '2 / 11' in a.inner_text('dialog')
            a.keyboard.press('Escape')
            assert not a.is_visible('dialog')
        a.add_script_tag(path=sys.argv[1])
        issues=a.evaluate("""async()=> (await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21aa','wcag22aa']}})).violations.map(v=>[v.id,v.nodes[0].target])""")
        assert not issues,(path,issues)
    assert not errors,errors
    print(len(files),'pages, navigation et axe OK')
