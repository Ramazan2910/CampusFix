import fs from 'node:fs'
const T=await import('data:text/javascript;base64,'+fs.readFileSync(process.argv[2]).toString('base64'))
const script=fs.readFileSync('Source/scene.js','utf8')
const body=script.slice(script.indexOf('const ground='),script.indexOf('// Raycast')).replace(/function label[^]*?const stone=/,'function label(){};const stone=')
const scene=new T.Scene()
new Function('T','scene',body)(T,scene)
const tris=[]
scene.traverse(mesh=>{
 if(!mesh.isMesh)return
 let g=mesh.geometry
 if(g.index)g=g.toNonIndexed()
 const m=new T.Matrix4()
 mesh.updateMatrix()
 for(let j=0;j<(mesh.count||1);j++){
 if(mesh.isInstancedMesh)mesh.getMatrixAt(j,m);else m.copy(mesh.matrix)
 for(let k=0;k<g.attributes.position.count;k+=3){
 let t=[mesh.parent.userData.level||0,mesh.material.color.getHex()]
 for(let i=0;i<3;i++)t.push(...new T.Vector3().fromBufferAttribute(g.attributes.position,k+i).applyMatrix4(m).toArray())
 tris.push(t.join(' '))
 }
 }
})
fs.writeFileSync('Source/model.dat',tris.join('\n'))
console.log(tris.length)
