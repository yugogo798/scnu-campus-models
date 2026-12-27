export const W=1344,H=864, S=W*4
export const clamp=(v,lo,hi)=>Math.max(lo,Math.min(hi,v))
export const diff=(a,b)=>Math.atan2(Math.sin(a-b),Math.cos(a-b))
export const dist=(p,q)=>Math.hypot(p.x-q.x,p.z-q.z)
const {cos,sin,PI,hypot,round}=Math
export class Surface{
 constructor(data){
  this.floor=data.subarray(0,W*H*16)
  this.raster=data.subarray(W*H*16)
  // Overlay the new building and the island on both navigation grids.
  const patch=(x,z,y)=>{
   this.floor[Math.round(x*4)+Math.round(z*4)*S]=y
   if(Number.isInteger(x)&&Number.isInteger(z))this.raster[x+z*W]=y===255?5:3
  }
  for(let x=405;x<=488;x+=.25)for(let z=462;z<=510;z+=.25)
   patch(x,z,x>=411&&x<=482&&z>=466&&z<=504?255:14)
  // Model footprints, thresholds and steps share the same placement as campus.js.
  for(let dx=-3.75;dx<=3.75;dx+=.25){
   for(let j=432;j<=437;j+=.25)patch(633+dx,j,j>=435?255:j<433?8:14)
   for(let j=539.75;j<=544.25;j+=.25){
    const dz=j+.078*dx
    if(dz>=540&&dz<544.1)patch(548+dx,j,dz<=541.5?255:dz<543.1?13:7)
   }
  }
  for(const x of [433,436,458,461])for(let i=-1.25;i<=1.25;i+=.25)for(let j=-.75;j<=.75;j+=.25)
   if((i/1.35)**2+(j/.85)**2<=1)patch(x+i,707.5+j,255)
  // Five risers between the lawn and the west end of the existing pier.
  for(let x=618.5;x<=621;x+=.25)for(let z=352;z<=354;z+=.25)
   patch(x,z,[13,20,28,36,43,43][Math.floor((x-618.5)*2)])
  for(let x=649;x<=671;x+=.25)for(let z=337;z<=350;z+=.25)
   if(((x-660)/10.6)**2+((z-343.5)/6.2)**2<1){
    const post=Math.hypot(x-664,z-345)<.7||Math.hypot(x-657,z-347)<.65
    if(x>658||Math.abs(z-340)>1.25||this.at(x,z)<1.5)patch(x,z,post?255:42)
    if(!post&&Number.isInteger(x)&&Number.isInteger(z))this.raster[x+W*z]=7
   }
  if(this.raster.length!==W*H)throw Error('地面数据长度不匹配')
 }
 at(x,z){
  if(x<1.4){
   if(this.town||x< -33||z<320||z>340||(x> -2&&(z<326||z>332)))return 99
   if((Math.abs(x+15)<1.65&&z<325.6)||(Math.abs(x+22)<1.6&&Math.abs(z-336)<1.4))return 99
   return .2
  }
  if(x<=0||x>=W-.5||z<=0||z>=H-.5)return 99
  const v=this.floor[round(x*4)+round(z*4)*S]
  return v===255?99:v*.02
 }

}

