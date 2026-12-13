"""Mettre à jour les URL des dépendances sans changer les chemins publics."""
from pathlib import Path
from hashlib import sha256
import re
import sys

def version(match):
    path = Path(match[1])
    return f'{path}?v={sha256(path.read_bytes()).hexdigest()[:12]}'

for page in [*Path('.').glob('*.html'), *Path('en').glob('*.html')]:
    html = page.read_text()
    updated = re.sub(r'(assets/(?:site\.css|site\.js|contenus\.js))(?:\?v=[a-f0-9]+)?', version, html)
    if updated != html:
        if '--check' in sys.argv:
            sys.exit(f'{page} – exécuter python3 outils/versions.py')
        page.write_text(updated)
