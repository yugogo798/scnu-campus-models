import * as T from 'three'
import {kit,group} from './fleet.js'
const {sin,cos,PI}=Math
export const stages=[['gate','正门 · 木棉迎新',187.7,746],['hallwest','一课西 · 星河书卷',110,565],['track','西田径场 · 金穗流光',282,280]]
export function sign(root,title,x,y,z,w,h,yaw=PI,bg='#183951',ink='#ffeac3',script=false){
 const c=document.createElement('canvas');c.width=Math.min(1024,Math.round(100*w/h));c.height=100
 const a=c.getContext('2d')
 if(bg){a.fillStyle=bg;a.fillRect(0,0,c.width,100);a.strokeStyle=ink;a.lineWidth=2;a.strokeRect(5,5,c.width-10,90)}
 a.fillStyle=ink;a.textBaseline='middle';a.textAlign='center';a.font='bold '+(bg?66:88)+'px "Microsoft YaHei",sans-serif'
 if(script){
  a.font='bold 88px "STXingkai","KaiTi","FangSong",serif'
  a.shadowColor='#442815aa';a.shadowOffsetY=2.4;a.shadowOffsetX=1.7;a.shadowBlur=1.8
 }
 a.fillText(title,c.width/2,53,c.width-21)
 const map=new T.CanvasTexture(c);map.colorSpace=T.SRGBColorSpace;map.anisotropy=4
 const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map,transparent:!bg,alphaTest:.18}))
 m.position.set(x,y,z);m.rotation.y=yaw;root.add(m)
}
const ivory=0xf3e5d2,glass=0x355261,red=0xa5543f,iron=0x213741
export function campus(scene,map){
 const features=[]
 function feature(name,x,z,dist,build,yaw=0){
  const g=group(scene,name,x,0,z);g.rotation.y=yaw
  const k=kit(g);build(k,g);k.finish();features.push([g,dist])
 }
 function portal({box},g,name,x,z,s){
  box(x,1.96,z,6.6,3.9,1.3,iron)
  for(let i=-2;i<=2;i++){
   box(x+i*1.18,1.9,z+s*.674,1.11,3.3,.08,glass)
   box(x+i*1.18,1.4,z+s*.73,1.14,.09,.04,ivory)
   box(x+i*1.18+.45,1.46,z+s*.765,.055,.74,.05,0xd09854)
  }
  for(const f of [-1,1]){
   box(x+f*3.38,2,z,.52,4,1.9,ivory)
   box(x+f*2.96,2.9,z+s*.86,.16,.66,.14,-0xffdf87)
  }
  box(x,3.72,z+s*.68,8.1,.28,2.5,iron)
  box(x,4.39,z,7.5,1.14,1.5,ivory)
  sign(g,name,x,4.4,z+s*.775,7.28,1,s<0?PI:0)
 }
 feature('砺儒楼',446.5,485,410,(k,g)=>{
  const {box}=k
  box(0,.14,1,83,.28,48,0xd2c9b8)
  for(let i=-38;i<40;i+=4)box(i,.284,1,.04,.006,48,0xb5aa9e)
  for(const s of [-1,1]){
   box(s*26.5,12,0,18,24,38,red)
   box(0,12,s*13.5,35,24,11,0xb5634e)
   box(0,12,s*18.94,13,23.6,.25,glass)
   for(let i=-4;i<=4;i++)box(i*1.47,12,s*19.2,.14,23.4,.34,ivory)
   for(let i=0;i<6;i++){
    const y=2.35+i*4
    for(let j=-8;j<=8;j++){
     if(Math.abs(j)<2)continue
     box(j*4.1,y,s*19,3.5,2.22,.14,glass)
     box(j*4.1,y,s*19.14,.1,2.22,.14,ivory)
     box(j*4.1,y-1.16,s*19.2,3.62,.13,.49,ivory)
     box(j*4.1+1.87,y,s*19.22,.28,4,.68,ivory)
    }
    for(let j=-4;j<=4;j++){
     box(s*35.51,y,j*4, .14,2.12,3.36,glass)
     box(s*35.67,y,j*4,.26,2.12,.1,ivory)
    }
    box(0,y+1.67,19*s,71.8,.32,.83,ivory)
    box(35.5*s,y+1.67,0,.82,.32,38,ivory)
   }
   box(0,24.46,s*13.7,73,.68,13,ivory);box(26.5*s,24.46,0,19,.68,39,ivory)
   box(0,5.5,s*19,16,.53,4,ivory)
   for(const d of [-1,1])box(d*6,2.8,s*20,.48,5.25,.48,ivory)
   portal(k,g,'教 师 教 育 楼',0,s*19,s)
   sign(g,'砺 儒 楼',0,10.62,19.45*s,10,2.36,s<0?PI:0,'#87382e')
  }
 })
 feature('东九',633,435.85,116,(k,g)=>{k.box(0,.14,-1.41,7.64,.28,3,0xc1b8ab);k.box(0,.08,-3.37,7.64,.16,1,0xd4cabc);k.box(0,2,.53,6.9,4,1.65,iron);portal(k,g,'东九学生宿舍',0,0,-1)})
 feature('陶南',548,540.6,126,(k,g)=>{
  k.box(0,.13,1.17,7.62,.26,2.6,0xc1b8ab);k.box(0,.07,2.95,7.62,.14,1,0xd4cabc)
  k.box(0,2,-.48,7,4,1.8,red);portal(k,g,'陶 南 宿 舍',0,0,1)
  for(const h of [9.6,13.35,17]){
   k.box(0,h,-.85,11,.19,1.6,ivory);k.box(0,h+.91,-.13,11,.067,.07,iron)
   for(let i=-15;i<=15;i++)k.box(i*.36,h+.46,-.13,.04,.9,.04,iron)
  }
 },.078)
 feature('文科楼院牌',119,338,123,({box},g)=>{
  // Existing fascia lists departments in small type. Use separate wall signs at each bay.
  for(const [i,s] of ['哲学与社会发展学院','历史文化学院','外国语言文化学院'].entries()){
   const x=[11.2,0,-11.2][i]
   if(i===1){
    box(0,4.45,-.32,16.4,1.79,.5,ivory)
    sign(g,'文  科  楼',0,4.45,-.605,16,1.72,PI,'#f0dfc4','#643027')
   }
   const z=i===1?-.4:1.76
   box(x,6.79,z,10.7,1.43,i===1?1:4.92,ivory)
   sign(g,s,x,6.79,z-(i===1?.51:2.47),10.55,1.32,PI,'#193d56','#fff4dc')
  }
 })
 feature('天人合一',447,707.5,100,({egg},g)=>{
  for(const [i,x] of [14,11,-11,-14].entries()){
   const h=[1.42,1.21,1.33,1.49][i],mat=new T.MeshStandardMaterial({color:0xc5b196,flatShading:true})
   const geo=new T.DodecahedronGeometry(1,1),pts=geo.attributes.position
   for(let j=0;j<pts.count;j++){
    const u=pts.getX(j),v=pts.getY(j),w=pts.getZ(j)
    pts.setXYZ(j,1.41*u+.11*v*sin(i),h*v,Math.max(-.61,w))
   }
   geo.computeVertexNormals()
   const m=new T.Mesh(geo,mat)
   m.position.set(x,.82,0);g.add(m)
   egg(x,.28,0,1.59,.26,1.16,0x73736a)
   sign(g,'天人合一'[i],x,1.055,-.617,1.36,1.18,PI,null,'#a2291e')
  }
 })
 for(const [id,name,x,z] of stages)feature(id+'烟花台',id==='hallwest'?x:x+5,id==='hallwest'?z-5:z,90,({tube,egg,box},g)=>{
  const y=map.at(g.position.x,g.position.z)
  tube(0,y,0,0,y+2.7,0,.08,red)
  for(const h of [2.35,2.9])egg(0,y+h,0,.33,.31,.33,-0xf04b32)
  box(0,y+1.58,0,2.86,.65,.22,red)
  for(const s of [-1,1])sign(g,'烟花台 · '+name.split(' · ')[1],0,y+1.58,.12*s,2.8,.61,s<0?PI:0,'#a8302c')
 },id==='hallwest'?PI/2:0)
 feature('湖畔台阶',618.5,353,130,({box})=>{
  for(const [i,h] of [.26,.40,.56,.72,.86].entries())box(.13+i*.5,h/2,0,.507,h,2.15,0xe2d6c0)
 })
 feature('湖心岛',660,343.5,200,({egg,tube},g)=>{
  const disk=new T.Mesh(new T.CylinderGeometry(1,1.09,1.25,40),new T.MeshLambertMaterial({color:0x789b54}))
  disk.scale.set(10.7,1,6.33);disk.position.y=.215;g.add(disk)
  for(let i=0;i<38;i++){
   const a=2*PI*i/38,x=10.57*cos(a),z=6.2*sin(a)
   if(z< -4&&x<2)continue
   egg(x,.25,z,1,.55+.16*sin(11*a),.86,i%2?0x879084:0x808578)
   if(i%3===0)for(let j=-2;j<3;j++)tube(x,.59,z,x+j*.19,1.3+.35*cos(j),z+.22,.062,0x839b3d,.013)
  }
  for(const [x,z] of [[4,1.5],[-3,3.5]]){
   tube(x,.79,z,x,5,z,.39,0x674732,.17)
   for(let j=0;j<6;j++){
    const u=x+2.45*cos(j),v=z+2.45*sin(j)
    tube(x,2.47,z,u,4.7,v,.16,0x674732,.07)
    egg(u,5+.48*sin(j*3),v,2.46,1.48,2.13,[0x487b43,0x326147,0x537739][j%3])
   }
   egg(x,6.6,z,3,1.7,2.7,0x699246)
  }
 })
 const bushGeo=new T.IcosahedronGeometry(1,0),mat=new T.MeshLambertMaterial(),matrix=new T.Object3D()
 function hedge(x,z,num,r,arc=false){
  const patch=new T.InstancedMesh(bushGeo,mat,num*3)
  for(let i=0;i<num;i++){
   const a=2*PI*i/num,u=x+(arc?cos(a)*r:(i/num-.5)*r),v=z+(arc?sin(a)*r:sin(i*3)*.44)
   const ground=map.at(u,v),y=ground>5?.12:ground
   for(let j=0;j<3;j++){
    const s=j===2?.16:.66+.21*cos(i*i+j)
    matrix.position.set(u+.31*sin(i+j),y+(j===2?.75:.23),v+.34*cos(i+j));matrix.scale.set(s,s*.9,s);matrix.rotation.y=i;matrix.updateMatrix()
    patch.setMatrixAt(i*3+j,matrix.matrix);patch.setColorAt(i*3+j,new T.Color(j===2?(i%2?0xf9d482:0xd85954):[0x537930,0x648934,0x3c693d,0x88a943][(i+j)%4]))
   }
  }
  scene.add(patch);features.push([{position:{x,z},set visible(on){patch.visible=on}},130])
 }
 hedge(379,451,38,6.4,true);hedge(379,451,18,3.1,true)
 for(const [x,z] of [[423,464],[470,464],[423,507],[470,507],[427,708],[468,708],[465,396],[494,379],[522,542],[568,538],[649,434],[607,435]])hedge(x,z,13,14)

}

