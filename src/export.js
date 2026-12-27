import * as T from 'three'
import {GLTFExporter} from 'three/addons/exporters/GLTFExporter.js'

// Bake instance transforms and colors into ordinary geometry. Readers without
// EXT_mesh_gpu_instancing support then see the same facade colors and trees.
function bake(mesh){
 const g=mesh.geometry, {position,normal,uv}=g.attributes
 const n=position.count, m=g.index?.count||n, count=mesh.count
 const xyz=new Float32Array(n*count*3), norms=new Float32Array(xyz.length)
 const rgb=new Uint8Array(n*count*4), tex=mesh.material.map&&uv?new Float32Array(n*count*2):null
 const index=n*count>65534?new Uint32Array(m*count):new Uint16Array(m*count)
 const mat=new T.Matrix4(), nm=new T.Matrix3(), v=new T.Vector3(), c=new T.Color()
 for(let i=0;i<count;i++){
  mesh.getMatrixAt(i,mat)
  nm.getNormalMatrix(mat)
  if(mesh.instanceColor)mesh.getColorAt(i,c)
  for(let j=0;j<n;j++){
   const off=n*i+j
   v.fromBufferAttribute(position,j).applyMatrix4(mat).toArray(xyz,off*3)
   if(normal)v.fromBufferAttribute(normal,j).applyNormalMatrix(nm).toArray(norms,off*3)
   rgb[4*off]=Math.round(c.r*255);rgb[4*off+1]=Math.round(c.g*255)
   rgb[4*off+2]=Math.round(c.b*255);rgb[4*off+3]=255
   if(tex){tex[2*off]=uv.getX(j);tex[2*off+1]=uv.getY(j)}
  }
  for(let j=0;j<m;j++)index[i*m+j]=n*i+(g.index?g.index.getX(j):j)
 }
 const out=new T.BufferGeometry()
 out.setAttribute('position',new T.BufferAttribute(xyz,3))
 out.setAttribute('color',new T.BufferAttribute(rgb,4,true))
 out.setIndex(new T.BufferAttribute(index,1))
 if(normal)out.setAttribute('normal',new T.BufferAttribute(norms,3))
 else out.computeVertexNormals()
 if(tex)out.setAttribute('uv',new T.BufferAttribute(tex,2))
 return out
}

function geometry(mesh){
 const g=mesh.isInstancedMesh?bake(mesh):mesh.geometry
 const a=g.getAttribute('normal')
 if(a && !(a.array instanceof Float32Array)){
  const f=new Float32Array(a.count*3),v=new T.Vector3()
  for(let i=0;i<a.count;i++){
   v.fromBufferAttribute(a,i)
   if(!v.lengthSq())v.set(0,1,0)
   v.normalize().toArray(f,3*i)
  }
  g.setAttribute('normal',new T.BufferAttribute(f,3))
 }
 return g
}
export async function glb(model){
 const materials=new Map()
 function standard(m){
  if(materials.has(m))return materials.get(m)
  const next=m.isShaderMaterial?new T.MeshStandardMaterial({color:0x418f94,roughness:.3,side:T.DoubleSide}):
      m.isMeshBasicMaterial?m:new T.MeshStandardMaterial({
       map:m.map,color:m.color,side:m.side,vertexColors:true,alphaTest:m.alphaTest,
       transparent:m.transparent,opacity:m.opacity,roughness:.82})
  if(next.map?.name==='exterior'||next.map?.image.width===4032)next.map.userData.mimeType='image/jpeg'
  materials.set(m,next)
  return next
 }
 function convert(o){
  const next=o.isMesh?new T.Mesh(geometry(o),standard(o.material)):new T.Group()
  next.name=o.name
  next.position.copy(o.position);next.quaternion.copy(o.quaternion);next.scale.copy(o.scale)
  for(const c of o.children)if(c.visible)next.add(convert(c))
  return next
 }
 const root=convert(model)
 return new GLTFExporter().parseAsync(root,{binary:true,maxTextureSize:4096,onlyVisible:true})
}

