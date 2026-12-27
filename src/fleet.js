import * as T from 'three'
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js'
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js'
const {sin,cos,PI}=Math,ink=0x172238,milk=0xfff6dc,red=0xcd2631,gold=0xffbd3a,steel=0x87959f,teal=0x078d89
const lit=new T.MeshLambertMaterial({vertexColors:true}),glow=new T.MeshBasicMaterial({vertexColors:true})
export function group(p,name,x=0,y=0,z=0){
 const g=new T.Group();g.name=name;g.position.set(x,y,z);p?.add(g);return g
}
export function kit(root){
 const chunks=new Map()
 let parent=root
 function add(g,x,y,z,c,r=0){
  if(g.index)g=g.toNonIndexed()
  g.rotateX(r);g.translate(x,y,z);g.deleteAttribute('uv')
  const attr=new Float32Array(g.attributes.position.count*3),color=new T.Color(Math.abs(c))
  for(let i=0;i<attr.length;i+=3)color.toArray(attr,i)
  g.setAttribute('color',new T.BufferAttribute(attr,3))
  if(!chunks.has(parent))chunks.set(parent,[[],[]])
  chunks.get(parent)[+(c<0)].push(g)
 }
 const box=(x,y,z,w,h,l,c,r=0,curve=0)=>add(curve?new RoundedBoxGeometry(w,h,l,1,curve):new T.BoxGeometry(w,h,l),x,y,z,c,r)
 const egg=(x,y,z,w,h,l,c,r)=>add(new T.SphereGeometry(1,12,8).scale(w,h,l),x,y,z,c,r)
 const tube=(x,y,z,u,v,w,d,c,d2=d)=>{
  const a=new T.Vector3(x,y,z),b=new T.Vector3(u,v,w),mid=a.clone().lerp(b,.5)
  const g=new T.CylinderGeometry(d2,d,a.distanceTo(b),10)
  g.applyQuaternion(new T.Quaternion().setFromUnitVectors(new T.Vector3(0,1,0),b.sub(a).normalize()))
  add(g,mid.x,mid.y,mid.z,c)
 }
 const ring=(x,y,z,d,r,c,rot=true)=>add(new T.TorusGeometry(d,r,7,24).rotateY(rot?PI/2:0),x,y,z,c)
 const part=g=>parent=g
 function finish(){
  for(const [p,lists] of chunks)lists.forEach((gs,i)=>{
   if(!gs.length)return
   p.add(new T.Mesh(mergeGeometries(gs),i?glow:lit))
   gs.forEach(g=>g.dispose())
  })
  return root
 }
 return {box,egg,tube,ring,part,finish}
}

