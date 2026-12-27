"""GLB exporter. Plan coordinates (east,south) plus elevation, metres."""
import math, struct, json, numpy as np, os
from math import sin,cos,pi,hypot,sqrt,atan2
from functools import lru_cache
import shapely as sh
from shapely import Point,LineString,Polygon,box
from shapely.geometry.polygon import orient
from shapely.affinity import rotate,translate,scale
from collections import defaultdict
from pathlib import Path
@lru_cache(None)
def rgb(s):
 if not isinstance(s,str):return s
 return tuple(int(s[k:k+2],16) for k in [0,2,4])
def tone(s,f):
 return tuple(max(0,min(255,round(x*f))) for x in rgb(s))
def polylist(g):
 if g.is_empty:return
 if g.geom_type=='Polygon':yield g
 if hasattr(g,'geoms'):
  for p in g.geoms:yield from polylist(p)
def block(x,y,w,d,a=0):
 u=box(x-w/2,y-d/2,x+w/2,y+d/2)
 return rotate(u,a,origin=(x,y),use_radians=True) if a else u
def oval(x,y,w,d,n=32):
 return Polygon([(x+w*cos(i*2*pi/n),y+d*sin(i*2*pi/n)) for i in range(n)])
def pathline(ps,w):
 return LineString(ps).buffer(w/2,quad_segs=3,join_style=1)
def arc(x,y,r,a=0,b=2*pi,n=40):
 return [(x+r*cos(a+(b-a)*i/n),y+r*sin(a+(b-a)*i/n)) for i in range(n+1)]
def flat(a,z):return (a[0],z,a[1])
class Mesh:
 def __init__(self): self.p=[];self.c=[];self.i=[];self.uv=[];self.leaf=False
 def face(self,ps,c):
  tex=c[0] if isinstance(c,tuple) and len(c)==2 else 0
  if tex:
   c=c[1]
   if len(ps)!=4:raise ValueError("Atlas surfaces require four corners")
   u=tex%8;v=tex//8
   self.uv.extend([((u+i)/8,(v+j)/8) for i,j in ((.015,.985),(.015,.015),(.985,.015),(.985,.985))])
  else:self.uv.extend([(.06,.06)]*len(ps))
  n=len(self.p)
  self.p.extend(ps)
  self.c.extend([rgb(c)]*len(ps))
  for i in range(1,len(ps)-1):self.i.extend([n,n+i,n+i+1])
 def patch(self,poly,z,c,up=True):
  for v in polylist(poly):
   if v.area<1e-6:continue
   for tri in sh.constrained_delaunay_triangles(v).geoms:
    a,b,d=list(tri.exterior.coords)[:3]
    if (((b[0]-a[0])*(d[1]-a[1])-(d[0]-a[0])*(b[1]-a[1]))>0)==up:b,d=d,b
    self.face([flat(a,z),flat(b,z),flat(d,z)],c)
 def wall(self,a,b,h,k,c):self.face([flat(a,h),flat(a,k),flat(b,k),flat(b,h)],c)
 def prism(self,g,h,k,c,top=None,cap=False):
  if k<=h:return
  for v in polylist(g):
   if v.area<.00001:continue
   v=orient(v)
   for ring in [v.exterior,*v.interiors]:
    pts=list(ring.coords)
    for a,b in zip(pts,pts[1:]):self.wall(a,b,h,k,c)
   if top is not False:self.patch(v,k,top or c)
   if cap:self.patch(v,h,c,False)
 def cube(self,x,y,w,d,h,k,c,top=None,a=0,bottom=False):
  u,v=cos(a)*w*.5,sin(a)*w*.5
  r,s=-sin(a)*d*.5,cos(a)*d*.5
  p=[(x-u-r,y-v-s),(x+u-r,y+v-s),(x+u+r,y+v+s),(x-u+r,y-v+s)]
  for j in range(4):self.wall(p[j-1],p[j],h,k,c)
  self.face([flat(q,k) for q in p[::-1]],top or c)
  if bottom:self.face([flat(q,h) for q in p],c)
 def slab(self,x,y,w,d,z,c,a=0):
  u,v=cos(a)*w*.5,sin(a)*w*.5
  r,s=-sin(a)*d*.5,cos(a)*d*.5
  self.face([(x-u-r,z,y-v-s),(x-u+r,z,y-v+s),(x+u+r,z,y+v+s),(x+u-r,z,y+v-s)],c)
 def stroke(self,ps,w,z,c):
  for a,b in zip(ps,ps[1:]):
   dx=b[0]-a[0];dy=b[1]-a[1]
   self.slab((a[0]+b[0])/2,(a[1]+b[1])/2,hypot(dx,dy)+.02,w,z,c,atan2(dy,dx))
 def shaft(self,x,y,r,h,k,c,n=8,r2=None):
  s=r if r2==None else r2
  P=[(x+r*cos(i*2*pi/n),h,y+r*sin(i*2*pi/n)) for i in range(n)]
  Q=[(x+s*cos(i*2*pi/n),k,y+s*sin(i*2*pi/n)) for i in range(n)]
  for j in range(n):self.face([P[j-1],Q[j-1],Q[j],P[j]],c)
  if s>0:self.face(Q[::-1],c)
 def hip(self,x,y,w,d,h,k,c,over=.1,a=0):
  def quad(w,d,H):
   return [(x+u*cos(a)-v*sin(a),H,y+u*sin(a)+v*cos(a)) for u,v in [(-w,-d),(w,-d),(w,d),(-w,d)]]
  A=quad(w/2+over,d/2+over,h);B=quad(max(.3,(w-d)/2),max(.3,(d-w)/2),k)
  for j in range(4): self.face([A[j-1],B[j-1],B[j],A[j]],c)
  self.face(B[::-1],c)
class World:
 def __init__(self):
  self.js={'asset':{'generator':'Shipai Studio / metre-scale architectural study','version':'2.0','copyright':'Map data © OpenStreetMap contributors (ODbL 1.0)'},'scene':0,'scenes':[{'nodes':[],'name':'华南师范大学 · 石牌校园'}],'nodes':[],'bufferViews':[],'accessors':[],'meshes':[],'materials':[{'name':'建筑沙盘 · 哑光','pbrMetallicRoughness':{'metallicFactor':0,'roughnessFactor':.88},'doubleSided':True}]}
  self.bin=bytearray();self.groups={};self.faces=0
  self.js.update(materials=[],images=[],textures=[],samplers=[dict(magFilter=9729,minFilter=9987,wrapS=33071,wrapT=33071)])
  for i,(fn,kind,title) in enumerate([('exterior.jpg','jpeg','立面 · 石材 · 玻璃 · 地坪'),('leaf.png','png','榕树 · 花木枝叶')]):
   b=Path(fn).read_bytes()
   self.js['bufferViews'].append(dict(buffer=0,byteOffset=len(self.bin),byteLength=len(b)))
   self.bin+=b;self.bin+=b'\0'*(-len(b)%4)
   self.js['images'].append(dict(bufferView=i,mimeType='image/'+kind))
   self.js['textures'].append(dict(source=i,sampler=0))
   mat=dict(name=title,doubleSided=True,pbrMetallicRoughness=dict(metallicFactor=0,roughnessFactor=.82,baseColorTexture=dict(index=i)))
   if i:mat.update(alphaMode='MASK',alphaCutoff=.43)
   self.js['materials'].append(mat)
 def store(self,a,t,gl,idx=False,color=False):
  ar=np.ascontiguousarray(a)
  data=ar.tobytes()
  view=len(self.js['bufferViews']);self.js['bufferViews'].append(dict(buffer=0,byteOffset=len(self.bin),byteLength=len(data),target=34963 if idx else 34962))
  self.bin+=data;self.bin+=b'\0'*(-len(data)%4)
  ac=dict(bufferView=view,componentType=gl,count=len(a),type=t)
  if color:ac['normalized']=True
  if t=='VEC3' and not color:ac.update(min=ar.min(axis=0).tolist(),max=ar.max(axis=0).tolist())
  self.js['accessors'].append(ac)
  return len(self.js['accessors'])-1
 def put(self,m,name,group,meta=None):
  if not m.p:return
  # Local pivots for editing individual buildings. glTF Y up, north along -Z.
  pos=np.array(m.p,np.float32);origin=(pos.max(axis=0)+pos.min(axis=0))*.5;origin[1]=0
  pos-=origin
  col=np.array(m.c,dtype=np.float32)/255
  col=np.where(col<.04045,col/12.92,((col+.055)/1.055)**2.4)
  col=np.clip(np.rint(col*255),0,255).astype(np.uint8)
  col=np.column_stack([col,np.full(len(col),255,dtype=np.uint8)])
  small=len(pos)<65535
  idx=np.array(m.i,dtype=np.uint16 if small else np.uint32).reshape(-1,3)
  diff=pos[idx[:,1:]]-pos[idx[:,:1]]
  cross=np.cross(diff[:,0],diff[:,1]);valid=(cross**2).sum(axis=1)>1e-12
  ns=np.zeros_like(pos)
  ns[:]=[0,1,0]
  faceN=cross[valid]/np.linalg.norm(cross[valid],axis=1,keepdims=True)
  for j in range(3):ns[idx[valid,j]]=faceN
  if (meta or {}).get('kind')=='heritage':
   # Area-local blending on the sculpted parts, keep the plinth edges sharp.
   mask=pos[:,1]>1.06
   keys=(pos[mask]*6000).round().astype(np.int64)
   _,rev=np.unique(keys,axis=0,return_inverse=True)
   rev=rev.reshape(-1)
   summed=np.zeros((int(rev.max())+1,3))
   np.add.at(summed,rev,ns[mask])
   local=summed[rev]
   local/=np.maximum(1e-6,np.linalg.norm(local,axis=1,keepdims=True))
   ns[mask]=np.where((local*ns[mask]).sum(axis=1,keepdims=True)>.64,local,ns[mask])
  idx=idx[valid].reshape(-1)
  self.faces+=len(idx)//3
  att={'POSITION':self.store(pos,'VEC3',5126),'COLOR_0':self.store(col,'VEC4',5121,color=True)}
  att['NORMAL']=self.store(ns,'VEC3',5126)
  att['TEXCOORD_0']=self.store(np.array(m.uv,dtype=np.float32),'VEC2',5126)
  ac=self.store(idx,'SCALAR',5123 if small else 5125,True)
  if group not in self.groups:
   self.groups[group]=len(self.js['nodes']);self.js['scenes'][0]['nodes'].append(self.groups[group]);self.js['nodes'].append(dict(name=group,children=[]))
  self.js['nodes'][self.groups[group]]['children'].append(len(self.js['nodes']))
  self.js['nodes'].append(dict(name=name,mesh=len(self.js['meshes']),translation=[float(origin[0])-662,0,float(origin[2])-424],extras=meta or {}))
  self.js['meshes'].append(dict(name=name,primitives=[dict(indices=ac,attributes=att,material=int(m.leaf))]))
 def write(self,file):
  self.js['buffers']=[{'byteLength':len(self.bin)}]
  data=json.dumps(self.js,ensure_ascii=False,separators=(',',':')).encode()
  data+=b' '*(-len(data)%4)
  with open(file,'wb') as f:
   f.write(struct.pack('<4s4I4s',b'glTF',2,28+len(data)+len(self.bin),len(data),0x4e4f534a,data[:4]))
   f.write(data[4:]);f.write(struct.pack('<II',len(self.bin),0x004E4942));f.write(self.bin)
  print(file,self.faces,'triangles',len(self.js['meshes']),'meshes',os.stat(file).st_size,'bytes')
