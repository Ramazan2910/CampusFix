const $=s=>document.querySelector(s)
lucide.createIcons()
document.querySelectorAll('nav a').forEach(a=>a.classList.toggle('link',a.pathname===location.pathname))
setTimeout(()=>$('.toast')?.remove(),3500)
$('#show')?.addEventListener('click',function(){
 const hidden=$('#pass').type==='password'
 $('#pass').type=hidden?'text':'password'
 this.title=hidden?'Şifrəni gizlət':'Şifrəni göstər'
 this.innerHTML='<i data-lucide="'+(hidden?'eye-off':'eye')+'"></i>'
 lucide.createIcons()
})
document.querySelectorAll('.room').forEach(room=>{
 room.onclick=()=>{
 $('.room.selected')?.classList.remove('selected')
 room.classList.add('selected')
 $('#roomInfo>div:not([hidden])').hidden=true
 $('#room'+room.dataset.id).hidden=false
 if(innerWidth<950)$('#roomInfo').scrollIntoView({block:'nearest'})
 }
 room.onkeydown=e=>{if(e.key==='Enter')room.onclick()}
})
if($('#report')){
 const items=JSON.parse($('#inventory').textContent)
 const [floor,room,category,equipment,fault]=document.querySelectorAll('select')
 const options=[...fault.options].slice(1)
 let order=0
 function fill(select,choices){
 const value=select.value
 select.replaceChildren(new Option('Seçin',''),...choices)
 select.value=value
 if(!select.value)select.selectedIndex=0
 }
 async function update(){
 const id=++order
 const list=items.filter(e=>e.room==room.value&&e.category==category.value)
 fill(equipment,list.map(e=>new Option(e.name,e.id)))
 fill(fault,options.filter(o=>list.find(e=>e.id==equipment.value)?.faults.includes(+o.value)))
 const box=$('#duplicate'),button=$('#report button')
 box.innerHTML=''
 button.disabled=false
 if(!fault.value)return
 try{
 const res=await fetch('/check/?equipment='+equipment.value+'&fault='+fault.value)
 const html=await res.text()
 if(id!==order||!res.ok||res.redirected)return
 box.innerHTML=html
 button.disabled=!!html
 lucide.createIcons()
 if(html)box.scrollIntoView({block:'nearest'})
 }catch{/* POST repeats the check */}
 }
 for(const select of [room,category,equipment,fault])select.onchange=update
 update()
}
document.querySelectorAll('input,textarea,select').forEach(el=>{
 el.oninvalid=()=>el.setCustomValidity('Bu sahəni düzgün doldurun.')
 el.oninput=()=>el.setCustomValidity('')
})
