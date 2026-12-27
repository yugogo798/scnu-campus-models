import * as T from 'three'
import {OrbitControls} from 'three/addons/controls/OrbitControls.js'
import {model} from './scene.js'
import {glb} from './export.js'

const shots=[
 [
  ['图书馆',[189,3,465],[187,9.2,444],49],
  ['思想者',[191.8,3.64,497.5],[185.42,4.67,484],54],
  ['正门中轴',[188,12,765],[188,6,685],57],
  ['陶园片区',[487,93,584],[486,3,471],50],
  ['湖心岛',[686,12,372],[660,3,343],52],
  ['全景',[636,1030,1150],[636,0,425],53]
 ],[
  ['砚湖',[603,3.9,590],[538,6.3,588],47],
  ['图书馆',[685,5.3,483],[685,10.7,541],55],
  ['音乐厅',[441,3.3,253],[465,10,230],51],
  ['体育馆',[454,4.6,178],[475,14,135],56],
  ['文科楼',[511,2,583],[517,6,568],55],
  ['理科楼',[379,2.6,281],[388,7.7,262],56],
  ['全景',[672,1000,1160],[672,0,432],54]
 ]]
const state=document.querySelector('#state'),bar=document.querySelector('nav')
const [shipai,town,download]=document.querySelectorAll('button')
const scene=new T.Scene(),camera=new T.PerspectiveCamera(52,1,.15,4000)
const canvas=document.createElement('canvas')
document.body.prepend(canvas)
const renderer=new T.WebGLRenderer({canvas,antialias:true,alpha:false})
renderer.setPixelRatio(Math.min(devicePixelRatio,1.7))
const controls=new OrbitControls(camera,canvas)
controls.minDistance=1;controls.maxDistance=2100;controls.maxPolarAngle=Math.PI*.496
const sun=new T.DirectionalLight(0xfff3dc,2.05)
sun.position.set(-69,105,63)
scene.add(new T.HemisphereLight(0xfffeef,0xbac7db,1.95),sun)
scene.background=new T.Color(0xa5d6fa)
scene.fog=new T.FogExp2(0xd3e7ed,.0016)
let city=-1,active=0,root,cache=[]
function draw(){renderer.render(scene,camera)}
function resize(){
 renderer.setSize(innerWidth,innerHeight)
 camera.aspect=innerWidth/innerHeight
 camera.updateProjectionMatrix()
 draw()
}
window.addEventListener('resize',resize);resize()
controls.addEventListener('change',()=>{
 scene.fog.density=Math.min(.00165,.23/controls.getDistance())
 draw()
})
function focus(i){
 const [,eye,at,fov]=shots[city][i]
 active=i
 camera.position.fromArray(eye);camera.fov=fov;camera.updateProjectionMatrix()
 controls.target.fromArray(at);controls.update()
 ;[...bar.children].forEach((b,j)=>b.classList.toggle('active',i===j))
 draw()
}
canvas.addEventListener('dblclick',()=>focus(active))
function busy(message){
 state.textContent=message;state.hidden=!message
 for(const b of document.querySelectorAll('button'))b.disabled=!!message
}
async function show(n){
 busy('正在打开'+(n?'大学城':'石牌')+'校区…')
 try{
  cache[n]??=await model(n)
  if(root)scene.remove(root)
  root=cache[n];scene.add(root);city=n
  shipai.classList.toggle('active',!n);town.classList.toggle('active',!!n)
  bar.replaceChildren()
  shots[n].forEach(([title],i)=>{
   const b=document.createElement('button');b.textContent=title;b.onclick=()=>focus(i);bar.appendChild(b)
  })
  bar.scrollLeft=0;focus(0);busy('')
  document.body.dataset.site=String(n)
 }catch(e){console.error(e);busy('加载失败。请在解压后的目录启动本地 HTTP 服务，并使用新版浏览器。')}
}
shipai.onclick=()=>show(0);town.onclick=()=>show(1)
download.onclick=async()=>{
 busy('正在打包几何与贴图…')
 try{
  await new Promise(resolve=>setTimeout(resolve,70))
  const buffer=await glb(root)
  const url=URL.createObjectURL(new Blob([buffer],{type:'model/gltf-binary'}))
  const a=document.createElement('a')
  a.download=city?'scnu-university-town.glb':'scnu-shipai.glb';a.href=url;a.click()
  setTimeout(()=>URL.revokeObjectURL(url),60000)
  busy('')
 }catch(e){busy('');console.error(e);alert('导出失败，请关闭其他大型页面后重试。')}
}
show(0)

