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
function reveal(){
  const target=document.getElementById(location.hash.slice(1))
  if(target?.matches('details')) target.open=true
}
window.addEventListener('hashchange',reveal)
reveal()
document.querySelectorAll('.copy').forEach(b=>b.onclick=async()=>{
  const p=b.previousElementSibling
  try{
    await navigator.clipboard.writeText(p.textContent)
    b.nextElementSibling.textContent=fr?' Modèle copié':' Template copied'
  }catch{
    window.getSelection().selectAllChildren(p)
    b.nextElementSibling.textContent=fr?' Utilisez la commande Copier.':' Use the Copy command.'
  }
})
document.documentElement.classList.add('js')
const c=contenus
const label=item=>fr?item.fr:item.en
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
if(c.formulaire && document.querySelector('#apply')){
  const el=document.querySelector('#apply')
  el.replaceChildren()
  button(el,fr?'Candidater sur le formulaire externe':'Apply on the external form',c.formulaire)
}
if(document.querySelector('#channels') && (c.email||c.whatsapp||c.reseaux.length)){
  const box=block('channels',fr?'Coordonnées officielles':'Official channels')
  if(c.email) button(box,c.email,'mailto:'+c.email)
  if(c.whatsapp) button(box,'WhatsApp','https://wa.me/'+c.whatsapp)
  c.reseaux.forEach(r=>button(box,r.nom,r.url))
  document.querySelector('#contact p').textContent=fr?'Copier un modèle n’envoie aucun message. Ne communiquez aucune donnée médicale.':'Copying a template sends no message. Do not share health information.'
}
if(document.querySelector('#media')){
  if(c.captures.length){
    const box=block('media',fr?'Captures du prototype':'Prototype screenshots')
    const dialog=add(box,'dialog')
    dialog.setAttribute('aria-label',fr?'Agrandissement':'Enlarged view')
    add(dialog,'button',fr?'Fermer':'Close').onclick=()=>dialog.close()
    const large=add(dialog,'img'),caption=add(dialog,'p')
    const gallery=add(box,'div')
    gallery.className='grid gallery'
    c.captures.forEach(item=>{
      const b=add(gallery,'button')
      const img=add(b,'img')
      img.alt=''
      img.loading='lazy'
      img.src=asset(item.file)
      add(b,'span',label(item)+' ↗')
      b.onclick=()=>{
        large.src=img.src
        large.alt=label(item)
        caption.textContent=label(item)
        dialog.showModal()
      }
    })
  }
  if(c.video) button(block('media',fr?'Démonstration':'Demonstration'),fr?'Voir la vidéo':'Watch video',c.video)
}
for(const [id,title,list] of [
  ['news',fr?'Actualités':'News',c.actualites],
  ['profiles',fr?'L’équipe en détail':'Team profiles',c.profils],
  ['documents',fr?'Centre de documentation':'Document centre',c.documents]
]){
  if(!list.length||!document.getElementById(id)) continue
  const grid=add(block(id,title),'div')
  grid.className='grid'
  for(const item of list){
    const card=add(grid,'article')
    if(id==='documents'){
      button(card,label(item),asset(item.file)).download=''
      continue
    }
    if(item.photo){
      const img=add(card,'img')
      img.src=asset(item.photo)
      img.alt=''
      img.loading='lazy'
    }
    add(card,'h3',item.nom||item.date)
    add(card,'p',label(item))
    if(item.url) button(card,fr?'En savoir plus':'Learn more',item.url)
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
