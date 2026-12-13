const menu = document.querySelector('#menu')
const nav = document.querySelector('nav')
function toggle(open) {
  menu.setAttribute('aria-expanded',open)
  nav.classList.toggle('open',open)
  menu.textContent = open ? '×' : '☰'
  if(open) nav.querySelector("a").focus()
}
menu.onclick = () => toggle(!nav.classList.contains('open'))
document.addEventListener('keydown',e=>{
  if(e.key==='Escape' && nav.classList.contains('open')) {toggle(false); menu.focus()}
})
const fr = document.documentElement.lang==='fr'
document.documentElement.classList.add('js')
const c=contenus
const label=item=>fr?item.fr:item.en
const https=url=>{
  try{return new URL(url).protocol==='https:'}catch{return false}
}
const local=file=>typeof file==='string' && /^[a-z0-9][a-z0-9_./-]*$/i.test(file) && !file.includes('..')
const translated=item=>Boolean(item?.fr?.trim() && item?.en?.trim())
const asset=file=>new URL(file,document.querySelector('script').src).href
function add(parent,tag,text){
  const el=document.createElement(tag)
  if(text) el.textContent=text
  parent.append(el)
  return el
}
function block(id,title){
  const section=add(document.getElementById(id),'section')
  const wrap=add(section,'div')
  wrap.className='wrap'
  add(wrap,'h2',title)
  return wrap
}
function button(el,text,url){
  const a=add(el,'a',text)
  a.href=url
  a.className='btn'
  return a
}
if(https(c.formulaire) && document.querySelector('#apply')){
  const el=document.querySelector('#apply')
  el.replaceChildren()
  button(el,fr?'Rejoindre NEUROKAM Multilingue':'Join Multilingual NEUROKAM',c.formulaire)
}
/* THEMES */
const themes={
  accueil:[['Accueil et navigation','Un point de départ lisible aide un aidant à retrouver une information avec un proche, même lorsqu’ils partagent un téléphone.'],['Home and navigation','A clear starting point can help caregivers find information with a relative, including on a shared phone.']],
  prevention:[['Prévention neurologique','Des repères concrets peuvent aider les familles à préparer leurs questions lors d’une consultation de prévention.'],['Neurological prevention','Practical guidance can help families prepare questions for a preventive care visit.']],
  avc:[['Sensibilisation aux AVC','Des mots familiers pour parler des signes d’alerte peuvent aider l’entourage à comprendre pourquoi il faut appeler les secours sans délai.'],['Stroke awareness','Familiar words for warning signs can help relatives understand why they need to contact emergency services immediately.']],
  epilepsie:[['Épilepsie','Une explication accessible des crises peut ouvrir le dialogue avec les proches et aider à combattre les préjugés.'],['Epilepsy','An accessible explanation of seizures can encourage conversations with relatives and help challenge stigma.']],
  carnet:[['Carnet de soins','Un repère personnel peut aider à préparer les échanges avec un soignant entre les consultations.'],['Care notebook','A personal record can help people prepare for conversations with clinicians between appointments.']],
  aidants:[['Patients et aidants','Des informations partagées facilitent la préparation du retour à domicile et la répartition du soutien familial.'],['Patients and caregivers','Shared information can help families prepare for the return home and divide care tasks.']],
  readaptation:[['Réadaptation','Entre deux rendez-vous parfois éloignés, les familles ont besoin de repères pour discuter des consignes avec les soignants.'],['Rehabilitation','When appointments are far apart, families need practical prompts to discuss care instructions with professionals.']],
  inclusion:[['Inclusion et accessibilité','Adapter la lecture et les modes de consultation vise à mieux inclure les personnes en situation de handicap.'],['Inclusion and accessibility','Adapting reading and interaction options aims to include people with disabilities.']],
  langues:[['Langues locales','Des formulations comprises en famille peuvent rendre les messages de prévention plus utiles au quotidien, notamment en contexte multilingue.'],['Local languages','Wording understood across the family can make prevention advice more useful in multilingual communities.']],
  horsligne:[['Accès hors connexion','Pouvoir revoir une ressource sans réseau répond aux contraintes de couverture et de coût des données mobiles.'],['Offline access','Revisiting materials without a connection can address gaps in coverage and mobile data costs.']],
  autres:[['Autres usages documentés','Ces exemples offrent aux communautés et aux professionnels un support pour discuter de leurs besoins avant le pilote.'],['Other documented uses','These examples give communities and professionals a starting point for discussing needs before the pilot.']]
}
if(document.querySelector('#media')){
  if(c.captures.length){
    const box=block('media',fr?'Le prototype en images':'Inside the prototype')
    add(box,'p',fr?'Captures de la bêta Android 2.0 en français. Sélectionnez un écran pour l’agrandir. La barre supérieure de test a été masquée. En cas d’urgence, utilisez le numéro local des secours.':'Screenshots of the French Android 2.0 beta. Select a screen to enlarge it. The test header has been hidden. In an emergency, call your local emergency services.')
    const dialog=add(box,'dialog')
    dialog.setAttribute('aria-label',fr?'Agrandissement':'Enlarged view')
    add(dialog,'button',fr?'Fermer':'Close').onclick=()=>dialog.close()
    const large=add(dialog,'img'),caption=add(dialog,'p')
    caption.setAttribute('aria-live','polite')
    let current=0
    const ordered=[]
    function show(index){
      current=(index+ordered.length)%ordered.length
      const item=ordered[current]
      large.src=asset(item.file)
      large.alt=label(item)
      caption.textContent=(current+1)+' / '+ordered.length+' · '+label(item)
    }
    const topics=add(box,'div')
    topics.className='topics'
    for(const [key,copy] of Object.entries(themes)){
      const shots=c.captures.filter(item=>(item.theme||'autres')===key)
      if(!shots.length) continue
      const [heading,comment]=copy[fr?0:1]
      const group=add(topics,'article')
      add(group,'h3',heading)
      add(group,'p',comment)
      const gallery=add(group,'div')
      gallery.className='gallery'
      for(const item of shots){
        const index=ordered.push(item)-1
        const b=add(gallery,'button')
        const img=add(b,'img')
        img.alt=''
        img.width=720
        img.height=1440
        img.loading='lazy'
        img.src=asset(item.file)
        add(b,'span',label(item)+' ↗')
        b.onclick=()=>{show(index);dialog.showModal()}
      }
    }
    if(ordered.length>1){
      add(dialog,'button',fr?'Précédent':'Previous').onclick=()=>show(current-1)
      add(dialog,'button',fr?'Suivant':'Next').onclick=()=>show(current+1)
      dialog.onkeydown=e=>{
        if(e.key==='ArrowLeft') show(current-1)
        if(e.key==='ArrowRight') show(current+1)
      }
    }
  }
  if(https(c.video)) button(block('media',fr?'Démonstration':'Demonstration'),fr?'Voir la vidéo':'Watch video',c.video)
}
for(const [id,title,list] of [
  ['news',fr?'Actualités':'News',c.actualites.filter(i=>i.publie===true && /^\d{4}-\d{2}-\d{2}$/.test(i.date) && !isNaN(Date.parse(i.date)) && new Date(i.date).toISOString().slice(0,10)===i.date && i.date<=new Date().toISOString().slice(0,10) && translated(i.contenu) && translated(i.titre) && translated(i.categorie) && i.auteur && translated(i) && (!['partenariat','partnership'].includes(i.type)||i.confirme===true))],
  ['profiles',fr?'L’équipe en détail':'Team profiles',c.profils.filter(i=>i.publie===true && i.autorise===true && i.nom && translated(i))],
  ['documents',fr?'Centre de documentation':'Document centre',c.documents.filter(i=>i.autorise===true && i.publie===true && i.date && i.taille && i.version && i.langue && translated(i.description) && i.finalise===true && local(i.file) && translated(i))]
]){
  if(!list.length||!document.getElementById(id)) continue
  const grid=add(block(id,title),'div')
  grid.className='grid'
  if(id==='news'){
    list.sort((a,b)=>b.date.localeCompare(a.date))
    if(document.querySelector('.hero')) list.splice(3)
    if(list.length>5){
      const filter=document.createElement('label')
      filter.textContent=fr?'Filtrer par sujet ou catégorie':'Filter by topic or category'
      grid.before(filter)
      const field=add(filter,'input')
      field.type='search'
      field.oninput=()=>{for(const card of grid.children) card.hidden=!card.textContent.toLowerCase().includes(field.value.toLowerCase())}
    }
  }
  for(const item of list){
    const card=add(grid,'article')
    if(id==='documents'){
      add(card,'h3',label(item))
      add(card,'p',label(item.description))
      add(card,'p',[item.langue,item.version,item.date,item.file.split('.').pop().toUpperCase(),item.taille].join(' · '))
      button(card,fr?'Consulter':'Open',asset(item.file))
      button(card,fr?'Télécharger':'Download',asset(item.file)).download=''
      continue
    }
    if(item.photoAutorisee===true && local(item.photo)){
      const img=add(card,'img')
      img.src=asset(item.photo)
      img.alt=''
      img.loading='lazy'
    }
    if(id==='news' && item.sponsor) add(card,'small',(fr?'Soutenu par ':'Supported by ')+item.sponsor)
    add(card,'h3',item.nom||label(item.titre))
    if(id==='news') add(card,'p',[item.date,label(item.categorie),item.auteur].join(' · '))
    if(translated(item.contenu)) {
      const details=add(card,'details')
      add(details,'summary',fr?'Lire la suite':'Read more')
      add(details,'p',label(item.contenu))
    }
    add(card,'p',label(item))
    if(https(item.url)) button(card,fr?'En savoir plus':'Learn more',item.url)
  }
}
const more=document.querySelector('.more')
document.addEventListener('click',event=>{
  if(!more.contains(event.target)) more.open=false
  if(!nav.contains(event.target) && !menu.contains(event.target)) toggle(false)
})
more.addEventListener('keydown',event=>{
  if(event.key==='Escape' && more.open){
    event.stopPropagation()
    more.open=false
    more.querySelector('summary').focus()
  }
})

const requests={
  meeting:[['Organiser un échange','Bonjour, pouvons-nous convenir d’un échange sur le pilote ?'],['Arrange a meeting','Hello, could we arrange a meeting about the pilot?']],
  sponsor:[['Parrainage','Bonjour, notre organisation souhaite soutenir un programme.'],['Sponsorship','Hello, our organisation would like to sponsor a programme.']],
  science:[['Collaboration scientifique','Bonjour, je souhaite échanger sur le protocole du pilote.'],['Research collaboration','Hello, I would like to discuss the pilot protocol.']],
  press:[['Presse et médias','Bonjour, je souhaite solliciter un entretien.'],['Press and media','Hello, I would like to request an interview.']],
  tech:[['Collaboration technologique','Bonjour, je souhaite proposer un appui technique.'],['Technology collaboration','Hello, I would like to offer technical support.']],
  kit:[['Demander le Media Kit 2027','Bonjour NEUROKAM, je souhaite recevoir le Media Kit 2027 pour mon organisation. Pourriez-vous me préciser les modalités de transmission ?'],['Request the 2027 Media Kit','Hello NEUROKAM, I would like to request the 2027 Media Kit for my organisation. Could you explain how to obtain it?']],
  general:[['Contacter NEUROKAM','Bonjour NEUROKAM, je souhaite échanger avec votre équipe au sujet du projet.'],['Contact NEUROKAM','Hello NEUROKAM, I would like to speak with your team about the project.']],
  pro:[['Demander une proposition de partenariat','Bonjour NEUROKAM, je souhaite recevoir une proposition de partenariat adaptée à mon organisation. Pourrions-nous échanger sur nos objectifs ?'],['Request a partnership proposal','Hello NEUROKAM, I would like a partnership proposal tailored to my organisation. Could we discuss our goals?']],
  demo:[['Demander une démonstration du prototype','Bonjour NEUROKAM, serait-il possible de découvrir le prototype mobile lors d’une démonstration ?'],['Request a prototype demonstration','Hello NEUROKAM, could we arrange a demonstration of the mobile prototype?']],
  benevole:[['Devenir bénévole','Bonjour NEUROKAM, je souhaite contribuer au programme multilingue. Voici ma langue et mes disponibilités.'],['Volunteer','Hello NEUROKAM, I would like to volunteer for the multilingual programme. Here are my language and availability.']],
  info:[['Demander des informations institutionnelles','Bonjour NEUROKAM, pourriez-vous me transmettre une présentation institutionnelle et les priorités du pilote ?'],['Request institutional information','Hello NEUROKAM, could you share an institutional overview and the priorities for the pilot?']]
}
document.querySelectorAll('[data-request]').forEach(a=>{
  const [title,body]=requests[a.dataset.request][fr?0:1]
  a.href='mailto:'+c.email+'?subject='+encodeURIComponent(title)+'&body='+encodeURIComponent(body)
})
document.querySelectorAll('[data-requests]').forEach(box=>{
  for(const key of box.dataset.requests.split(' ')){
    const [title,message]=requests[key][fr?0:1]
    const card=add(box,'article')
    card.id=key
    add(card,box.closest('#contact')?'h3':'h2',title)
    const email=button(card,fr?'Courriel':'Email','mailto:'+c.email+'?subject='+encodeURIComponent(title)+'&body='+encodeURIComponent(message))
    const wa=c.whatsappConfirme && button(card,'WhatsApp','https://wa.me/'+c.whatsapp+'?text='+encodeURIComponent(message))
    for(const a of [email,wa].filter(Boolean)) a.setAttribute('aria-label',a.textContent+' · '+title)
  }
})
const icons={
  facebook:'M14 22V13H17L18 9H14V7Q14 5 16 5H18V2H14Q10 2 10 7V9H7V13H10V22Z',
  linkedin:'M2 8H6V22H2ZM2 2H6V6H2ZM9 8H13V10Q22 3 22 14V22H18V14Q18 9 13 14V22H9Z',
  youtube:'M3 5Q12 3 21 5Q24 12 21 19Q12 21 3 19Q0 12 3 5M10 8V16L16 12Z'
}
document.querySelectorAll('.coord').forEach(box=>{
  box.replaceChildren()
  for(const [text,url] of [[c.email,'mailto:'+c.email],[c.telephone,'tel:'+c.telephone.replaceAll(' ','')],['WhatsApp','https://wa.me/'+c.whatsapp],[new URL(c.site).hostname,c.site]]){
    if(text!=='WhatsApp'||c.whatsappConfirme) add(box,'a',text).href=url
  }
  for(const r of c.reseaux){
    if(!r.nom || !https(r.url)) continue
    const a=add(box,'a',r.nom)
    a.href=r.url
    const path=icons[r.nom.toLowerCase()]
    if(path) a.insertAdjacentHTML('afterbegin','<svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24"><path fill="currentColor" fill-rule="evenodd" d="'+path+'"/></svg>')
    else a.append(' ↗')
  }
})
document.querySelectorAll('.city').forEach(x=>x.textContent=c.ville)
const lead=document.querySelector('.lead')
if(lead){
  lead.querySelector('h2').textContent=c.promoteur.nom
  lead.querySelector('p').textContent=label(c.promoteur)
  if(local(c.promoteur.photo)) {
    const img=add(lead,'img')
    img.className='portrait'
    img.alt=c.promoteur.nom
    img.src=asset(c.promoteur.photo)
  }
}
document.querySelectorAll('.metrics strong').forEach((el,i)=>{
  el.textContent=c.objectifs[['contenus','audio','langues','videos','exercices','testeurs','professionnels','structures','rapports','partenaires','demonstration'][i]]
})
if(document.getElementById('documents') && Object.values(c.catalogue).every(local)){
  const wrap=block('documents',fr?'Catalogue institutionnel':'Institutional catalogue')
  add(wrap,'p',fr?'Mission, captures de la bêta, équipe et objectifs du pilote.':'Mission, beta screenshots, team and pilot targets.')
  button(wrap,fr?'Lire en ligne':'Read online',asset(label(c.catalogue)))
  for(const [name,file] of [['Français · PDF',c.catalogue.pdfFr],['English · PDF',c.catalogue.pdfEn]]){
    const row=add(wrap,'div')
    add(row,'p',name+' · v3.1 · 2026-12-13 · '+(file===c.catalogue.pdfFr?'1508':'1504')+' KiB')
    button(row,fr?'Consulter '+name:'View '+name,asset(file))
    button(row,(fr?'Télécharger ':'Download ')+name,asset(file)).download=''
  }
}

if(document.getElementById('supporters')){
  const approved=c.partenaires.filter(i=>i.confirme===true && i.autorise===true &&
    i.publie===true && i.nom && i.debut && i.fin && translated(i.categorie) && translated(i) && translated(i.programme))
  if(approved.length){
    const grid=add(block('supporters',fr?'Programmes soutenus':'Supported programmes'),'div')
    grid.className='grid'
    for(const i of approved){
      const card=add(grid,'article')
      if(i.logoAutorise===true && local(i.logo)){
        const logo=add(card,'img')
        logo.alt=''
        logo.loading='lazy'
        logo.src=asset(i.logo)
      }
      add(card,'small',fr?'Soutenu par':'Supported by')
      add(card,'h3',i.nom)
      add(card,'p',label(i))
      add(card,'strong',label(i.programme))
      add(card,'p',label(i.categorie)+' · '+i.debut+' – '+i.fin)
      if(https(i.url)) button(card,i.nom,i.url)
    }
  }
}
for(const id of ['observations','projections']){
  if(!document.getElementById(id)) continue
  const observed=id==='observations'
  const approved=c[id].filter(i=>i.publie===true && i.verifie===true && i.periode &&
    translated(i) && translated(i.source) && translated(i.methode))
  if(!approved.length) continue
  const grid=add(block(id,observed?(fr?'Résultats observés':'Observed results'):(fr?'Projections conditionnelles':'Conditional projections')),'div')
  grid.className='grid'
  for(const i of approved){
    const card=add(grid,'article')
    add(card,'h3',label(i))
    add(card,'p',i.periode+' · '+label(i.source))
    add(card,'p',(observed?(fr?'Méthode — ':'Method — '):(fr?'Hypothèses — ':'Assumptions — '))+label(i.methode))
  }
}
if(document.getElementById('videos') && https(c.video)){
  button(block('videos',fr?'Démonstration':'Demonstration'),fr?'Voir la vidéo':'Watch video',c.video)
}

if(document.getElementById('media')){
  for(const [name,url] of [[fr?'Présentation interactive':'Interactive overview',c.presentation],[fr?'Documentation technique':'Technical documentation',c.documentation],['Android APK',c.apkAutorise && c.apk]]){
    if(https(url)) button(block('media',name),name,url)
  }
}
// Événements locaux uniquement, sans identifiant ni transmission réseau.
if(c.audience===true){
  const signal=detail=>document.dispatchEvent(new CustomEvent('neurokam',{detail}))
  signal('page')
  signal(fr?'fr':'en')
  if(document.getElementById('media')) signal('prototype')
  if(document.querySelector('.programmes')) signal('programmes')
  document.addEventListener('click',event=>{
    const a=event.target.closest('a')
    if(!a)return
    if(a.hasAttribute('download')) signal('download')
    const key=a.dataset.request||a.closest('article')?.id
    if(['demo','pro','benevole'].includes(key)) signal(key)
    if(a.closest('#apply')) signal('form')
  })
}
const professional=document.getElementById('professional')
if(professional && https(c.promoteur.linkedin)) button(professional,'LinkedIn',c.promoteur.linkedin)
const guide=document.getElementById('guide')
if(guide && c.guideAutorise===true && local(c.guide)){
  button(guide,fr?'Lire le guide':'Read the guide',asset(c.guide))
  button(guide,fr?'Télécharger le guide':'Download the guide',asset(c.guide)).download=''
}
const sharing=document.querySelector('.sharing')
if(sharing){
  const canonical=encodeURIComponent(document.querySelector('link[rel=canonical]').href)
  const text=encodeURIComponent(document.title)
  for(const [network,href] of [
    ['LinkedIn','https://www.linkedin.com/sharing/share-offsite/?url='+canonical],
    ['Facebook','https://www.facebook.com/sharer/sharer.php?u='+canonical],
    [fr?'courriel':'email','mailto:?subject='+text+'&body='+canonical]
  ]){
    const a=add(sharing,'a',(fr?'Partager via ':'Share via ')+network)
    a.href=href
    a.rel='noreferrer noopener'
  }
}
