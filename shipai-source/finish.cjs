// Procedural facade atlas. All 64 slots have a 1.5% margin for mip mapping.
const {createCanvas}=require('@napi-rs/canvas'),fs=require('node:fs')
process.chdir(__dirname)
let seed=1933
const rand=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296)
const pick=a=>a[Math.floor(rand()*a.length)]
const mat=createCanvas(4096,4096),alpha=createCanvas(2048,2048)
let ctx=mat.getContext('2d')
function rect(x,y,w,h,c){ctx.fillStyle=c;ctx.fillRect(x,y,w,h)}
function grad(x,y,u,v,stops){
 const g=ctx.createLinearGradient(x,y,u,v);stops.forEach((s,i)=>g.addColorStop(i/(stops.length-1),s));return g
}
function tile(i,fn,s=512){
 ctx.save();ctx.translate(i%8*s,(i>>3)*s);ctx.scale(s/512,s/512)
 ctx.beginPath();ctx.rect(0,0,512,512);ctx.clip();fn();ctx.restore()
}
function noise(str){
 const img=ctx.getImageData(0,0,4096,4096),px=img.data
 for(let i=0;i<px.length;i+=4){
  if(i<4096*512*4&&i/4%4096<512)continue
  let d=(rand()+rand()+rand()-1.5)*str
  for(let k=0;k<3;k++)px[i+k]=Math.min(255,Math.max(0,px[i+k]+d))
 }
 ctx.putImageData(img,0,0)
}
function ellipse(x,y,a,b,t,c){
 ctx.beginPath();ctx.ellipse(x,y,a,b,t,0,Math.PI*2);ctx.fillStyle=c;ctx.fill()
}
function mottled(){
 for(let j=0;j<3000;j++)ellipse(rand()*512,rand()*512,rand()*9,rand()*4,rand()*2,pick(['#362d2312','#53453c0c','#ffffff16']))
}
rect(0,0,4096,4096,'white')
for(let n=1;n<=7;n++)tile(n,()=>{
 const colors=['','#bb684e','#e5d9c7','#e4e4df','#d3c9b5','#bec1bb','#c7663c','#7e8984']
 const nr=[0,32,14,25,8,12,24,8][n],nc=[0,13,8,11,4,10,18,9][n]
 const w=496/nc,h=496/nr
 rect(0,0,512,512,n===1?'#c79173':'#978f85')
 for(let j=-1;j<=nr;j++)for(let k=-1;k<=nc;k++){
  const x=8+k*w+((n===1||n===5)&&j%2?w/2:0),y=8+j*h
  rect(x+.65,y+1,w-1.1,h-1.2,colors[n])
  rect(x+1,y+1,w-1,h-1,'rgba(38,24,10,'+(rand()*(n===1?.18:.073))+')')
  rect(x+1,y+1,w-1,.7,'#ffffff73')
  if(n===6)rect(x,y,5,h,grad(x,y,x+5,y,['#8e3e1f','#d98150']))
 }
 mottled()
})
for(let index=8;index<=47;index++)tile(index,()=>{
 let modern=index>=32, dorm=index>=16&&index<=23, balcony=index>=24&&index<32
 let a=modern?'#274257':pick(['#152932','#283943','#22313c','#36464a'])
 let b=modern?pick(['#9ec7da','#87b1c5','#80acbc','#829fab']):pick(['#3c545e','#547280','#31474a','#4b5551'])
 rect(0,0,512,512,grad(0,0,45,501,[a,b,'#253337']))
 for(let i=0;i<30;i++){
  let x=rand()*512,w=rand()*78
  rect(x,0,w,512,'rgba(205,225,236,'+rand()*.045+')')
 }
 for(let i=0;i<18;i++){
  let x=rand()*520,w=30+rand()*52,y=rand()*130+300
  rect(x,y,w,245,modern?'#182f3b24':'#13242622')
  for(let j=0;j<6;j++)rect(x+3,y+5+j*31,w-6,10,'#14232c23')
 }
 if(!modern){
  for(let i=0;i<210;i++)ellipse(rand()*512,470-rand()*110,rand()*50,rand()*30,0,'#132b2315')
  let n=dorm?3:4
  for(let i=0;i<n;i++){
   let x=i*512/n
   if(rand()<.72){
    let w=(512/n)*(.1+.87*rand())
    rect(x,0,w,512,pick(['#ab907787','#92938983','#b9b4a572','#b9aa8785','#74899391']))
    for(let j=1;j<w;j+=8+rand()*6)rect(x+j,0,rand()*7,512,'#24252225')
   }else rect(x,0,512/n,512,'#0a1a2135')
  }
 }
 const bar=(x,y,w,h)=>{
  rect(x-3,y-2,w+7,h+6,'#091b258a')
  rect(x,y,w,h,modern?'#1b3848':dorm?'#c4c6c2':'#b4baba')
  rect(x,y,w,h>30?2:h*.32,'#faf9e28a')
  rect(x,y,1.4,h,'#ffffff66')
 }
 if(modern){
   rect(0,0,512,512,grad(0,0,45,496,['#a7d3e88a','#83bcd488','#6eacc798']))
  }
 const n=modern?2:dorm?3:4
 for(let j=0;j<=n;j++)bar(j*490/n+9,4,modern?3:6,506)
 for(const y of [7,modern?265:136,496])bar(0,y,512,modern?5:9)
 if(!modern){
  rect(0,0,512,54,grad(0,0,0,54,['#060e13e9','#00000000']))
  rect(0,461,512,44,grad(0,461,0,505,['#030d1000','#1c20266e']))
  rect(0,0,15,512,'#424a4c');rect(496,0,16,512,'#444d50')
  if(dorm||balcony){
   rect(0,370,512,142,'#404f4d7a')
   for(let j=0;j<20;j++)bar(25*j,360,3,150)
   bar(0,354,512,10)
  }
  if(dorm&&index%2===0){
   rect(370,350,136,135,'#b9babc');rect(376,355,121,118,'#e5e3d6')
   ellipse(429,414,44,48,0,'#727b7d')
   for(let k=0;k<21;k++)rect(383,363+k*5,91,1.9,'#c1c4ba')
  }
 }
})
tile(48,()=>{
 rect(0,0,512,512,'#c9c2b5')
 for(let j=0;j<220000;j++){
  const p=rand()*2.5
  rect(rand()*512,rand()*512,p,p,pick(['#78726989','#b6a69188','#f4ede29e','#9e928969','#fff9f455']))
 }
})
tile(49,()=>{
 rect(0,0,512,512,'#5b5a52')
 for(let i=0;i<29;i++)rect(0,18*i,512,8,'#434743')
 for(let i=0;i<8;i++)rect(i*73,0,7,512,'#dbdfdb')
})
tile(50,()=>{
 rect(0,0,512,512,grad(0,0,40,500,['#6bb4be','#286b75','#438b8b']))
 for(let j=0;j<3200;j++)ellipse(rand()*512,rand()*512,rand()*40,rand()*1.9,-.16,pick(['#ffffff25','#243c4228']))
})
tile(51,()=>{
 rect(0,0,512,512,'#dad5c9')
 mottled()
 for(let j=0;j<1750;j++)rect(rand()*512,rand()*512,rand()*1.8,rand()*6,'#5f533b38')
})
tile(52,()=>{
 rect(0,0,512,512,'#cfcdc2')
 for(let j=0;j<1800;j++)rect(rand()*512,rand()*512,rand()*110,rand()*3,'#69553e10')
})
tile(53,()=>{
 rect(0,0,512,512,'#698743')
 for(let j=0;j<35000;j++)ellipse(rand()*512,rand()*512,2,6,rand()*4,pick(['#284e2830','#a7aa5279','#7c893575','#66744085']))
})
tile(54,()=>{
 rect(0,0,512,512,'#635044')
 for(let j=0;j<2000;j++)rect(rand()*512,rand()*512,rand()*9,rand()*290,pick(['#382e2a62','#a493835c','#594d4468']))
})
tile(55,()=>{
 rect(0,0,512,512,'#c1c0b7')
 for(let j=0;j<12;j++)for(let k=0;k<10;k++)rect(8+k*49.6,8+j*41.33,48,40,pick(['#dbd5c9','#d6d4c7','#d9d3c7','#d0d0c5']))
})
noise(9)
async function finish(){
// Optional local emblem. The supplied atlas is complete and needs no regeneration.
const crest=fs.existsSync('scnu-crest.png')?await require('@napi-rs/canvas').loadImage('scnu-crest.png'):null
tile(56,()=>{
 rect(0,0,512,512,'#dfccb1')
 if(crest)ctx.drawImage(crest,7,7,498,498)
})
tile(57,()=>{
 rect(0,0,512,512,'#edece4')
 if(crest)ctx.drawImage(crest,6,6,500,500)
})
fs.writeFileSync('exterior.jpg',mat.toBuffer('image/jpeg',93))
// Interlocking foliage planes use cutouts with individual leaf silhouettes.
ctx=alpha.getContext('2d')
tile(0,()=>rect(0,0,512,512,'white'),256)
for(let t=1;t<=12;t++)tile(t,()=>{
 const palette=t>9?['#34502d','#517039','#769a5c','#b96182','#dc88a7','#da87a4','#ffd0cf']:['#112f20','#204528','#305828','#446d32','#5c843a','#729845','#a2b854']
 const branches=[]
 for(let k=0;k<65;k++){
  let theta=rand()*6.28318,r=Math.sqrt(rand())*185
  let u=256+Math.cos(theta)*r,v=263+.89*Math.sin(theta)*r
  ctx.lineWidth=2+rand()*5;ctx.strokeStyle='#433a29'
  ctx.beginPath();ctx.moveTo(259,394);ctx.quadraticCurveTo(260+rand()*85-43,283,u,v);ctx.stroke()
  branches.push([u,v])
 }
 branches.sort((a,b)=>b[1]-a[1])
 for(let [x,y] of branches){
  let light=rand()*2+(350-y)/106
  for(let j=0;j<207;j++){
   const r=Math.sqrt(rand())*54,z=rand()*6.28
   let a=x+Math.cos(z)*r,b=y+Math.sin(z)*r*.89
   let l=Math.floor(1+light+(y-b)/21+rand()*2-1.4)
   ellipse(a,b,3+rand()*6,2.5+rand()*2.6,rand()*3.14,palette[Math.max(0,Math.min(6,l))])
  }
 }
},256)
fs.writeFileSync('leaf.png',alpha.toBuffer('image/png'))
}
finish().catch(e=>{console.error(e);process.exitCode=1})
