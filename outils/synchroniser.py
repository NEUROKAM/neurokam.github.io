"""Répercuter les programmes et la frise en HTML statique dans les deux langues."""
from html import escape
from pathlib import Path
import re,json,sys

source=Path('outils/programmes.json')
data=json.loads(source.read_text())
def appliquer(path, pattern, valeurs):
    texte=path.read_text()
    it=iter(valeurs)
    resultat,n=re.subn(pattern,lambda m:m[1]+escape(next(it),quote=False)+m[2],texte)
    assert n==len(valeurs),path
    if '--check' in sys.argv:
        assert texte==resultat, path
    else:
        path.write_text(resultat)

for langue,racine in [('fr',Path('.')),('en',Path('en'))]:
    for cle in ['prevention','education','readaptation','inclusion','langues']:
        fiche=data[langue][cle]
        for page in ['index','programmes']:
            appliquer(racine/(page+'.html'),f'(<a href="{cle}.html">[^<]* →</a></h3><p>)[^<]*(</p>)',[fiche['probleme']])
        page=racine/(cle+'.html')
        if cle!='langues':
            appliquer(page,'(<h1>[^<]+</h1><p>)[^<]*(</p>)',[fiche['probleme']])
            appliquer(page,'(<meta (?:name="description"|property="og:description") content=")[^"]*(">)',[fiche['probleme'].replace('"','&quot;')]*2)
        for h,p in fiche['details'].items():
            appliquer(page,'(<h3>'+re.escape(h)+'</h3><p>)[^<]*(</p>)',[p])
    appliquer(racine/'impact.html','(<li><h3>)[^<]*(</h3><p>)',list(data[langue]['phases']))
    appliquer(racine/'impact.html','(<li><h3>[^<]+</h3><p>)[^<]*(</p>)',list(data[langue]['phases'].values()))
