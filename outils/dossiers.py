"""Lancer depuis la racine avec ReportLab, Pillow et DejaVu Sans."""
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics as fonts
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
import io,subprocess,functools
@functools.lru_cache(None)
def encoded(file):
    if str(file).endswith(".png"):return ImageReader(str(A/file))
    return ImageReader(io.BytesIO(subprocess.check_output(["convert",str(A/file),"-strip","-quality","89","jpeg:-"])))
A=Path('assets')
portrait=A/'images/team/siambo-klay-romi-founder.webp'
for name,file in [('B','DejaVuSans-Bold'),('R','DejaVuSans')]:
    fonts.registerFont(TTFont(name,'/usr/share/fonts/truetype/dejavu/'+file+'.ttf'))
navy,green,mint,white,pale=map(HexColor,['#06233b','#00685e','#68e7ca','#ffffff','#e6f5f3'])
def box(x,y,w,h,col,r=0):
    c.setFillColor(col)
    c.roundRect(x,y,w,h,r,fill=1,stroke=0)
def words(x,y,txt,size,col,font='B',width=805):
    c.setFillColor(col)
    c.setFont(font,size)
    for line in simpleSplit(txt,font,size,width):
        c.drawString(x,y,line)
        y-=size*1.36
    return y
def pic(file,x,y,w,h):
    c.drawImage(encoded(file),x,y,w,h,mask='auto',preserveAspectRatio=True)
def device(file,x):
    box(x-6,91,174,299,navy,13)
    c.saveState()
    p=c.beginPath()
    p.rect(x,97,162,285)
    c.clipPath(p,stroke=0)
    pic('ecrans/'+file+'.webp',x,97,162,324)
    c.restoreState()
for i,lang in enumerate(['fr','en']):
    t=lambda fr,en:(fr,en)[i]
    data={}
    for line in Path('outils/dossiers.txt').read_text().splitlines():
        row=line.split('|')
        data[row[0]]=row[1+i],row[3+i]
    for slug,kind,sequence in [
        ('media-kit','Media Kit 2027','cover solution problem beta access language team model channels levels ethics contact'),
        ('investisseurs',t('Investisseurs et jurys','Investors and review panels'),'cover problem solution beta language access model team pilot road needs contact')]:
        c=canvas.Canvas(str(A/f'{slug}-{lang}.pdf'),pagesize=(900,540),lang=lang)
        c.setTitle('NEUROKAM | '+kind)
        c.setAuthor('NEUROKAM')
        for n,key in enumerate(sequence.split(),1):
            title,body=data[key]
            dark=key in ['cover','contact','model']
            fg,accent=(white,mint) if dark else (navy,green)
            box(0,0,900,540,navy if dark else white)
            box(46,452,48,48,white,10)
            pic('logo-officiel.png',46,452,48,48)
            words(106,470,'NEUROKAM',18,fg)
            words(550,470,kind,15,accent)
            side=key in ('beta','language','team','access','cover','problem','solution')
            width=435 if side else 780
            y=words(48,371,title,32,fg,width=width)
            y=words(48,y-12,body,18,fg,'R',width)
            assert y>49,(key,y)
            if key=='beta':
                device('accueil',514)
                device('affichage',706)
            elif key=='language':
                device('langues',610)
            elif key=='team' and portrait.exists():
                pic(portrait.relative_to(A),536,76,296,333)
            elif side:
                image={'cover':'care_accueil','access':'care_communication','problem':'accompagnement_avc','solution':'care_savoirs'}.get(key,'logo-officiel')
                pic(image+('.png' if key=='team' else '.webp'),504,94,350,284)
            elif key=='contact':
                words(48,158,'siamboklay1@gmail.com     /     +226 72 03 25 99',21,mint)
                words(48,111,'Bobo-Dioulasso, Burkina Faso',17,white)
                c.linkURL('mailto:siamboklay1@gmail.com',(48,150,330,185))
            else:
                labels={
                    'model':t('Organisations|Programmes financés|Accès gratuit','Organisations|Funded programmes|Free access'),
                    'channels':t('Site internet|Ateliers|Bilans','Website|Workshops|Reports'),
                    'levels':t('Soutien|Bronze|Argent|Stratégique','Supporter|Bronze|Silver|Strategic'),
                    'ethics':t('Déclarer|Examiner|Autoriser','Disclose|Review|Approve'),
                    'pilot':t('Observer|Écouter|Corriger','Observe|Listen|Improve'),
                    'road':t('Consolidation|Pilote|Évaluation','Consolidation|Pilot|Evaluation'),
                    'needs':t('Technologie|Langues|Recherche','Technology|Languages|Research')
                }[key].split('|')
                for j,label in enumerate(labels):
                    step=812/len(labels)
                    x=48+j*step
                    box(x,96,step-20,82,pale,10)
                    words(x+12,145,f'0{j+1}',13,green)
                    words(x+12,116,label,16,navy)
            box(48,60,800,1,accent)
            words(48,30,'neurokam.github.io',13,accent)
            c.linkURL('https://neurokam.github.io/'+t('','en/')+slug+'.html',(48,20,215,50))
            words(355,30,t('Édition publique','Public edition')+'   /   3.1   /   2026-12-13',12,fg,'R')
            words(785,30,f'{n:02} / 12',12,fg)
            c.showPage()
        c.save()
