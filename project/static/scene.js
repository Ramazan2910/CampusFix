const root=document.querySelector('.scene'), stage=root.querySelector('.stage'), flat=root.querySelector('.facade'), tip=root.querySelector('.tip')
const mode=document.querySelector('#mode'), selectable=root.dataset.select==='1'
let available=false
function switchView(svg){
 flat.hidden=!svg
 stage.hidden=svg
 mode.textContent=svg?'3D':'2D'
 root.querySelector('.hint').hidden=svg
  root.querySelector(".tools").hidden=svg&&!available
 for(const b of root.querySelectorAll('button'))b.hidden=svg&&!available||svg&&b!==mode
}
function fallback(){available=false;switchView(true)}
mode.onclick=()=>switchView(flat.hidden)
if(selectable)flat.querySelector('a').setAttribute('href','/floor/')

const timer=setTimeout(fallback,6000)
try{
 const T=await import('./vendor/three.module.js')
 const {OrbitControls}=await import('./vendor/OrbitControls.js')
 build(T,OrbitControls)
 available=true
 switchView(false)
}catch(e){console.warn(e);fallback()}
clearTimeout(timer)

function build(T,OrbitControls){
 const renderer=new T.WebGLRenderer({alpha:true,antialias:true})
 renderer.setPixelRatio(Math.min(devicePixelRatio,1.7))
 renderer.shadowMap.enabled=true
 renderer.shadowMap.type=T.PCFShadowMap
 renderer.shadowMap.autoUpdate=false
 renderer.shadowMap.needsUpdate=true
 const canvas=renderer.domElement
 stage.append(canvas)
 canvas.addEventListener('webglcontextlost',fallback)
 const scene=new T.Scene(),camera=new T.OrthographicCamera(-25,25,15,-15,.1,200)
 camera.position.set(21,26,55)
 const controls=new OrbitControls(camera,canvas)
 controls.target.set(0,4.2,0)
 controls.enablePan=false
 controls.minZoom=.65;controls.maxZoom=2.6
 controls.minPolarAngle=.38;controls.maxPolarAngle=1.54
 controls.rotateSpeed=.64
 controls.update();controls.saveState()
 scene.add(new T.HemisphereLight(0xfffaff,0xd3e0f6,1.78))
 const sun=new T.DirectionalLight(0xfff2da,2.08)
 sun.position.set(-23,36,24)
 sun.castShadow=true
 Object.assign(sun.shadow.camera,{left:-27,right:27,top:25,bottom:-25,near:1,far:100})
 sun.shadow.mapSize.set(1024,1024);sun.shadow.normalBias=.025;sun.shadow.bias=-.00025
 scene.add(sun)
 const ground=new T.Group(),levels=Array.from({length:4},(_,i)=>{
 const g=new T.Group();g.userData.level=i+1;scene.add(g);return g})
 scene.add(ground)
 let group=ground
 const cube=new T.BoxGeometry(),cylinder=new T.CylinderGeometry(.47,.52,1,16)
 const crown=new T.DodecahedronGeometry(.55),cone=new T.ConeGeometry(.56,1,9)
 const batches=new Map(),dummy=new T.Object3D()
 function shape(x,y,z,w,h,d,color,geo=cube,rotation=0){
 const key=[group.id,color,geo.id].join()
 if(!batches.has(key))batches.set(key,{geo,color,group,matrices:[]})
 dummy.position.set(x,y,z);dummy.scale.set(w,h,d);dummy.rotation.y=rotation;dummy.updateMatrix()
 batches.get(key).matrices.push(dummy.matrix.clone())
 }
 function label(word,x,y,z,w,h,color){
 const c=document.createElement('canvas');c.width=1536;c.height=100
 const ctx=c.getContext('2d');ctx.font='bold 80px Arial';ctx.fillStyle=color;ctx.textAlign='center';ctx.fillText(word,768,80,1500)
 const map=new T.CanvasTexture(c);map.colorSpace=T.SRGBColorSpace
 const sign=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map,transparent:true}))
 sign.position.set(x,y,z);group.add(sign)
 }
 const stone=0xe1c998,cream=0xffebc4,trim=0xf6dcab,glass=0x36536a,frame=0x997955,roof=0x72849b
 // Floating landscaped base and paths
 shape(0,-.55,0,41,.88,19,0xf5faff)
 shape(0,-.13,0,40.95,.24,18.95,0xd4d5cc)
 shape(0,.01,0,40,.09,18.1,0x96bd87)
 shape(0,.07,5,39,.1,2,0xe8dfcf)
 shape(0,.08,8.56,39,.12,1,0xeee5d6)
 shape(0,.08,6,11,.12,6,0xf3e6d2)
 for(let i=-4;i<=4;i++)shape(i*1.16,.145,7,.022,.01,4,0xc8bba3)
 for(let i=0;i<5;i++)shape(0,.18+i*.11,6.45-i*.32,10-i*.19,.18+i*.2,.42,trim)
 function tree(x,z,h,pine){
 shape(x,h*.25,z,.17,h*.5,.17,0x765137,cylinder)
 for(let k=0;k<3;k++){
 const size=h*(pine?.42-.07*k:.36)
 shape(x+(pine?0:(k-1)*size*.36),h*(.49+k*.15),z+(k%2)*.19,size,h*(pine?.5:.46),size,(pine?[0x267268,0x35816a,0x499366]:[0x4c935a,0x76ae58,0x97bd58])[k],pine?cone:crown,x+k)
 }}
 for(const s of [-1,1]){
 for(let i=0;i<6;i++)tree(s*(18.65+Math.sin(i)*.5),-7+i*2.8,3.9+(i%3),i%2===0)
 for(let i=0;i<5;i++)tree(s*(6.7+i*2.64),7.05,[2.5,3.7,2,4.2,3][i],i%2===1)
 for(let i=0;i<18;i++)shape(s*(6.1+i*.73),.34,7.78,.88,.64,.68,i%3?0x5d9958:0x7eaf53,crown)
 for(const x of [5.7,12.8,18.7]){
 shape(s*x,1.1,8.3,.08,2,.08,0x344459,cylinder)
 shape(s*x,2.22,8.3,.34,.42,.34,0xffffed,crown)
 }
 for(let i=0;i<11;i++){
 shape(s*(7.15+i*.28),1.34-i*.11,4.63,.3,2.57-i*.22,1.56,stone)
 shape(s*(7.15+i*.28),2.66-i*.22,4.63,.32,.12,1.65,cream)
 shape(s*(7.15+i*.28),3-i*.22,5.35,.19,.7,.18,trim)
 shape(s*(7.15+i*.28),3.4-i*.22,5.35,.33,.12,.25,cream)
 }}
 // Bays share floor groups for picking and highlighting.
 function windowBay(x,y,z,w,h,side=false){
 function part(a,b,c,width,height,depth,col){
 shape(x+(side?c*Math.sign(x):a),y+b,z+(side?a:c),side?depth:width,height,side?width:depth,col)
 }
 part(0,0,.05,w+.21,h+.21,.15,trim)
 part(0,0,.14,w,h,.09,frame)
 part(0,0,.195,w-.11,h-.11,.04,glass)
 part(0,0,.23,.055,h,.045,cream)
 part(0,h*.2,.23,w,.062,.045,cream)
 part(0,-h*.54,.16,w+.32,.12,.4,cream)
 part(0,h*.56,.15,w+.3,.12,.36,cream)
 }
 for(let l=0;l<4;l++){
 group=levels[l]
 const y=l*2.45+1.28
 for(const [x,w,front,cols] of [[0,14,3.35,7],[-11,8,2.55,4],[11,8,2.55,4],[-16.25,2.5,3.25,1],[16.25,2.5,3.25,1]]){
 const depth=front+5.8,center=front-depth/2
 shape(x,y,center,w,2.45,depth,l?stone:0xcab38c)
 shape(x,y+1.13,center,w+.22,.18,depth+.3,trim)
 shape(x,y+1.23,center,w+.34,.09,depth+.42,cream)
 for(let i=0;i<cols;i++){
 const u=x-w/2+w/cols*(i+.5)
 const door=!l&&!x&&Math.abs(u)<=2
 windowBay(u,door?1.44:y,front,door?1.4:1.02,door?1.94:l===3?1.18:1.49)
 windowBay(u,y,-6.11,1,1.4)
 if(l&&x)shape(u-.92,y,front+.1,.26,2.32,.32,trim)
 if(l===1&&!x)shape(u,y+.73,front+.12,1.21,.61,.29,trim,cylinder)
 }
 if(!l)for(let j=0;j<6;j++)shape(x,.37+j*.37,front+.01,w,.033,.05,frame)
 if(l===3){
 shape(x,9.99,center,w+.46,.24,depth+.6,cream)
 shape(x,10.16,center,w+.14,.14,depth+.2,roof)
 for(let j=0;j<4;j++)shape(x,10.25,center-depth*.36+j*depth*.24,w,.06,.06,0x95a6b7)
 }}
 for(const s of [-1,1])for(let i=0;i<4;i++)windowBay(17.5*s,y,-4.6+i*2.16,1.13,1.43,true)
 if(l===1||l===2)for(let i=-7;i<=7;i+=2){
 shape(i,y,4.46,.67,2.48,.67,cream,cylinder)
 for(let k=0;k<3;k++)shape(i,l===1?2.65+k*.14:7.35-k*.14,4.46,1.05-k*.12,.15,1.05-k*.12,trim)
 }
 if(!l){
 shape(0,2.4,4.2,15,.28,2,cream)
 for(let x=-7;x<=7;x++)if(Math.abs(x)>3||x%2)shape(x,1.28,4.5,.38,2.31,.83,trim)
 }
 if(l===2){
 shape(0,7.51,4.25,15.3,.38,2.43,trim)
 shape(0,7.8,4.25,15.7,.23,2.64,cream)
 }
 }
 shape(0,10.38,3.2,14.6,.66,1,trim)
 shape(0,10.76,3.2,14.88,.13,1.16,cream)
 label('AZƏRBAYCAN TEXNİKİ UNİVERSİTETİ',0,10.39,3.72,12,.55,'#503929')
 shape(0,10.91,3.18,3.3,.25,.76,trim)
 shape(0,11.12,3.18,1.4,1.2,.55,cream,crown)
 for(const [i,color] of [0x009bc8,0xe8303c,0x00a66a].entries())shape(.82,13-i*.34,3,1.68,.34,.06,color)
 shape(0,12,3,.065,2.8,.065,0x58657a)
 const flag=new T.Mesh(new T.RingGeometry(.078,.127,24),new T.MeshBasicMaterial({color:0xffffff}))
 flag.position.set(.69,12.66,3.04);group.add(flag)
 shape(.735,12.66,3.065,.192,.192,.012,0xe8303c,new T.SphereGeometry(.55,20,10))
 for(let i=0;i<4;i++){
 const star=new T.Mesh(new T.PlaneGeometry(.035,.172),flag.material)
 star.position.set(.916,12.66,3.045);star.rotation.z=i*Math.PI/4;group.add(star)
 }
 const targets=[]
 for(const {geo,color,group,matrices} of batches.values()){
 const mesh=new T.InstancedMesh(geo,new T.MeshStandardMaterial({color,roughness:.87}),matrices.length)
 matrices.forEach((m,i)=>mesh.setMatrixAt(i,m))
 mesh.castShadow=mesh.receiveShadow=true
 group.add(mesh)
 
 }
 // Raycast against simple envelopes instead of thousands of window frames.
 for(const level of levels){
 for(const [width,depth] of [[35,8.5],[15,10.8]]){
 const box=new T.Mesh(cube)
 box.scale.set(width,2.45,depth)
 box.position.set(0,(level.userData.level-1)*2.45+1.28,-5.8+depth/2)
 box.visible=false
 level.add(box)
 targets.push(box)
 }}
 const shadow=document.createElement('canvas');shadow.width=shadow.height=128
 const ctx=shadow.getContext('2d'),grad=ctx.createRadialGradient(64,64,0,64,64,64)
 grad.addColorStop(0,'#183d78aa');grad.addColorStop(.68,'#20478055');grad.addColorStop(1,'#28497800')
 ctx.fillStyle=grad;ctx.fillRect(0,0,128,128)
 const plane=new T.Mesh(new T.PlaneGeometry(59,33),new T.MeshBasicMaterial({map:new T.CanvasTexture(shadow),transparent:true,depthWrite:false}))
 plane.rotation.x=-Math.PI/2;plane.position.y=-1.65;scene.add(plane)
 function render(){try{renderer.render(scene,camera)}catch{fallback()}}
 function resize(){
 const w=stage.clientWidth,h=stage.clientHeight
 if(!w||!h)return
 const width=Math.max(47,24*w/h)
 camera.left=-width/2;camera.right=width/2;camera.top=width*h/w/2;camera.bottom=-camera.top
 camera.updateProjectionMatrix();renderer.setSize(w,h,false);render()
 }
 new ResizeObserver(resize).observe(stage);resize()
 controls.addEventListener('change',render)
 function zoom(z){camera.zoom=T.MathUtils.clamp(z,.65,2.6);camera.updateProjectionMatrix();render()}
 document.querySelector('#plus').onclick=()=>zoom(camera.zoom*1.2)
 document.querySelector('#minus').onclick=()=>zoom(camera.zoom/1.2)
 document.querySelector('#reset').onclick=()=>{controls.reset();render()}
 if(!selectable)return
 const ray=new T.Raycaster()
 let down,chosen=false,last=0
 function pick(e){
 const r=canvas.getBoundingClientRect()
 ray.setFromCamera({x:(e.clientX-r.left)/r.width*2-1,y:1-(e.clientY-r.top)/r.height*2},camera)
 return ray.intersectObjects(targets,false)[0]?.object.parent.userData.level||0
 }
 function highlight(n){
 if(last===n)return
 last=n
 for(const m of levels[1].children)if(m.visible)m.material.emissive.setHex(n===2?0x0961ba:0)
 stage.style.cursor=n===2?'pointer':'grab'
 render()
 }
 function leave(){tip.hidden=true;highlight(0)}
 canvas.addEventListener('pointermove',e=>{
 if(chosen||e.buttons)return leave()
 const n=pick(e)
 highlight(n);tip.hidden=!n
 tip.textContent=n+'-cü mərtəbə · əlçatan deyil'
 if(n===1)tip.textContent='1-ci mərtəbə · əlçatan deyil'
 if(n===2)tip.textContent='2-ci mərtəbə · '+root.dataset.active+' aktiv problem'
 tip.style.left=Math.min(innerWidth-260,e.clientX+12)+'px';tip.style.top=e.clientY-52+'px'
 })
 canvas.addEventListener('pointerleave',leave)
 canvas.addEventListener('pointerdown',e=>down=[e.clientX,e.clientY])
 canvas.addEventListener('pointerup',e=>{
 if(!down||chosen||Math.hypot(e.clientX-down[0],e.clientY-down[1])>6||pick(e)!==2)return
 chosen=true;highlight(2)
 const start=performance.now(),initial=camera.zoom
 setTimeout(()=>location.assign('/floor/'),450)
 function step(t){
 const k=matchMedia('(prefers-reduced-motion: reduce)').matches?1:Math.min(1,(t-start)/420)
 zoom(initial*(1+.5*k*k))
 if(k<1)requestAnimationFrame(step)
 }
 requestAnimationFrame(step)
 })
}
