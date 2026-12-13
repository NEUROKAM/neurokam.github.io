"""Rendu des vignettes sociales depuis les ressources officielles locales."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import base64,shutil
def url(file):
    p=Path('assets')/file
    return 'data:image/'+p.suffix[1:]+';base64,'+base64.b64encode(p.read_bytes()).decode()
logo=url('logo-officiel.png')
dest=Path('assets/og')
dest.mkdir(exist_ok=True)
portrait='images/team/siambo-klay-romi-founder.webp'
topics=[
 ('index','La neurologie accessible à tous, partout.','Making neurological knowledge accessible to everyone, everywhere.','care_accueil.webp'),
 ('promoteur','SIAMBO Cunadi Klay Romi','SIAMBO Cunadi Klay Romi',portrait if Path('assets',portrait).exists() else 'logo-officiel.png'),
 ('prototype','Le prototype Android 2.0','Android 2.0 prototype','ecrans/accueil.webp'),
 ('langues','NEUROKAM Multilingue','Multilingual NEUROKAM','care_communication.webp'),
 ('partenaires','Partenariats et engagement social','Partnerships and social impact','care_savoirs.webp'),
 ('media-kit','Media Kit 2027','2027 Media Kit','care_accueil.webp'),
 ('actualites','Actualités et vie du projet','News and project updates','accompagnement_avc.webp'),
 ('investisseurs','Investisseurs et jurys','Investors and review panels','comprendre_avc.webp')]
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=shutil.which('chromium'))
    page=browser.new_page(viewport={'width':1200,'height':630})
    for k,fr,en,file in topics:
        for lang,h in [('fr',fr),('en',en)]:
            sub='Santé numérique · Burkina Faso' if lang=='fr' else 'Digital health · Burkina Faso'
            if k=='promoteur':sub='Promoteur principal' if lang=='fr' else 'Founder and Project Lead'
            page.set_content(f"""<style>
body{{margin:0;background:#061f37;color:white;font:700 30px system-ui}}
header{{position:absolute;left:64px;top:54px;display:flex;align-items:center;gap:16px;letter-spacing:2px}}
header img{{width:76px;border-radius:18px;background:white}}
main{{position:absolute;left:64px;top:154px;width:592px;height:335px;display:flex;align-items:center;font-size:{54 if len(h)>45 else 62}px;line-height:1.12;letter-spacing:-2px}}
footer{{position:absolute;bottom:60px;left:64px;color:#66e6c7}}
aside{{position:absolute;right:60px;top:54px;width:453px;height:522px;display:grid;place-items:center;border-radius:38px;background:#094965}}
aside img{{max-width:100%;max-height:510px;border-radius:30px}}
</style><header><img src="{logo}"> NEUROKAM</header><main>{h}</main><footer>{sub}</footer>
<aside><img style="{'clip-path:inset(12% 0 0 round 24px)' if k=='prototype' else ''}" src="{url(file)}"></aside>""")
            assert page.evaluate('document.querySelector("main").scrollHeight<=335 && [...document.images].every(x=>x.naturalWidth)')
            page.screenshot(path=str(dest/f'{k}-{lang}.jpg'),quality=85)
