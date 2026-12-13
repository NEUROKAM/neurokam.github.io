"""Contrôle statique sans dépendances. Exécuter depuis la racine."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse, urljoin
from xml.etree import ElementTree
import re, json, subprocess

class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.tags = []
        self.feed(path.read_text())

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))

root = 'https://neurokam.github.io/'
urls = {e[0].text for e in ElementTree.parse('sitemap.xml').getroot()}
paths = [*Path('.').glob('*.html'), *Path('en').glob('*.html'), *Path('assets').glob('*.html')]
titles = set()
seen = set()
for path in paths:
    page = Page(path)
    raw = path.read_text()
    title = re.search('<title>(.*?)</title>', raw)[1]
    assert title not in titles, path
    titles.add(title)
    canonical = root + str(path).replace('index.html','')
    if path.name != '404.html':
        seen.add(canonical)
        assert sum(tag == 'h1' for tag,a in page.tags) == 1, path
        assert any(a.get('rel')=='canonical' and a.get('href')==canonical for tag,a in page.tags), path
        assert any(a.get('name')=='description' and a.get('content') for tag,a in page.tags), path
        assert {a['hreflang'] for tag,a in page.tags if 'hreflang' in a} == {'fr','en'}, path
        assert any(a.get('property')=='og:url' and a.get('content')==canonical for tag,a in page.tags), path
        if path.parent.name != 'assets':
            assert Path(path.name).exists() and Path('en',path.name).exists()
            assert json.loads(re.search('application/ld\\+json">(.*?)</script>',raw)[1])['url']==canonical
    for tag,a in page.tags:
        if tag=='img':
            assert 'alt' in a, path
        link = a.get('href') or a.get('src')
        if not link:
            continue
        dest = urlparse(urljoin(canonical,link))
        assert dest.scheme in ('https','tel','mailto'), link
        if dest.netloc!='neurokam.github.io':
            continue
        target = Path(dest.path.lstrip('/'))
        if target.is_dir():
            target /= 'index.html'
        assert target.is_file(), (path,link)
        if dest.fragment:
            assert f'id="{dest.fragment}"' in target.read_text(), (path,link)
assert seen == urls, seen ^ urls
for path in Path('assets').rglob('*'):
    if path.is_file():
        assert path.stat().st_size < (2000000 if path.suffix=='.pdf' else 400000), path
for js in Path('assets').glob('*.js'):
    subprocess.run(['node','--check',js],check=True)
print(len(paths),'pages vérifiées')

# Toutes les rubriques partagent la navigation de l'accueil de leur langue.
def navigation(source):
    return re.findall('href="([^"]+)"',re.search('<nav id="nav">(.*?)</nav>',source,re.S)[1])

for fr in Path('.').glob('*.html'):
    if fr.name=='404.html':
        continue
    for directory,lang in [(Path('.'),'fr'),(Path('en'),'en')]:
        path=directory/fr.name
        raw=path.read_text()
        assert navigation(raw)==navigation((directory/'index.html').read_text()),path
        assert f'<html lang="{lang}">' in raw,path
        assert f'href="{("en/" if lang=="fr" else "../")+fr.name}"' in raw,path
        image=re.search('property="og:image" content="([^"]+)"',raw)[1]
        assert image.startswith(root) and Path(image.removeprefix(root)).is_file(),image
        if path.name=='index.html':
            assert raw.split('id="faq"',1)[1].count('<summary>')==14
        if path.name=='promoteur.html':
            assert raw.count('<blockquote>')==1 and 'Sourô Sanou' in raw
from zipfile import ZipFile
for lang in ['fr','en']:
    with ZipFile(f'assets/kit-presse-{lang}.zip') as archive:
        assert not archive.testzip()
        assert set(archive.namelist())=={'NEUROKAM.txt','NEUROKAM.jpg','logo-officiel.png'}
    for kind in ['media-kit','investisseurs','catalogue']:
        data=Path(f'assets/{kind}-{lang}.pdf').read_bytes()
        assert data.startswith(b'%PDF') and data.strip().endswith(b'%%EOF')

# Conserver l’édition identique pour les deux langues, y compris les catalogues.
for path in paths:
    raw = path.read_text()
    assert '3.1' in raw and '3.0' not in raw, path
    if path.name=='404.html' or path.parent.name=='assets':
        continue
    footer = raw.split('<footer>')[1].split('</footer>')[0]
    template = (path.parent/'index.html').read_text().split('<footer>')[1].split('</footer>')[0]
    assert footer.replace('aria-current="page" ','') == template, path
    assert 'Version 3.1' in footer, path
    if path.name=='prototype.html':
        assert 'class="phones" href="#media"' in raw
    if path.name=='index.html':
        assert '<blockquote>' in raw and 'href="promoteur.html"' in raw
assert 'v3.0' not in Path('assets/site.js').read_text()
