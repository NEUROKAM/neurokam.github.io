"""Comparer les fichiers publics servis avec une révision Git locale déjà déployée."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from subprocess import check_output, CalledProcessError
from argparse import ArgumentParser

parser = ArgumentParser(description=__doc__)
parser.add_argument('revision', nargs='?', default='HEAD')
revision = check_output(['git','rev-parse','--verify','--end-of-options',parser.parse_args().revision+'^{commit}'],text=True).strip()
paths = check_output(['git','ls-tree','-r','--name-only',revision],text=True).splitlines()
paths = [p for p in paths if p.endswith('.html') or p.startswith('assets/') or p in ('robots.txt','sitemap.xml')]

def inspect(path):
    content = check_output(['git','show',revision+':'+path])
    url = 'https://neurokam.github.io/' + path.removesuffix('index.html')
    for suffix in ('', '?v='+sha256(content).hexdigest()[:12]):
        try:
            data = check_output(['curl','--max-time','25','-fsS',url+suffix])
        except CalledProcessError:
            continue
        if data == content:
            return 'cache possible' if suffix else 'identique'
    return 'différent ou inaccessible'

with ThreadPoolExecutor(max_workers=5) as pool:
    results = list(pool.map(inspect,paths))
for path,status in zip(paths,results):
    if status != 'identique':
        print(path,status)
print(revision, results.count('identique'), '/', len(paths), 'fichiers identiques sans paramètre')
if not paths or set(results) != {'identique'}:
    raise SystemExit(1)
