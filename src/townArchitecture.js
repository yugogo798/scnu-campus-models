// Separate silhouettes use the same instanced batches and culling as the rest of University Town.
import * as T from 'three'
const {sin,cos,atan2,hypot,PI}=Math
const porcelain=0xf4edda,slate=0x405056,cream=0xe5d9bb,glass=0x487787,metal=0xc2c5bf,pale=0xe9e8dc
export function artsCourt({box,mark}){
 // View from the lake, looking west. The stair cores sit inside the three footprints.
 for(const [id,end,z,d,h] of [[1,549.5,555,27,19],[2,540.5,598,27,22.46],[3,536.5,640,22,22.46]]){
  const B=(x,y,v,w,t,l,c,detail=false)=>box(end+x,y,z+v,w,t,l,c,0,0,detail)
  B(-.5,h/2,0,1.7,h,d-.25,slate)
  for(let y=1.58;y<h-1;y+=3.46){
   B(.41,y,0,.45,1.03,d,porcelain)
   B(.74,y+.48,0,1.29,.18,d,cream)
   for(let u=-10;u<=10;u+=2)B(.4,y+1.68,u,.12,2.24,.093,metal,true)
  }
  for(const sign of [-1,1]){
   const v=sign*(d*.5-3),H=h+(sign<0?6.5:3.8)
   B(-1.33,H/2,v,5.48,H,4.67,porcelain)
   B(1.47,H-2.34,v,.18,3.22,3.39,0x354342)
   B(-1.12,H-2.34,v+sign*2.35,4,3.23,.134,0x51615c)
   for(let i=0;i<9;i++)B(1.66,H-.97-i*.346,v,.24,.098,3.41,0x909887,true)
   B(-1.37,H+.13,v,5.92,.26,4.96,pale)
   B(1.42,(H-5)/2,v-1.93,.19,H-5,.19,cream)
   if(sign<0)mark('文'+id+'栋',end+1.61,H-6.72,z+v,3.44,1.24,PI/2,null,'#292928')
  }
 }
 // Two-storey glazed bridges above the public passages. Keep the ground clear.
 for(const [x,z,l,u] of [[537,576.5,16.4,19],[533.3,619.75,18.8,20.2]]){
  box(x,u-6.4,z,5.8,12.5,l,0xb6a580)
  box(x+3,u-6.9,z,.41,7.3,l-1.8,0x5297ac)
  for(let i=-3;i<=3;i++)box(x+3.26,u-6.9,z+i*(l-2)/7,.14,7.4,.12,pale)
  for(let j=0;j<=2;j++)box(x+3.26,u-3.25-j*3.65,z,.26,.17,l-1.59,porcelain)
  for(const s of [-1,1])box(x+3.08,u-7,z+s*(l/2-.4),.72,10.2,.78,porcelain)
  box(x,u,z,6.64,.34,l,cream)
  box(x,u-12.12,z,6.84,.93,l,porcelain)
 }
}
export function connectingWalks({box}){
 // Open-sided gallery down the eastern spine of the five parallel teaching wings.
 for(let j=0;j<4;j++){
  const z=401+24*j
  for(let floor=1;floor<=5;floor++){
   const y=1.05+3.46*floor
   box(565,y,z,7.8,.36,10.5,porcelain)
   if(floor===5)continue
   for(const u of [-3.72,3.72]){
    box(565+u,y+.53,z,.27,.88,10.36,cream)
    box(565+u,y+1.18,z,.096,.12,10.36,slate)
   }
  }
 }
 for(const z of [389,413]){
  for(let j=1;j<=5;j++){
   box(575,1.05+j*3.46,z,8.3,.33,6.5,porcelain)
   if(j<5)for(const s of [-1,1])box(575,1.57+j*3.46,z+3.08*s,8.3,.92,.27,cream)
  }
 }
}
export function concert({B,X,Z,a,x,z,box,mark,add,tube}){
 // Recessed glass behind the curved gallery and layered aluminium drum.
 add(tube,x,8.94,z,29.78,17.88,29.78,0x435660)
 add(tube,x,14.26,z,30.61,5.48,30.61,0xedece2)
 add(tube,x,17.47,z,29.85,.97,29.85,0x414f55)
 add(tube,x,19.24,z,30.03,2.81,30.03,0xb6bdbd)
 add(tube,x,20.63,z,30.14,.23,30.14,0xdde0d9)
 for(let i=0;i<36;i++){
  const theta=a+i*PI/18
  const post=(r,w,d,col)=>box(x+sin(theta)*r,5.88,z+cos(theta)*r,w,11.72,d,col,theta)
  if(i!==0&&i%2===0)post(30.03,1.01,1.57,pale)
  else post(29.8,.123,.25,0x96a5a9)
 }
 for(let j=1;j<=8;j++)add(tube,x,1.35*j,z,30.12,.143,30.12,metal)
 B(0,14.3,30.29,13.6,5.14,.64,0xedece2)
 mark('音 乐 厅',X(0,30.66),14.98,Z(0,30.66),9.4,2.42,a)
 mark('C O N C E R T    H A L L',X(0,30.68),13.18,Z(0,30.68),9.74,.79,a)
}
export function sportsHall({B,X,Z,a,box,mark,add}){
 // Two swept metal leaves. Independent strips share edge coordinates with the steel trusses.
 const point=(s,t,v)=>{
  const span=52-41*Math.pow(Math.max(0,(v-.7)/.3),1.55)
  return [s*t*span,24.9+4.9*Math.pow(2*v-1,2)-10.5*t+1.92*sin(t*PI),-34+76*v-10*t*t*v]
 }
 function beam(p,q,w,c=metal,detail=false){
  const [dx,dy,dz]=q.map((n,i)=>n-p[i]),u=(p[0]+q[0])/2,v=(p[2]+q[2])/2
  box(X(u,v),(p[1]+q[1])/2,Z(u,v),hypot(dx,dy,dz)+.09,w,w,c,a-atan2(dz,dx),atan2(dy,hypot(dx,dz)),detail)
 }
 B(0,7.6,0,100,15.2,62,0xafa796)
 B(0,12.2,0,97,10.9,60,0x637980)
 B(0,9.3,31,47,12.1,.63,0x394c53)
 for(let i=-11;i<=11;i++)B(i*2,9.3,31.4,.105,12,.13,metal)
 for(let i=0;i<=5;i++)B(0,3.5+i*2.3,31.46,47,.11,.17,metal)
 for(const s of [-1,1]){
  for(let i=0;i<5;i++){
   B(s*35,2.35+i*2.7,31.26,18,1.16,.34,0x45545c)
   B(s*35,3.08+i*2.7,31.49,18.3,.21,.63,pale)
  }
  for(const u of [12.2,23,46.3])B(s*u,8.44,31.81,1.63,16.9,1.85,cream)
  const pos=[]
  for(let i=0;i<20;i++)for(let j=0;j<10;j++){
   const p=point(s,j/10,i/20),q=point(s,(j+1)/10,i/20),r=point(s,j/10,(i+1)/20),t=point(s,(j+1)/10,(i+1)/20)
   const tri=[p,r,q,r,t,q]
   pos.push(...(s>0?tri:tri.reverse()).flat())
   if(j===9||j===0)beam(q,t,.25,pale)
   if(i===19||i===0||i===14)beam(r,t,.42,cream)
   if(i===19){
    const drop=b=>[b[0],b[1]-1.24,b[2]]
    beam(drop(r),drop(t),.21);beam(j%2?drop(r):r,j%2?t:drop(t),.17)
   }
  }
  const foil=new T.BufferGeometry()
  foil.setAttribute('position',new T.Float32BufferAttribute(pos,3));foil.computeVertexNormals()
  add(foil,X(0,0),0,Z(0,0),1,1,1,0xd1d6cf,a)
  const underside=foil.clone(),v=underside.attributes.position
  for(let j=0;j<v.count;j+=3){
   const u=v.getX(j),h=v.getY(j),l=v.getZ(j)
   v.setXYZ(j,v.getX(j+1),v.getY(j+1),v.getZ(j+1));v.setXYZ(j+1,u,h,l)
  }
  underside.computeVertexNormals()
  add(underside,X(0,0),-.18,Z(0,0),1,1,1,0xbeb9a7,a)
  for(let i=0;i<=8;i++){
   const frac=i*.125
   beam(point(s,frac,.7),point(s,frac,1),.24)
   beam([s*1.44,17.2,36.8],point(s,frac,1),.127,metal,true)
  }
  beam([s,2.92,37.3],[s,5,37.3],.28,pale)
  for(let i=0;i<6;i++){
   const p=[s*(1+.5*i),5+2.1*i,37.3],q=[s*(1.5+.5*i),7.1+2.1*i,37.3]
   beam(p,q,.27,pale);beam(p,[-q[0],q[1],q[2]],.109,pale)
  }
  beam([s*4,17.6,37.3],point(s,.76,1),.34,pale)
  beam([s*10,4.6,36],[s*10,1.06,46.6],.15,metal)
 }
 B(0,17.45,37.45,14,.37,.42,pale)
 mark('体 育 馆',X(0,38),18.91,Z(0,38),10,2.53,a,null,'#234258')
}
export function library({B,X,Z,a,mark,y}){
 // White structural grid, raised reading floors and one opaque end bay.
 B(0,2.17,31.4,110,4.32,1.25,0x273e48)
 B(7,12.97,31.9,94,17.66,.7,0x294d65)
 for(let i=0;i<26;i++){
  const u=-39+i*3.65
  for(let j=0;j<5;j++)B(u,5.9+j*3.45,32.31,3.53,3.38,.14,[0x385f79,0x42697d,0x527a8f,0x2f5169][(i*13+3*j)%4])
  B(u-1.82,12.98,32.52,.23,17.68,.52,pale)
  B(u,12.96,32.49,.052,17.56,.16,metal,true)
 }
 for(let j=0;j<=5;j++)B(6.7,4.17+j*3.45,32.6,95.34,.28,.69,pale)
 B(-48.2,13.02,31.68,15.47,18.01,2.16,0xd7c6a7)
 for(let j=0;j<5;j++)B(-48.2,6.36+j*3.27,32.81,15.55,.08,.13,0xad9c83,true)
 B(0,y,31,113.45,.88,4.8,porcelain)
 B(0,4.09,32.7,111,.57,5.3,pale)
 for(let i=-6;i<=6;i++)if(Math.abs(i)>1)B(i*8.46,2.14,32.5,.71,4.16,1.48,porcelain)
 for(const side of [-1,1]){
  const x=side*32
  for(let j=0;j<23;j++){
   const h=4.38-.19*j
   B(x,h/2,33.9+j*.46,10,h,.48,0xdbd8cd)
   for(const k of [-1,1])B(x+4.97*k,(h+.85)/2,33.9+j*.46,.33,h+.85,.48,pale)
  }
 }
 B(0,7.55,32.96,30,4.07,.49,pale)
 mark('华南师范大学图书馆',X(0,33.26),8.12,Z(0,33.26),22,2.21,a)
 mark('SOUTH CHINA NORMAL UNIVERSITY   LIBRARY',X(0,33.27),6.41,Z(0,33.27),21,.77,a)
}
export function stairs(b,B,ground,S){
 const gym=b.style==='gym',music=b.style==='round',lib=b.style==='library'
 if(!(gym||music||lib))return
 const f=b.d/2,C=cos(b.yaw),D=sin(b.yaw)
 const height=gym?3.3:1.3,n=gym?20:10,width=gym?19.6:35
 if(!lib){
  B(0,(height+.1)/2,f+2.42,width,height+.1,5,porcelain)
  for(let j=0;j<n;j++){
   const h=.1+height*(1-j/n)
   B(0,h/2,f+5.23+j*.48,width,h,.5,j%2?0xd9cfc0:0xddd5c7)
   for(const s of [-1,1])B(s*(width*.5-.12),(h+.39)*.5,f+5.23+j*.48,.28,h+.39,.5,pale)
  }
 }
 const radius=Math.ceil(lib?Math.hypot(37,f+13.25):Math.hypot(width/2,f+5+n*.48))
 // Inverse rotation avoids gaps between stair samples along diagonal approaches.
 for(let ix=-radius*4;ix<=radius*4;ix++)for(let iz=-radius*4;iz<=radius*4;iz++){
  const dx=ix/4,dz=iz/4
  const u=Math.abs(dx*C-dz*D),v=dx*D+dz*C-f
  const k=(b.z*4+iz)*S+b.x*4+ix
  if(v<0)continue
  if(lib){
   if(Math.abs(u-32)<=5&&v<13.25)
    ground[k]=Math.abs(u-32)>4.77?255:Math.round((4.38-.19*Math.max(0,Math.floor((v-2.67)/.46)))*50)
   continue
  }
  if(v>5+n*.48||u>width*.5)continue
  const step=Math.max(0,Math.floor((v-5)/.48))
  const column=(gym&&Math.abs(u-1.08)<.28&&Math.abs(v-6.3)<.28)||(Math.abs(u-6.76)<.32&&Math.abs(v-3)<.32)
  ground[k]=column||v<1.54||u>width*.5-.28?255:Math.round(5+height*50*(1-step/n))
 }
}
export function mainGate({X,Z,a,box,mark,add,crown}){
 const B=(u,y,l,w,h,d,c)=>box(X(u,l),y,Z(u,l),w,h,d,c,a)
 B(0,.29,0,27,.42,4.74,0x77796b)
 B(0,1.46,0,24.94,2.32,1.44,0xd2ba90)
 B(0,2.65,0,25.13,.16,1.59,0xe1cda8)
 B(0,.52,0,25.73,.23,1.86,0x9f8a73)
 for(const s of [-1,1]){
  const y=a+(s<0?PI:0),l=s*.76
  mark('华 南 师 范 大 学',X(4*s,l),1.64,Z(4*s,l),14.76,1.91,y,null,'#a52c20',true)
  mark('SOUTH CHINA',X(-7.25*s,l),1.93,Z(-7.25*s,l),7.6,.67,y,null,'#5d4834')
  mark('NORMAL UNIVERSITY',X(-7.25*s,l),1.29,Z(-7.25*s,l),8.64,.64,y,null,'#5d4834')
  for(let i=0;i<19;i++){
   const u=-13.45+i*1.49
   add(crown,X(u,2.23*s),.44,Z(u,2.23*s),1.13,.49,.93,i%3?0x577938:0x799447)
  }
  for(let j=0;j<5;j++){
   const u=s*(20+j*1.33)
   B(u,.95,0,.21,1.91,.27,slate)
  }
 }
}
// Fan-shaped planting along the main axis. One instanced crown for both rows.
export function palms({box,add,tube,crown,obstacle}){
 const xyz=[]
 const blade=(a,b,c)=>xyz.push(...a,...b,...c,...c,...b,...a)
 for(let i=0;i<15;i++){
  const a=i*2.39996,L=2.65+.67*sin(i*24),up=.65+.41*sin(i*2.37)
  const p=(t,v=0)=>{
   const r=L*t+.27*Math.abs(v)
   return [r*cos(a)-v*sin(a),t*3.2*up-3.56*t*t+1.22*sin(t*PI)-.77*Math.abs(v),r*sin(a)+v*cos(a)]
  }
  for(let k=0;k<12;k++){
   const t=k/12,t2=(k+1.02)/12
   for(const s of [-1,1]){
    const v=s*(.064+.438*sin(t*PI)),b=p(t+.041,v),c=p(t2+.021,v*.87)
    blade(p(t),p(t2),b);blade(b,p(t2),c)
   }
  }
 }
 const frond=new T.BufferGeometry()
 frond.setAttribute('position',new T.Float32BufferAttribute(xyz,3));frond.computeVertexNormals()
 for(const s of [-1,1])for(let j=0;j<8;j++){
  const x=375+s*23.5*cos(.79)+(j*10.8-23)*sin(.79),z=159-s*23.5*sin(.79)+(j*10.8-23)*cos(.79)
  const h=6.1+.54*sin(73*j+s)
  add(tube,x,h/2,z,.225,h,.225,0x8e8170)
  add(tube,x,.73,z,.243,1.39,.243,0xede5d1)
  add(tube,x,h-.45,z,.27,1.02,.27,0x7a8b43)
  add(frond,x,h,z,1.31,1.03,1.31,0x4b762c,j)
  add(frond,x,h+.4,z,.83,.97,.83,0x81a23d,j+.73,0,true)
  add(crown,x,.51,z,1.41,.55,1.38,0x547c37)
  obstacle(x,z,.42,.42)
 }
}



