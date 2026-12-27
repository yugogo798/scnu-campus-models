import * as T from 'three'
import {Reflector} from 'three/addons/objects/Reflector.js'
import {lake} from './townPlan.js'

// Only the neighbouring blocks, planting and sky participate in the small reflection pass.
// Keep the same ripples on entry-level GPUs without a second scene render.
export function yanLake(root,reflect){
 const outline=new T.Shape(lake.map(([x,z])=>new T.Vector2(x,-z)))
 const geo=new T.ShapeGeometry(outline)
 const shader={
  name:'YanLake',
  uniforms:{...Reflector.ReflectorShader.uniforms,clock:{value:0},tint:{value:1}},
  vertexShader:`
   varying vec2 bank;
   varying vec4 sampleAt;
   varying vec3 eye;
   uniform mat4 textureMatrix;
   void main(){
    vec4 p=vec4(position,1.);
    bank=position.xy;
    sampleAt=textureMatrix*p;
    eye=cameraPosition-(modelMatrix*p).xyz;
    gl_Position=projectionMatrix*modelViewMatrix*p;
   }`,
  fragmentShader:`
   varying vec2 bank;
   varying vec4 sampleAt;
   varying vec3 eye;
   uniform sampler2D tDiffuse;
   uniform float clock;
   uniform float tint;
   void main(){
    vec2 p=bank;
    float wind=sin(p.x*3.1+p.y*.61+clock*.82+sin(p.y*1.33))*.49+sin(p.x*6.6-p.y*1.64-clock*1.23)*.28+sin(p.x*11.6+p.y*2.8+clock*1.67)*.23;
    float horizon=pow(1.-abs(normalize(eye).y),2.5);
    vec3 base=mix(vec3(.022,.131,.135),vec3(.18,.42,.44),horizon)*tint;
    ${reflect?`
    vec2 coord=sampleAt.xy/sampleAt.w+vec2(.0028,.008)*wind;
    vec3 reflected=texture2D(tDiffuse,clamp(coord,.002,.998)).rgb;
    base=mix(base,reflected*vec3(.76,.88,.85),.27+.49*horizon);`:''}
    base+=tint*(wind*.013+smoothstep(.82,.98,wind)*.084);
    gl_FragColor=vec4(base,1.);
    #include <colorspace_fragment>
   }`
 }
 const pond=reflect?new Reflector(geo,{shader,textureWidth:640,textureHeight:360,multisample:0,clipBias:.002}):
  new T.Mesh(geo,new T.ShaderMaterial({...shader,uniforms:{clock:{value:0},tint:{value:1}}}))
 pond.rotation.x=-Math.PI/2;pond.position.y=.133;pond.name='砚湖 · 水面'
 root.add(pond)
 if(reflect){
  pond.camera.layers.set(2)
  const mirror=pond.onBeforeRender,old=new T.Matrix4(),proj=new T.Matrix4()
  let prev=-1
  pond.onBeforeRender=function(renderer,scene,camera,...args){
   const state=pond.material.uniforms.tint.value
   if(prev===state&&old.equals(camera.matrixWorld)&&proj.equals(camera.projectionMatrix))return
   mirror.call(this,renderer,scene,camera,...args)
   old.copy(camera.matrixWorld);proj.copy(camera.projectionMatrix);prev=state
  }
 }
 return (p,t,night)=>{
  pond.visible=p.x>356&&p.x<755&&p.z>408&&p.z<855
  pond.material.uniforms.clock.value=t
  pond.material.uniforms.tint.value=night?.25:1
 }
}
