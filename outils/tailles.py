"""Actualiser les poids des dossiers après régénération des PDF."""
from pathlib import Path
import re
for root,lang in [(Path('.'),'fr'),(Path('en'),'en')]:
    for name in ['ressources','investisseurs','media-kit']:
        path=root/(name+'.html')
        def change(m):
            size=(Path('assets')/m[2]).stat().st_size//1024
            return str(size)+m[1]
        path.write_text(re.sub(r'\d+( KiB</p><div class="actions"><a href="(?:\.\./)?assets/((?:investisseurs|media-kit)-[a-z]+\.pdf)")',change,path.read_text()))
