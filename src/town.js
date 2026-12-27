import {yanLake} from './yanLake.js'
import {palms,artsCourt,connectingWalks,concert,sportsHall,library,mainGate,stairs} from './townArchitecture.js'
import * as T from 'three'
import {W,H,S} from './motion.js'
import {bounds,housing,lake,park,towers,townSpots,roads,cityStages,walks} from './townPlan.js'
import {sign} from './campus.js'
import {kit,group} from './fleet.js'
const {sin,cos,PI,abs,min,max,round,hypot}=Math
const ivory=0xf3e9d8,stone=0xcfc8ba,red=0xac5643,teal=0x174e58,glass=0x356073,brass=0xf7bc62,ink=0x203a46
export function busStop(scene,ut){
 const root=group(scene,'校园穿梭巴士',ut?695:203,0,ut?499:738)
 root.rotation.y=ut?0:-PI/2
 const k=kit(root),{box,tube,egg}=k
 for(const x of [-2.75,2.75])tube(x,0,0,x,3.28,0,.08,teal)
 box(0,3.25,.42,6.35,.19,2.32,teal)
 box(0,3.12,1.57,6.36,.28,.09,brass)
 box(0,2.61,.14,5.61,.79,.17,ivory)
 box(-1.85,1.39,.02,1.53,1.66,.2,teal)
 for(let j=0;j<2;j++)box(.89,.53,.27+j*.23,3.24,.09,.2,0xb3714a)
 for(const x of [-.49,2.3])box(x,.23,.34,.1,.49,.35,ink)
 for(const s of [-1,1]){
  sign(root,ut?'大学城    →    石牌':'石牌    →    大学城',0,2.61,.14+s*.099,5.37,.68,s>0?0:PI,null,'#123f44')
  sign(root,'校巴站',-1.85,1.67,.13*s,1.35,.48,s>0?0:PI,null,'#fff0c3')
  sign(root,'穿梭巴士',-1.85,1.05,.13*s,1.14,.38,s>0?0:PI,'#f8b954','#132b37')
 }
 // Low-floor shuttle, with wheel wells, windscreen, running lights and route boards.
 const z=-3.45
 box(0,1.61,z,9.7,2.6,2.52,ivory,0,.2)
 box(0,.95,z,9.78,1.04,2.57,teal,0,.15)
 box(0,2.98,z,9.31,.21,2.24,ivory,0,.09)
 box(1.2,3.19,z,3,.28,1.58,stone,0,.1)
 for(const s of [-1,1]){
  box(4.86*s,2,z,.08,1.35,2.28,ink)
  for(let j=0;j<2;j++)box(4.917*s,1.01,z+.78*(j?1:-1),.06,.24,.57,s>0?brass:red)
  for(const x of [-3.12,3.03]){
   tube(x,.544,z+1.14*s,x,.544,z+1.35*s,.54,0x242b35)
   tube(x,.544,z+1.35*s,x,.544,z+1.37*s,.3,stone)
  }
  for(let j=0;j<8;j++)box(-4+j*1.14,2.15,z+1.269*s,1.08,1.14,.047,j%3?glass:ink)
  box(0,1.47,z+1.3*s,9.49,.09,.065,brass)
  sign(root,'华南师范大学   SCNU',0,.98,z+1.31*s,4.31,.56,s>0?0:PI,null,'#fff2d3')
 }
 k.finish()
 return root
}

function paint(){
 const scale=3
 const img=document.createElement('canvas'),mask=document.createElement('canvas')
 img.width=W*scale;img.height=H*scale;mask.width=W;mask.height=H
 const ctx=img.getContext('2d'),m=mask.getContext('2d')
 ctx.scale(scale,scale)
 const fill=(path,color,id,w=0)=>{
  for(const g of id==null?[ctx]:[ctx,m]){
   g.fillStyle=g.strokeStyle=g===ctx?color:'rgb('+id*32+',0,0)'
   if(w){g.lineWidth=w;g.lineCap='round';g.lineJoin='round';g.stroke(path)}
   else g.fill(path)
  }
 }
 const path=(ps)=>{const p=new Path2D();for(const [x,z] of ps)p.lineTo(x,z);return p}
 const rect=(x,z,w,d,c,id)=>{const p=new Path2D();p.rect(x-w/2,z-d/2,w,d);fill(p,c,id)}
 const line=(ps,w,c,id)=>fill(path(ps),c,id,w)
 const disk=(x,z,r,c,id)=>{const p=new Path2D();p.arc(x,z,r,0,2*PI);fill(p,c,id)}
 rect(670,430,1344,864,'#91ab73',0)
 const grass='#89b46c',pave='#dfd8c8',asphalt='#909b9d'
 for(const pts of [bounds,housing]){const p=path(pts);p.closePath();fill(p,grass,1);fill(p,'#c9cbb6',2,6)}
 line([[838,278],[805,403],[797,573],[774,701]],21,asphalt,0)
 line([[838,278],[805,403],[797,573],[774,701]],.45,'#fff1bf')
 fill(path(park),'#72a957',1)
 for(const r of roads)line(r,15,'#d5d0bd',2)
 for(const [i,r] of roads.entries()){
  line(r,i?8.4:14,asphalt,3)
  ctx.setLineDash([3,4]);line(r,.26,'#f9edc0');ctx.setLineDash([])
 }
 // The west entrance is a low stone monument on a planted median, with an open axis beyond it.
 for(const g of [ctx,m]){g.save();g.translate(375,159);g.rotate(-.79)}
 rect(0,14,57,91,pave,2)
 for(let j=-3;j<=3;j++)rect(j*3.94,-16,.089,29,'#bdb6a4')
 for(let j=0;j<8;j++)rect(0,-2-j*4,27,.079,'#bdb6a4')
 for(const side of [-1,1]){
  rect(side*17,14,7,91,asphalt,3)
  rect(side*23.5,15,4.8,89,grass,1)
  rect(side*13,15,.19,87,'#aa9d80')
 }
 rect(0,30,24,65,'#80ad5e',1)
 rect(0,17,25,3.2,pave,2)
 rect(0,45,25,3.2,pave,2)
 rect(0,0,27,4.9,'#968266',5)
 for(const g of [ctx,m])g.restore()
 // Pedestrian spine, tiled plazas and paved approaches.
 for(const [x,z,w,d] of [[678,528,151,41],[499,499,164,19],[511,314,67,44],[647,716,104,26],[853,511,83,26],[728,416,52,17]]){
  rect(x,z,w,d,pave,2)
  for(let j=-w/2;j<w/2;j+=4)rect(x+j,z,.09,d,'#bfb9ad')
  for(let j=-d/2;j<d/2;j+=4)rect(x,z+j,w,.09,'#bfb9ad')
 }
 for(const [x,z,r] of [[493,296,30],[412,207,21],[688,514,18],[969,506,21],[1070,501,34],[449,516,15]]){
  disk(x,z,r,pave,2);disk(x,z,r-2,'#b47a60');disk(x,z,r-3.3,pave);disk(x,z,r*.52,'#c4b59d');disk(x,z,r*.47,pave)
 }
 line([[848,510],[925,511],[993,486],[1100,525],[1155,486]],5,pave,2)
 line([[505,758],[571,720],[589,677],[610,636],[607,601],[621,574],[646,536]],6,pave,2)
 const pond=path(lake);pond.closePath()
 fill(pond,pave,2,7.6);fill(pond,'#8cae69',1,4.48);fill(pond,'#b5b198',2,1.2);fill(pond,'#478e94',4)
 for(const [x,z] of [[728,348],[855,644]]){
  const p=new Path2D();p.roundRect(x-32,z-56,64,112,31)
  fill(p,'#b05947',6)
  for(let i=1;i<=6;i++){const l=new Path2D();l.roundRect(x-32+i*1.3,z-56+i*1.3,64-i*2.6,112-i*2.6,31-i*1.3);fill(l,'#f9dcc1',null,.19)}
  const l=new Path2D();l.roundRect(x-23,z-47,46,94,23);fill(l,'#569953',7)
  for(let i=-4;i<=4;i++)rect(x,z+i*7,38,7,i%2?'#589e56':'#64a85f')
  ctx.strokeStyle='#f7f7ee';ctx.lineWidth=.32;ctx.strokeRect(x-19,z-31,38,62);ctx.strokeRect(x-19,z,38,31)
  ctx.beginPath();ctx.arc(x,z,6.2,0,2*PI);ctx.stroke()
  for(const s of [-1,1])ctx.strokeRect(x-10,z+31*s,20,-9*s)
 }
 for(const x of [683,712]){rect(x,254,26,45,'#388995',6);ctx.strokeStyle='#eeeecc';ctx.strokeRect(x-10,234,20,40);ctx.strokeRect(x-10,254,20,20)}
 for(const b of towers){
  const {x,z,w,d,yaw,style}=b
  for(const g of [ctx,m]){g.save();g.translate(x,z);g.rotate(-yaw)}
  if(style==='gym'||style==='round')rect(0,d*.5+6,style==='gym'?24:40,22,pave,2)
  rect(0,2,w+5,d+7,'#cbbfab',2)
  rect(0,d*.5+3,min(w,26),style==='library'?28:11,pave,2)
  if(style==='round')disk(0,0,d/2,'#b8afa0',5)
  else rect(0,0,w,d,'#9e9d94',5)
  for(const g of [ctx,m])g.restore()
 }
 rect(797,510,108,11,pave,2)
 rect(695,496,10.5,3.3,'#b8aaa0',5);rect(695,499,6.7,1.15,'#b8aaa0',5)
 const pixels=m.getImageData(0,0,W,H).data,raster=new Uint8Array(W*H),floor=new Uint8Array(W*H*16)
 for(let j=0;j<W*H;j++){
  const r=raster[j]=round(pixels[j*4]/32),v=(!r||r===4||r===5)?255:5
  const i=(j%W)*4+(j/W|0)*S*4
  floor[i]=floor[i+1]=floor[i+2]=floor[i+3]=v
 }
 for(let j=0;j<H;j++)for(let k=1;k<4;k++)floor.copyWithin((4*j+k)*S,4*j*S,(4*j+1)*S)
 for(let x=744;x<=850;x+=.25)for(let z=504;z<=516;z+=.25){
  floor[round(z*4)*S+round(x*4)]=abs(z-510)>4.8?255:round(5+min(32,x-744,850-x)*6.4)
 }
 return {img,raster,floor}
}

export function canopy(tiles){
  const vertices=[],uv=[],indices=[]
  for(let i=0;i<3;i++){
   const a=i*PI/3,tile=tiles[i],x=tile%8/8,y=(tile>>3)/8
   for(const s of [-1,1])for(const u of [-1,1]){
    vertices.push(u*.5*cos(a),s*.5,u*.5*sin(a))
    uv.push(x+(u<0?.001:.124),y+(s<0?.124:.001))
   }
   const j=i*4
   indices.push(j,j+1,j+3,j,j+3,j+2)
  }
  const g=new T.BufferGeometry()
  g.setAttribute('position',new T.Float32BufferAttribute(vertices,3))
  g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));g.setIndex(indices);g.computeVertexNormals()
  return g
 }

export function university(scene,leafAtlas,reflect=false){
 const {floor,raster,img}=paint()
 const root=group(scene,'广州大学城 · 小谷围'),mat=new T.MeshLambertMaterial(),parts=new Map(),near=[]
 const plane=new T.CanvasTexture(img);plane.colorSpace=T.SRGBColorSpace;plane.anisotropy=4
 const turf=new T.Mesh(new T.PlaneGeometry(W,H),new T.MeshLambertMaterial({map:plane}))
 turf.position.set(W/2,.1,H/2);turf.rotation.x=-PI/2;turf.receiveShadow=true;root.add(turf)
 const cube=new T.BoxGeometry(),crown=new T.DodecahedronGeometry(1,0),tube=new T.CylinderGeometry(1,1,1,28)
 const o=new T.Object3D()
 // Reuse the atlas already loaded for Shipai. Cutout planes share a draw call per grove.
 const leaves=new T.MeshLambertMaterial({map:leafAtlas,alphaTest:.46,side:T.DoubleSide,emissive:0x0c1a07})
 const leafy=canopy([1,5,7]),blooming=canopy([10,11,12])
 const inked=img.getContext('2d'),shade=document.createElement('canvas')
 shade.width=shade.height=64
 const shade2d=shade.getContext('2d'),wash=shade2d.createRadialGradient(32,32,0,32,32,32)
 wash.addColorStop(0,'#112d27aa');wash.addColorStop(.47,'#22452955');wash.addColorStop(1,'#1c352500')
 shade2d.fillStyle=wash;shade2d.fillRect(0,0,64,64)
 let seed=630519
 const rand=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296)
 function add(geo,x,y,z,w,h,d,c,yaw=0,tilt=0,detail=false){
  const key=[geo.id,x/110|0,z/110|0,+detail].join('.')
  if(!parts.has(key))parts.set(key,{geo,x,z,detail,list:[]})
  o.position.set(x,y,z);o.scale.set(w,h,d);o.rotation.set(0,yaw,tilt,'YXZ')
  o.updateMatrix();parts.get(key).list.push([o.matrix.clone(),c])
 }
 const box=(...args)=>add(cube,...args)
 function mark(text,x,y,z,w,h,yaw=0,bg=null,color='#133655',script=false){
  sign(root,text,x,y,z,w,h,yaw,bg,color,script)
  const el=root.children.at(-1);if(reflect&&z>520&&x<750)el.layers.enable(2);near.push([el,x,z,133])
 }
 function block(b){
  const {x,z,w,d,n,style:t,name,yaw:a}=b
  const C=cos(a),D=sin(a),X=(u,l)=>x+u*C+l*D,Z=(u,l)=>z-u*D+l*C
  function B(u,y,l,W,H,L,c,detail=false){box(X(u,l),y,Z(u,l),W,H,L,c,a,0,detail)}
  const y=n*3.46+1.7,f=d*.5,food=t==='food',dorm=t==='dorm',lib=t==='library',gym=t==='gym',arts=t==='arts',roundHall=t==='round'
  const humanities=b.id.startsWith('utW')
  const trim=humanities?0x85785d:t==='teach'?0xa79472:food?0xd09b54:t==='science'?0x83655b:dorm?0xc47755:arts?0xb55344:teal
  const tools={B,X,Z,x,z,a,y,box,add,mark,tube}
  if(roundHall)concert(tools)
  else if(gym)sportsHall(tools)
  else{
   B(0,y/2,0,w,y,d,ivory)
   B(0,y+.04,0,w+1.35,.6,d+1.45,stone)
   B(0,y+1,-1,w*.56,2,d*.6,0xb1b6ae)
   if(t==='swim'){
    B(0,y*.47,0,w+.3,y*.78,d+.31,0x497784)
    for(let j=-1;j<=1;j+=2){
     box(X(j*w*.25,0),y+4,Z(j*w*.25,0),w*.56,1.4,d+8,0xc0ccd0,a,-j*.245)
     B(j*w*.5,7,0,2,14,d+2,stone)
    }
    for(let i=-9;i<=9;i++)B(i*w/20,7,f+.31,.51,14,.62,ivory)
    box(x,y+7,z,1.31,1.5,d+10,teal,a)
   }else{
    const fields=max(4,round(w/(lib?4.2:4.8)))
    for(let j=0;j<n;j++){
     const Y=2.58+j*3.46
     for(const s of [-1,1]){
      B(0,Y,s*(f+.03),w-2,lib?3.26:2.16,.14,j%3===2?0x486f7c:glass)
      B(0,Y-1.12,s*(f+.36),w-.6,.24,dorm?1.94:.89,stone)
      if(dorm||food)B(0,Y-.69,s*(f+.99),w-.62,.66,.24,j%2?0xf2e0bd:0xf4e7cd)
     }
     B(0,Y,0,w+.22,1.96,d-3,0x496b72)
    }
    for(let j=0;j<=fields;j++){
     const u=(j/fields-.5)*(w-1.6)
     for(const s of [-1,1]){
      B(u,y/2,s*(f+.34),lib?.27:j%3===0?1.18:.53,y,.77,j%3===0&&!lib?trim:ivory)
      if(j<fields)B(u+(w-1.6)*.5/fields,y/2,s*(f+.13),.105,y,.14,stone,true)
     }
    }
    for(let j=0;j<3;j++)B(0,y/2,(j-1)*(d-2)*.44,w+.7,y,.52,ivory)
    if(lib)library(tools)
    else if(!dorm){
     B(-w*.34,y*.49,f+.44,4.53,y+.99,1.38,trim)
     for(let j=0;j<n;j++)B(-w*.34,2.33+j*3.46,f+1.2,2.76,2.05,.21,glass,true)
    }
   }
  }
  if(humanities||t==='science'||t==='teach'){
   for(const dir of [-1,1]){
    for(let j=0;j<n;j++){
     B(0,3.86+j*3.46,dir*(f+.54),w+.29,.27,1.33,0xede5ce)
     if(humanities||t==='teach')B(0,1.79+j*3.46,dir*(f+.79),w-.4,.47,.3,0xd1c3a3)
    }
    B(0,y-.21,dir*(f+.5),w+1.86,.74,2.2,ivory)
   }
   if(t==='science'){
    B(w*.37,y/2+.96,0,5.4,y+1.93,d+.6,0xe0d8c1)
    B(w*.37,y/2+.68,f+.57,3.96,y-.68,.6,0x30687b)
    for(let j=0;j<n;j++)B(w*.37,1.35+j*3.46,f+.92,4.14,.2,.16,ivory)
    B(w*.37,y-1.3,f+1.05,4.82,2.42,.21,0xece3ce)
    mark(name.split(' · ')[0],X(w*.37,f+1.19),y-1.32,Z(w*.37,f+1.19),4.14,1.45,a)
   }
  }
  // Low windows, sun screens and balcony rails, only visible up close.
  if(!roundHall&&!gym&&t!=='swim'){
   const bays=round(w/4.8)
   for(let j=0;j<n;j++){
    const y0=2.58+j*3.46
    for(let i=0;i<bays;i++){
     const u=(i+.5-bays/2)*(w-1.6)/bays
     if(j<2&&abs(u)<(lib?15:8))continue
     const pane=[0x486671,0x587985,0x527582,0x3a6273,0x6b8286][(j*13+i*7+n)%5]
     B(u,y0,f+.15,3.96,lib?3.08:1.94,.09,pane,true)
     B(u,y0,f+.25,.078,lib?3.12:1.97,.12,ivory,true)
     if(dorm){
      B(u,y0+.12,f+1.13,4.4,.08,.08,ink,true)
      for(const s of [-1,1])B(u+s*1.38,y0-.164,f+1.13,.077,.6,.077,ink,true)
      if((i*3+j)%4===1)B(u,y0+.31,f+.67,1.23,.88,.11,0x92c5c6,true)
     }else if(!lib&&((i+j*3)%3===1||t==='science')){
      B(u+1.29,y0-.82,f+.51,.9,.57,.58,0xd3d5c9,true)
      B(u+1.19,y0-.82,f+.81,.46,.4,.03,0x667882,true)
     }
    }
    B(0,y0+.49,f+.25,w-1.1,.093,.11,stone,true)
    for(const side of [-1,1]){
     for(let k=-1;k<=1;k+=2)B(side*(w*.5+.16),y0,k*d*.295,.27,2.3,d*.27,ivory,true)
     B(side*(w*.5+.21),y0,0,.26,2.21,1.24,trim)
    }
   }
  }
  const lift=gym?3.3:roundHall?1.3:0
  function door(u,Y,...args){B(u,Y+lift,...args)}
  const width=dorm?6.3:lib?23:12
  door(0,2.12,f+.68,width,4.3,1.43,ink)
  door(0,2.1,f+1.45,width*.85,3.88,.16,0x507c85)
  door(0,2.94,f+1.62,width*.85,.09,.07,ivory)
  door(0,1.52,f+1.64,width*.84,.116,.09,0xa3bbc2)
  for(const s of [-1,1]){
   door(s*.31,1.55,f+1.76,.061,.73,.065,brass)
   door(s*(width*.46),2.13,f+1.57,.46,1.11,.14,brass)
   door(s*(width*.5+.767),2.29,f+3,.61,.39,.62,trim)
  }
  for(let j=-2;j<=2;j++)door(j*width*.21,2.11,f+1.55,.158,3.97,.13,stone)
  door(0,4.49,f+1.23,width+3,.41,6.74,ivory)
  if(!lift)door(0,5.12,f+4.53,width+3,lib?.34:1.58,.32,trim)
  if(!lib&&!roundHall&&!gym)mark(name,X(0,f+4.74),5.14,Z(0,f+4.74),min(width+1,name.length*1.08+.52),1.12,a,null,'#fff4d4')
  for(const s of [-1,1]){
   door(s*(width*.5+.76),2.33,f+3,.59,4.56,.59,ivory)
   if(lift)continue
   door(s*(width*.5+3.1),.43,f+3,3.6,.66,2.16,0xa3755c)
   add(crown,X(s*(width*.5+3.1),f+3),1.11,Z(s*(width*.5+3.1),f+3),1.82,.84,1.2,0x548447,a)
  }
  if(!lift)for(let j=0;j<4;j++)door(0,.2+j*.084,f+1.61+(3-j)*.47,width,.174,.56,stone)
 }
 for(const b of towers)block(b)
 artsCourt({box,mark})
 connectingWalks({box})
 // Main gate and the south entrance.
 function gate(x,z,a,major){
  const X=(i,l=0)=>x+i*cos(a)+l*sin(a),Z=(i,l=0)=>z-i*sin(a)+l*cos(a)
  if(major)return mainGate({X,Z,a,box,mark,add,crown})
  const B=(i,y,d,w,h,c)=>box(X(i),y,Z(i),w,h,d,c,a)
  for(const s of [-1,1]){
   B(s*10,4,3.4,2.6,8,ivory);B(s*14,2.1,4,5.6,4.2,glass)
   B(s*14,4.4,5,6.21,.49,ivory)
   B(s*23,1.01,1,14,2,0xaa6550)
   for(let i=0;i<6;i++)B(s*(17+2*i),2.7,.19,.17,2,teal)
  }
  B(0,8.34,3.69,26,2.47,ivory);B(0,9.71,4.4,28,.31,0xa44432)
  for(const s of [-1,1])mark('华南师范大学 · 南门',X(0,s*1.89),8.4,Z(0,s*1.89),16,1.95,a+(s<0?PI:0),null,'#a4302c')
 }
 gate(375,159,.79,true);gate(611,770,0,false)
 // Raised pedestrian link over Zhonghuan Road. Rise matches collision grid to within 2 cm.
 for(const [u,v,y,a] of [[744,776,2.13,.1273],[776,818,4.18,0],[818,850,2.13,-.1273]]){
  const x=(u+v)/2,w=v-u+.31
  box(x,y-.205,510,w,.414,10.1,0xe5dcc5,0,a)
  for(const s of [-1,1]){
   for(const h of [.25,1.15])box(x,y+h,510+s*4.9,w,.15,.17,teal,0,a)
   for(let i=u;i<=v;i+=2)box(i,y+(i-x)*Math.tan(a)+.6,510+s*4.9,.092,1.15,.092,teal)
  }
 }
 for(const x of [774,820])box(x,1.92,510,1.54,3.92,8.51,stone)
 for(let i=-2;i<=2;i++)box(797+i*9,4.18,510,.18,.053,9.43,brass)
 for(const s of [-1,1])mark('华 师 天 桥',797,4.62,510+5.08*s,11,1.24,s<0?PI:0,'#174856')
 for(const [x,z] of [[728,348],[855,644]])for(const s of [-1,1]){
  for(const side of [-1,1])box(x+side*4,1.41,z+s*31,.15,2.69,.15,ivory)
  box(x,2.78,z+s*31,8.12,.15,.15,ivory)
 }
 for(const [id,name,x,z] of cityStages){
  box(x+5,1.28,z,1.59,2.4,.22,0x993343)
  for(const s of [-1,1])mark('烟花台',x+5,1.46,z+.12*s,1.44,.64,s<0?PI:0,null,'#fff2cf')
 }
 busStop(root,true)

 const ripple=yanLake(root,reflect)
 // A short railing protects the promenade, leaving the planted west bank open.
 for(const [i,[x,z]] of lake.entries()){
  if(x<592||z<563||z>673)continue
  const [x1,z1]=lake[(i+1)%lake.length],d=hypot(x1-x,z1-z)
  for(let j=0;j<d;j+=4){
   const u=x+(x1-x)*j/d,v=z+(z1-z)*j/d
   box(u,.53,v,.22,1.1,.22,0x794e36)
  }
  box((x1+x)/2,.98,(z1+z)/2,d,.153,.16,0x845037,-Math.atan2(z1-z,x1-x))
 }
 function tree(x,z,h,flower=false){
  const a=rand()*PI
  inked.drawImage(shade,x-h*.59,z-h*.46,h*.98,h*.87)
  add(flower?blooming:leafy,x,h*.84,z,h*1.14,h*1.04,h*1.14,0xffffff,a)
  add(flower?blooming:leafy,x+cos(a)*.68,h*.72,z+sin(a)*.68,h*.89,h*.78,h*.89,0xdedfd2,a+.48,0,true)
  box(x,h*.32,z,.39,h*.64,.4,0x644937,.46)
  box(x,.68,z,.41,1.16,.42,0xf3ead4,.46,0,true)
  for(const s of [-1,1]){
   box(x+s*.69,h*.55,z,.24,h*.35,.21,0x765638,0,-s*.59,true)
  }
 }
 const noTree=(x,z)=>townSpots.some(q=>hypot(x-q.x,z-q.z)<7)
 const grass=(x,z)=>raster[round(x)+round(z)*W]===1&&!noTree(x,z)
 const placed=new Set()
 function plant(x,z,bloom){
  // Preserve views from the music forecourt and central library steps.
  if(Math.abs((x-487)*.697+(z-209)*.717)<20&&z>209&&z<270&&x>422)return
  if(x>425&&x<467&&z>237&&z<262)return
  if(x>662&&x<710&&z>473&&z<540)return
  if(x>527&&x<575&&z>536&&z<655)return
  if(hypot(x-375,z-159)<56)return
  const key=round(x/6)*1000+round(z/6)
  if(!placed.has(key)&&grass(x,z)&&grass(x-2,z)&&grass(x+2,z)){
   placed.add(key);tree(x,z,5.6+4*rand(),bloom)
  }
 }
 for(const r of roads)for(let i=1;i<r.length;i++){
  const [x,z]=r[i-1],dx=r[i][0]-x,dz=r[i][1]-z,L=hypot(dx,dz)
  for(let j=4;j<L;j+=10.4)for(const s of [-1,1])plant(x+(dx*j+s*dz*10)/L,z+(dz*j-s*dx*10)/L,rand()<.13)
 }
 for(let i=0;i<2100;i++){
  const x=rand()*1277,z=rand()*842
  plant(x,z,x>450&&x<650&&z>518&&z<739||rand()<.054)
 }
 palms({box,add,tube,crown,obstacle})
 // Rebated paving along the lake, trees in the gaps between the west-bank buildings.
 for(const [x,z] of [[559,546],[559,564],[551,587],[546,603],[548,622],[543,638],[593,519],[581,523],[615,521],[619,599],[614,609],[600,629],[605,644],[535,752],[510,754],[492,742]]){
  if(floor[4*x+4*z*S]===5)tree(x,z,x<560&&z<650?4.1+rand()*1.16:7.3+rand()*3,rand()<.21)
 }
 // Low waterside greenery in front of the gallery, with breaks for the two paths.
 for(const [a,b,x,slope] of [[543,567,562,-.17],[583,608,552,-.14],[623,648,546,-.09]]){
  for(let z=a;z<b;z+=1.34){
   const u=x+(z-a)*slope,h=.42+rand()*.63
   add(crown,u,.49,z,1.36,h,1.33,[0x527536,0x465f34,0x86a345][round(rand()*2)])
   if(rand()<.57)add(leafy,u,.91,z,2.84,1.73,2.7,0x92b678,rand()*PI)
  }
 }
 for(const [x,z] of [[465,370],[543,348],[520,320],[638,475],[997,517],[1094,513],[488,267],[555,512],[712,532],[872,517]]){
  for(let j=-4;j<=4;j++)if(grass(x+2*j,z))add(crown,x+2*j,.71,z,1.4,.77,1.36,j%3===0?0x679240:0x4f732e)
 }
 // A distant tree line and low neighbouring blocks keep the gates from opening on a void.
 for(const boundary of [bounds,housing])for(let i=0;i<boundary.length;i++){
  const [x,z]=boundary[i],[u,v]=boundary[(i+1)%boundary.length],len=hypot(u-x,v-z)
  for(let j=0;j<len;j+=7){
   const X=x+(u-x)*j/len+(v-z)*24/len,Z=z+(v-z)*j/len-(u-x)*24/len
   if(X>755&&X<842&&Z>280&&Z<710)continue
   if(X>0&&X<W&&Z>0&&Z<H&&raster[round(X)+round(Z)*W]!==0)continue
   const h=8+rand()*6
   add(leafy,X,h*.62,Z,h*1.21,h,h*1.21,0xe6ead9,rand()*PI)
   box(X,h*.26,Z,.46,h*.57,.46,0x73584d)
  }
 }
 for(const [x,z] of [[255,92],[272,49],[323,40],[215,101],[369,739],[361,816],[731,782],[772,189],[1141,317],[348,548],[332,603],[292,479],[260,475],[153,440],[962,232],[1094,737],[976,756]]){
  const n=4+round(rand()*5)
  box(x,1.65*n,z,39,n*3.3,24,0xc7c5b7)
  for(let j=0;j<n;j++)box(x,2+j*3.3,z,39.25,1.6,24.24,0x789191)
  for(let i=-2;i<=2;i++)box(x+i*9.5,n*1.65,z,2,n*3.3,24.4,0xcec6b7)
 }
 for(let j=0;j<18;j++){
  const x=623+j*7.52
  if(abs(x-685)<17||abs(x-677)<6)continue
  for(const z of [502,533]){
   if(x>738||z===533&&abs(abs(x-685)-32)<9)continue
   tree(x,z,7.63+rand(),j%4===0)
   obstacle(x,z,5.72,2.57)
   box(x,.35,z,5.72,.52,2.57,stone)
   for(let k=-1;k<=1;k++)add(crown,x+k*1.9,.97,z,1.24,.74,1.13,0x63933a)
  }
 }
 for(const [ax,az,bx,bz] of walks){
  const d=hypot(bx-ax,bz-az)
  for(let j=8;j<d;j+=22){
   const x=ax+(j*(bx-ax)+5*(bz-az))/d,z=az+(j*(bz-az)-5*(bx-ax))/d
   if(!grass(x,z))continue
   obstacle(x,z,.18,.18)
   box(x,1.98,z,.12,3.94,.12,ink);box(x,4.21,z,.46,.74,.46,0xffedbe);box(x,4.62,z,.65,.105,.65,ink)
  }
 }
 for(let j=0;j<6;j++){
  const x=698+j*5
  box(x,.53,511,3.19,.16,.64,0x975f41)
  for(const s of [-1,1])box(x+s,.28,511,.164,.51,.52,ink)
 }
 // Use the same collision surface for motion, routes and moving companions.
 function obstacle(x,z,w,d,value=255){
  const a=round((x-w*.5)*4),b=round((x+w*.5)*4)
  for(let i=round((z-d*.5)*4);i<=round((z+d*.5)*4);i++)floor.fill(value,i*S+a,i*S+b+1)
 }
 for(const {x,z,style,yaw,w,d} of towers){
  const width=style==='dorm'?6.3:style==='library'?23:12
  const at=(u,l,size,depth,v)=>obstacle(x+u*cos(yaw)+l*sin(yaw),z-u*sin(yaw)+l*cos(yaw),size,depth,v)
  for(const s of [-1,1]){
   at(s*(width*.5+.75),d*.5+3,.57,.57)
   if(!['round','gym'].includes(style))at(s*(width*.5+3.1),d*.5+3,2.72,1.55)
  }
  for(let j=0;j<=width*2;j++){
   const u=j/2-width*.5
   at(u,d*.5+.8,.58,1.53)
   for(let k=0;k<4;k++)at(u,d*.5+1.65+(3-k)*.46,.57,.56,14+k*4)
  }
 }
 for(const b of towers)stairs(b,localBox(b),floor,S)
 function localBox({x,z,yaw}){
  return (u,y,v,w,h,d,c)=>box(x+u*cos(yaw)+v*sin(yaw),y,z-u*sin(yaw)+v*cos(yaw),w,h,d,c,yaw)
 }
 for(const b of towers.filter(b=>b.id.startsWith('utW'))){
  const x=b.x+b.w/2
  obstacle(x+.036,b.z,.68,b.d-.3)
  for(const s of [-1,1])obstacle(x+.69,b.z+s*(b.d/2-3),1.5,4.67)
 }
 for(const s of [-1,1]){
  for(let i=9;i<30;i+=.5){
   const t=i<17?2.4:.82
   obstacle(611+i*s,770,t,t)
  }
  for(let j=0;j<5;j++)obstacle(375+cos(.79)*s*(20+1.33*j),159-sin(.79)*s*(20+1.33*j),.22,.22)
 }
 for(let j=0;j<6;j++)obstacle(698+j*5,511,3.19,.64)
 for(const [,,x,z] of cityStages)obstacle(x+5,z,1.59,.22)
 // Two hard courts with a central mesh net.
 for(const x of [683,712]){
  box(x,.76,254,22,1.08,.054,0x374b4c)
  box(x,1.31,254,22,.067,.075,ivory)
  for(const s of [-1,1])box(x+s*11,1,254,.12,1.8,.12,teal)
  obstacle(x,254,22,.18)
 }
 for(const {geo,x,z,detail,list} of parts.values()){
  const cutout=geo===leafy||geo===blooming
  const mesh=new T.InstancedMesh(geo,cutout?leaves:mat,list.length)
  const color=new T.Color()
  list.forEach(([m,c],i)=>{mesh.setMatrixAt(i,m);mesh.setColorAt(i,color.setHex(c))})
  mesh.computeBoundingSphere()
  mesh.castShadow=!detail;mesh.receiveShadow=!cutout;root.add(mesh)
  const sp=mesh.boundingSphere
  if(reflect&&!detail&&hypot(sp.center.x-564,sp.center.z-623)<sp.radius+145)mesh.layers.enable(2)
  near.push([mesh,sp.center.x,sp.center.z,sp.radius+(detail?66:300)])
 }
 parts.clear()
 const lanterns=group(root,'明德灯会'),k=kit(lanterns)
 for(const [x,z] of [[509,303],[686,508],[927,514],[412,200],[596,591]]){
  for(let i=-3;i<=3;i++)for(const s of [-1,1]){
   const u=x+i*6,v=z+s*9
   k.tube(u,0,v,u,4.29,v,.061,ink)
   k.egg(u,4.26,v,.435,.56,.435,-0xe43822)
   k.tube(u,3.77,v,u,3.39,v,.052,-brass)
  }
 }
 k.finish()
 return {floor,raster,root,graph:null,edges:null,tick(p,snow,night,t){
  ripple(p,t,night)
  lanterns.visible=night
  turf.material.emissive.setHex(snow?0x88939e:0x000000)
  leaves.emissive.setHex(snow?0x445362:0x0c1a07)
  mat.emissive.setHex(snow?0x252831:0x000000)
  for(const [o,x,z,r] of near)o.visible=abs(p.x-x)<r&&abs(p.z-z)<r
 }}
}
