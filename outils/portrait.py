"""Préparer les copies techniques du portrait après accord. Original hors du dépôt."""
from pathlib import Path
import subprocess,sys,re

source=Path(sys.argv[1]).resolve(strict=True)
assert Path.cwd().resolve() not in source.parents
assert source.suffix.lower() in {'.jpg','.jpeg','.png'}
folder=Path('assets/images/team')
folder.mkdir(parents=True,exist_ok=True)
stem='siambo-klay-romi-'
copies=[]
for key,width in [('thumbnail',180),('portrait',420),('founder',1000)]:
    target=folder/(stem+key+'.webp')
    subprocess.run(['convert',str(source),'-auto-orient','-resize',str(width)+'x>','-strip','-define','webp:lossless=true',str(target)],check=True)
    assert target.stat().st_size<400000
    w,h=map(int,subprocess.check_output(['identify','-format','%w %h',str(target)]).split())
    copies.append((target,w,h))
assert len({w for _,w,_ in copies})==3,'Source de largeur insuffisante'
for root in [Path('.'),Path('en')]:
    prefix='../' if root.name=='en' else ''
    srcset=', '.join(f'{prefix}{file} {width}w' for file,width,height in copies)
    image=f'<img class="portrait" width="{w}" height="{h}" alt="SIAMBO Cunadi Klay Romi" src="{prefix}{copies[1][0]}" srcset="{srcset}" sizes="(max-width: 760px) 220px, 330px" loading="lazy">'
    for page in ['index','promoteur','projet','presse']:
        path=root/(page+'.html')
        text=path.read_text()
        assert text.count('<div class="founder">')==1
        path.write_text(re.sub(r'<div class="founder">(?:<img class="portrait"[^>]*>)?', '<div class="founder">'+image,text))
path=Path('assets/contenus.js')
path.write_text(re.sub("photo: '[^']*', linkedin:", "photo: 'images/team/siambo-klay-romi-portrait.webp', linkedin:",path.read_text(),count=1))
