import * as T from 'three'
import {S,Surface} from './motion.js'
const V=T.Vector3,{sin,cos,PI}=Math
function faceLibrary(g){
 const {position:p,normal:n}=g.attributes
 // In the original Shipai mesh the plinth and bronze share one node.
 // The head sits forward of the seat. Skip assets already facing north.
 let head=0
 for(let i=0;i<p.count;i++)if(p.getY(i)>4)head+=p.getZ(i)
 if(head<=0)return
 const r=new T.Matrix4().makeRotationY(PI+.17),v=new V()
 for(let i=0;i<p.count;i++)if(p.getY(i)>1.64){
  for(const a of [p,n]){
   v.fromBufferAttribute(a,i).applyMatrix4(r)
   a.setXYZ(i,v.x,v.y,v.z)
  }
 }
}
function parse(buf,scene,key,mat){
 const bytes=new Uint8Array(buf),n=new DataView(buf).getUint32(0,true)
 const nodes=JSON.parse(new TextDecoder().decode(bytes.subarray(4,4+n)))
 let cursor=4+n
 function deltas(count,out,offset,step,unit){
  let value=0
  for(let i=0,j=cursor;i<count;i++,j++){
   const d=bytes[j]|bytes[j+count]<<8|bytes[j+count*2]<<16|bytes[j+count*3]<<24
   value+=(d>>>1)^-(d&1)
   out[offset+i*step]=value*unit
  }
  cursor+=count*4
 }
 for(const [name,translation,nv,ni] of nodes){
  const obj={name,translation},geometry=new T.BufferGeometry()
  const pos=new Float32Array(nv*3)
  for(let c=0;c<3;c++)deltas(nv,pos,c,3,1/8192)
  // Copies release the original transport buffer including the delta streams.
  const normal=new Int8Array(buf.slice(cursor,cursor+nv*3));cursor+=nv*3
  const rgba=bytes.slice(cursor,cursor+nv*4);cursor+=nv*4
  const uv=new Uint16Array(buf.slice(cursor,cursor+nv*4));cursor+=nv*4
  const idx=nv<65536?new Uint16Array(ni):new Uint32Array(ni)
  deltas(ni,idx,0,1,1)
  geometry.setAttribute('position',new T.BufferAttribute(pos,3))
  geometry.setAttribute('normal',new T.BufferAttribute(normal,3,true))
  geometry.setAttribute('color',new T.BufferAttribute(rgba,4,true))
  geometry.setAttribute('uv',new T.BufferAttribute(uv,2,true))
  if(name.startsWith('思想者'))faceLibrary(geometry)
  const [x,y,z]=obj.translation
  function add(geom,indices){
   geom.setIndex(new T.BufferAttribute(indices,1))
   const mesh=new T.Mesh(geom,mat)
   mesh.name=obj.name;mesh.position.set(x+662,y,z+424)
   mesh.receiveShadow=key!=='trees'
   mesh.castShadow=key!=='ground'||!(/基座|道路|林荫道|场地|田径场|球场|游泳池|中心湖与/.test(obj.name))
   // bounding spheres from the actual indices allow cell-level culling with shared attributes.
   const b=new T.Box3(),v=new T.Vector3()
   for(let i=0;i<indices.length;i+=1)b.expandByPoint(v.fromArray(pos,3*indices[i]))
   geom.boundingBox=b;geom.boundingSphere=b.getBoundingSphere(new T.Sphere())
   scene.add(mesh)
  }
  // Keep each layer contiguous for GLB export, excluding the cleared courtyard.
  if(key==='trees'){
   let end=0
   for(let i=0;i<idx.length;i+=3){
    const k=3*idx[i]
    if(Math.hypot(pos[k]+x+662-379,pos[k+2]+z+424-451)<9)continue
    idx[end++]=idx[i];idx[end++]=idx[i+1];idx[end++]=idx[i+2]
   }
   add(geometry,idx.slice(0,end))
  }else add(geometry,idx)
 }
}
import {campus,sign} from './campus.js'
import {kit as groveKit} from './fleet.js'

function libraryCourt(root,map,leaf){
 // Individual tangent planes follow the elliptical aluminium fascia.
 for(const [i,ch] of Array.from('图书馆').entries()){
  const a=(i-1)*.337, angle=Math.atan(.66*Math.tan(a))
  const x=187+7.21*sin(a)+.138*sin(angle),z=439.6+4.759*cos(a)+.138*cos(angle)
  sign(root,ch,x,9.03,z,1.86,1.77,angle,null,'#98291f',true)
  root.children.at(-1).name='石牌图书馆 · '+ch
 }
 const grove=new T.Group();grove.name='思想者 · 乔木';root.add(grove)
 const k=groveKit(grove),crown=treeCrown([1,5,7])
 const m=new T.MeshLambertMaterial({map:leaf,side:T.DoubleSide,alphaTest:.45,emissive:0x0c1a07})
 const clusters=new T.InstancedMesh(crown,m,8),t=new T.Object3D()
 let j=0
 for(const [x,z,h] of [[180.4,489.2,11.7],[193.6,490.7,12.2]]){
  const y=map.at(x,z)
  k.tube(x,y,z,x,y+4.9,z,.31,0x624b35)
  k.tube(x,y,z,x,y+1.15,z,.327,0xe7dfc9)
  for(let i=0;i<4;i++){
   const a=i*2.094+x,off=i===3?0:2.32,X=x+cos(a)*off,Z=z+sin(a)*off
   k.tube(x,y+3.35,z,X,y+6.12,Z,.157,0x614831)
   t.position.set(X,y+h*(off?.57:.76),Z);t.rotation.y=a
   t.scale.set(6.55,off?5.43:6.92,6.55);t.updateMatrix();clusters.setMatrixAt(j++,t.matrix)
  }
  for(let u=-1;u<=1;u++)for(let v=-1;v<=1;v++)map.floor[Math.round(z*4+v)*S+Math.round(x*4+u)]=255
 }
 clusters.castShadow=true;grove.add(clusters);k.finish()
}
import {university,busStop,canopy as treeCrown} from './town.js'

async function data(file,format){
 const r=await fetch('assets/'+file)
 if(!r.ok)throw Error('无法读取 '+file)
 const buf=await r.arrayBuffer(), b=new Uint8Array(buf)
 if(format==='gzip' && (b[0]!==31||b[1]!==139))return buf
 const stream=new Blob([buf]).stream().pipeThrough(new DecompressionStream(format))
 return new Response(stream).arrayBuffer()
}
async function texture(name){
 const t=await new T.TextureLoader().loadAsync('assets/'+name+'.webp')
 t.colorSpace=T.SRGBColorSpace;t.flipY=false;t.anisotropy=4
 t.name=name
 return t
}
export async function model(city){
 const main=new T.Group()
 main.name=city?'大学城校区':'石牌校区'
 const leaf=await texture('leaf')
 if(city){
  const {root}=university(main,leaf,false)
  const lamps=root.getObjectByName('明德灯会')
  if(lamps)lamps.visible=false
  return main
 }
 const floor=new Surface(new Uint8Array(await data('height.z','deflate')))
 const exterior=await texture('exterior')
 const stone=new T.MeshLambertMaterial({vertexColors:true,side:T.DoubleSide,map:exterior})
 const foliage=new T.MeshLambertMaterial({vertexColors:true,side:T.DoubleSide,alphaTest:.48,emissive:0x0c1a07,map:leaf})
 for(const key of ['ground','osm','approx','heritage','trees']){
  const layer=new T.Group()
  layer.name=({ground:'道路与地面',osm:'街区建筑',approx:'补建楼宇',heritage:'地标与雕塑',trees:'林木'})[key]
  main.add(layer)
  parse(await data(key+'.sp.gz','gzip'),layer,key,key==='trees'?foliage:stone)
 }
 campus(main,floor)
 libraryCourt(main,floor,leaf)
 busStop(main,false)
 return main
}

