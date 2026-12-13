"""Sources A4 et web. Générer hors du dépôt, vérifier puis intégrer après accord."""
from pathlib import Path
from playwright.sync_api import sync_playwright
from html import escape
import sys,base64,mimetypes
root=Path(__file__).resolve().parents[1]
out=Path(sys.argv[1]).resolve()
assert root not in [out,*out.parents], 'Choisir un dossier hors du dépôt'
out.mkdir(exist_ok=True,parents=True)
draft='--epreuve' in sys.argv
def picture(file):
    path=root/'assets'/file
    return 'data:'+mimetypes.guess_type(file)[0]+';base64,'+base64.b64encode(path.read_bytes()).decode()
style="""
@page{size:A4;margin:0}
*{box-sizing:border-box}body{margin:0;font:16px/1.52 system-ui;color:#06233b;background:#dce9ed}
section{max-width:210mm;margin:16px auto;background:white;padding:16mm;position:relative}
header,footer{display:flex;justify-content:space-between;gap:12px;font-size:14px;letter-spacing:1px;font-weight:700}
header{border-bottom:3px solid #12b7a2;padding-bottom:14px}
footer{margin-top:36px}
h1,h2{font-size:clamp(30px,5vw,39px);line-height:1.1;letter-spacing:-.04em}
h1{font-size:clamp(31px,6vw,49px)}
h3{margin:0;font-size:21px}
p{margin:6px 0 15px}
article,li{border-left:4px solid #0a998a;padding:10px 16px;background:#edf7f6;margin:14px 0;color:#06233b}
article p{margin-bottom:0}
svg{width:32px;vertical-align:middle;margin-right:14px;stroke:#00776e;fill:none;stroke-width:1.6}
section:nth-child(4n+1){background:#06233b;color:white}
a{color:inherit;overflow-wrap:anywhere}
ul,figure{padding:0;margin:0;display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
li{list-style:none;font-size:16px;margin:0}strong{display:block;color:#006960;font-size:36px}
img{width:100%;max-height:335px;object-fit:contain;margin:20px 0;border-radius:14px}
figure img{border:6px solid #152938}figcaption{font-size:15px}
.logo{width:150px;max-height:100px}
aside{background:#006960;color:white;padding:20px;margin-top:22px;border-radius:8px}
@media screen and (max-width:680px){section{padding:24px}ul,figure{grid-template-columns:1fr}header,footer{flex-wrap:wrap}}
@media print{section{margin:0;width:210mm;height:296mm;break-after:page}section:last-child{break-after:auto}footer{position:absolute;bottom:14mm;left:16mm;right:16mm}}
"""
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=__import__('shutil').which('chromium'))
    a=b.new_page(viewport={'width':1100,'height':1200})
    for lang in ['fr','en']:
        def t(fr,en):return fr if lang=='fr' else en
        def read(page):
            a.goto('http://127.0.0.1:8081/'+t('','en/')+page+'.html')
        def get(sel):return a.locator(sel).first.inner_html()
        def articles(sel='main .grid article'):return a.locator(sel).evaluate_all('els=>els.map(e=>e.outerHTML)')
        pages=[]
        def page(title,html,call=''):
            pages.append('<h2>'+title+'</h2>'+html+('<aside>'+call+'</aside>' if call else ''))
        read('index')
        c=a.evaluate('contenus')
        if not draft:
            assert (root/'assets/logo-officiel.png').exists() and c['captures'], 'Logo ou captures manquants'
        logo='' if draft else '<img class="logo" alt="NEUROKAM" src="'+picture('logo-officiel.png')+'">'
        pages.append(logo+'<h1>'+get('.hero h1')+'</h1><p>'+get('.hero strong')+'</p><img alt="" src="'+picture('soins.webp')+'"><p>'+t('Illustration générée par IA · Personnages fictifs','AI-generated illustration · Fictional people')+'</p>')
        intro=get('.hero p')
        read('projet')
        page(t('Une initiative africaine','An African initiative'),'<p>'+intro+'</p><p>'+get('#apropos p')+'</p>',t('Notre point de départ est la vie quotidienne des familles entre deux consultations.','Our starting point is daily family life between appointments.'))
        page(t('Pourquoi la proximité compte','Why community care matters'),t('<p>En neurologie, les questions continuent après la consultation. Qui appeler si un signe réapparaît ? Comment expliquer à un proche les consignes reçues ?</p><p>Dans des contextes africains multilingues, la langue de consultation peut différer de celle de la famille. Le coût des données et la disponibilité du réseau peuvent aussi limiter la consultation de ressources en ligne.</p>','<p>Neurological care raises questions long after an appointment. Who should be called if symptoms recur? How can instructions be explained to relatives?</p><p>In multilingual African communities, families may speak a different language at home. Data costs and intermittent connectivity can also limit access to online resources.</p>')+'<a href="https://www.who.int/publications/i/item/9789240076624">'+t('Pour approfondir · Plan mondial de l’OMS sur les troubles neurologiques','Further reading · WHO global action plan on neurological disorders')+'</a>',t('Le pilote devra vérifier ces besoins localement avant toute extension.','The pilot should assess these needs locally before any expansion.'))
        page(t('Mission, vision et valeurs','Mission, vision and values'),''.join(articles('#apropos article')))
        domains=articles('#domaines article')
        access=articles('#innovations article')
        read('prototype')
        page(get('h1'),'<p>'+get('.intro p')+'</p><h3>'+get('main section h2')+'</h3>'+''.join(articles()),t('Le prototype ne remplace pas une consultation médicale.','The prototype does not replace medical care.'))
        gallery=''
        for item in c['captures'][:3]:
            gallery+='<div><img alt="" src="'+picture(item['file'])+'"><figcaption>'+escape(item[lang])+'</figcaption></div>'
        page(t('Le prototype en images','Inside the prototype'),'<figure>'+gallery+'</figure>' if gallery else t('Épreuve réservée à la mise en page. Insérer uniquement les captures validées.','Layout proof only. Insert approved screenshots only.'),t('La démonstration doit permettre aux partenaires de discuter des usages et des priorités du pilote.','The demonstration is intended to help partners discuss use cases and pilot priorities.'))
        page(t('Prévention et éducation','Prevention and education'),''.join(domains[:3]))
        page(t('Accompagnement et inclusion','Support and inclusion'),''.join(domains[3:]))
        page(t('Accessibilité et réseau limité','Accessibility and limited connectivity'),''.join(access))
        read('langues')
        page(get('h1'),'<p>'+get('.intro p')+'</p>'+''.join(articles()))
        read('equipe')
        page(t('Une démarche collective','A collective effort'),'<h3>'+get('.lead h2')+'</h3><p>'+get('.lead p')+'</p><h3>'+get('.collective h2')+'</h3><p>'+get('.collective p')+'</p>',t('Axes de travail · Contenus, relecture médicale, adaptation locale et préparation du pilote.','Work areas · Content, medical review, local adaptation and pilot preparation.'))
        read('impact')
        page(get('h1'),'<p>'+get('.intro p')+'</p>'+''.join(articles()))
        page(get('#route h2'),'<p>'+get('#route p')+'</p><ul>'+get('.metrics')+'</ul>',get('#impact p'))
        read('partenaires')
        page(get('h1'),'<p>'+get('.intro p')+'</p>'+''.join('<p><b>'+x.inner_text()+'</b> · '+y.inner_text()+'</p>' for x,y in zip(a.locator('main .grid h3').all()[:6],a.locator('main .grid p').all()[:6])))
        page('Contact','<p>'+escape(c['ville'])+'</p>'+''.join('<article><a href="'+escape(x.get_attribute('href'))+'">'+escape(x.inner_text())+'</a></article>' for x in a.locator('footer .coord a').all()[:4]),t('Proposez un partenariat, demandez une démonstration ou rejoignez le programme multilingue. Ne transmettez aucune donnée médicale personnelle.','Propose a partnership, request a demonstration or join the multilingual programme. Do not send personal medical information.'))
        status=t('ÉPREUVE · NE PAS DIFFUSER','DRAFT · DO NOT DISTRIBUTE') if draft else t('Catalogue institutionnel','Institutional catalogue')
        doc=f'<!doctype html><html lang="{lang}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>NEUROKAM · {status}</title><style>{style}</style><main>'
        for n,body in enumerate(pages,1):
            doc+=f'<section><header><b>NEUROKAM</b>{status}</header>{body}<footer>NEUROKAM · Burkina Faso <span>{n:02} / {len(pages)}</span></footer></section>'
        html=out/f'catalogue-{lang}.html'
        html.write_text(doc+'</main></html>')
        a.goto("about:blank")
        a.set_content(html.read_text())
        a.emulate_media(media='print')
        assert a.evaluate("Array.from(document.images).every(i=>i.naturalWidth>0)")
        assert a.evaluate("Array.from(document.querySelectorAll('footer')).every(f=>f.previousElementSibling.getBoundingClientRect().bottom<f.getBoundingClientRect().top)")
        a.pdf(path=str(html.with_suffix('.pdf')),prefer_css_page_size=True,print_background=True)
