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
document.querySelectorAll('a').forEach(a=>{
  if(a.classList.contains('lang')) a.onclick=()=>{a.hash=location.hash}
  else a.onclick=()=>{
    toggle(false)
    const target=document.getElementById(a.hash.slice(1))
    if(target?.matches('details')) target.open=true
  }
})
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
// Captures validées uniquement. Format indiqué dans le README.
const slides=[]
if(slides.length){
  const box=document.querySelector('#gallery')
  box.querySelector('p').remove()
  const img=new Image(),caption=document.createElement('p')
  caption.setAttribute('aria-live','polite')
  let i=0
  function show(step){
    i=(i+step+slides.length)%slides.length
    img.src=new URL(slides[i].file,document.querySelector('script').src)
    img.alt=slides[i][fr?'fr':'en']
    caption.textContent=(i+1)+' / '+slides.length+' — '+img.alt
  }
  box.append(img,caption)
  for(const d of [-1,1]){
    const b=document.createElement('button')
    b.textContent=d<0?(fr?'Précédente':'Previous'):(fr?'Suivante':'Next')
    b.className='btn'
    b.onclick=()=>show(d)
    box.append(b)
  }
  show(0)
}
document.documentElement.classList.add('js')
