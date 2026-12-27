white='fff7dd'
def stadium(x,y,r,s,name):
 m=Mesh()
 def race(w):
  return LineString([(x,y-s/2),(x,y+s/2)]).buffer(w,quad_segs=21)
 forbidden.append(buf(race(r),2.5))
 m.patch(race(r+2),.27,'e1d8c0')
 m.patch(race(r),.292,'c85f4b')
 m.patch(race(r-10.7),.305,'68a75d')
 for j in range(9):
  a=r-.52-j*1.22
  m.stroke(list(race(a).exterior.coords),.122,.347,'fff1ce')
 for j in range(8):
  m.slab(x+r-5.2,y+s*.43+j*1.05,10,.16,.35,'f6eccc')
 # football
 w=65 if r>=46 else 59;d=104 if r>=46 else 96
 for j in range(12):
  m.slab(x,y+d*((j+.5)/12-.5),w,d/12,.352,['579b63','71b16a'][j%2])
 def paint(q):m.stroke(q,.274,.39,white)
 paint(list(block(x,y,w,d).exterior.coords))
 paint(arc(x,y,8.8));m.shaft(x,y,.35,.39,.42,white)
 paint([(x-w/2,y),(x+w/2,y)])
 for side in [-1,1]:
  z=y+side*d/2
  for width,dep in [(39,16),(18,5.5)]:
   paint([(x-width/2,z),(x-width/2,z-side*dep),(x+width/2,z-side*dep),(x+width/2,z)])
  m.shaft(x,z-side*11,.35,.38,.42,white)
  paint(arc(x,z-side*11,9,-side*.61,-side*(pi-.61),20))
  for u in [-3.7,3.7]:
   m.shaft(x+u,z,.125,.36,2.83,white,6)
   m.shaft(x+u,z+2.1*side,.07,.36,2.35,white,6)
  m.cube(x,z,7.6,.21,2.69,2.89,white)
  m.cube(x,z+2.1*side,7.6,.14,2.21,2.36,white)
 for i in [-1,1]:
  for j in [-1,1]:
   u=x+i*(r-5);v=y+j*s*.81
   m.shaft(u,v,.4,.1,18.1,'94a1a4',8,.2)
   m.cube(u,v,3.9,.34,18,19.7,'4e6571')
   for k in range(-2,3):m.cube(u+k*.73,v,.58,.46,18.28,19.45,'fff3d4')
 if x==668:
  # Arcaded grandstand and a permeable pitch fence along the south gate lane.
  for j in range(12):
   z=705+j*7.11
   q=Mesh()
   q.cube(0,0,.73,4.2,.16,5.41,'e2c8a3')
   q.cube(3.55,0,7.12,4.22,5.12,6.25,'c58168')
   archrim(q,3.55,2.12,2.43,3.16,.36,'eed8b6')
   project(m,q,617,z,pi/2)
  for z in range(703,790,3):m.shaft(622,z,.055,.21,3.1,'485d56')
  for h in [1.97,3.09]:m.cube(622,746,.063,86,h,h+.042,'526d64')
 push(m,name,'07 运动场地')
stadium(282,217,47.8,84,'西区田径场')
stadium(668,747,43.8,74,'南区足球场')
for i,o in obs.items():
 t=o['tag'];kind=t.get('leisure')
 if kind not in ['pitch','swimming_pool','playground'] or i in [166879822,1472219358,161293270]:continue
 p=get(i);forbidden.append(p);m=Mesh()
 x,y=p.centroid.coords[0];l,b,r,e=p.bounds;u=r-l;v=e-b
 if kind=='swimming_pool':
  m.prism(buf(p,2.8),.08,.42,'e7e3cb','eae2d3')
  m.patch(p,.46,'179fcb')
  for a in range(1,8):
   q=l+a*u/8;m.slab(q,y,.21,v,.484,'fff0b0')
   for z in [b+2,e-2]:m.slab(q,z,.29,3.9,.49,'ef8056')
  for a in range(8):
   q=l+(a+.5)*u/8;m.slab(q,y,.15,v-5,.51,'126395')
   m.cube(q,b-.85,.8,1,.43,1.09,'eeece0','277ba2')
  push(m,'游泳池','07 运动场地')
  continue
 if kind=='playground':
  m.patch(p,.28,'cf8461')
  m.patch(buf(p,-5),.3,'80b66f')
  push(m,'活动场地','07 运动场地');continue
 if i in [1472219295,1472219296]:
  t={**t,'sport':'tennis'}
  l,b,r,e=(750 if i==1472219295 else 731),636,(769 if i==1472219295 else 750),668
  u=r-l;v=e-b;p=block((l+r)/2,(b+e)/2,u,v)
  for j in range(9):
   m.shaft(l,b+j*4,.061,.26,3.67,'233737',6)
   if i==1472219295:m.shaft(r,b+j*4,.061,.26,3.67,'233737',6)
  for zz in [b,e]:
   for j in range(6):
    xx=l+j*u/5
    m.shaft(xx,zz,.065,.26,3.67,'263c39',6)
    if j%5==0:
     m.shaft(xx,zz,.083,3.6,6.58,'303e3e')
     m.cube(xx,zz,.92,.49,6.47,6.8,'e7e8db')
   for j in range(14):m.cube((l+r)/2,zz,u,.023,.32+j*.25,.34+j*.25,'253936')
  for xx in [l,r]:
   for j in range(10):m.cube(xx,(b+e)/2,.03,v,.35+j*.36,.38+j*.36,'314c47')
 color='308f83' if t.get('sport')!='tennis' else '3881a9'
 m.patch(p,.245,'b46b51' if color=='308f83' else '649fca')
 nx=max(1,round(u/19));ny=max(1,round(v/33))
 for a in range(nx):
  for j in range(ny):
   x=l+(a+.5)*u/nx;y=b+(j+.5)*v/ny
   w=min(15,u/nx-2.7);d=min(28,v/ny-3.5)
   g=block(x,y,w,d)
   m.patch(g,.266,color)
   m.stroke(list(g.exterior.coords),.155,.29,white)
   m.slab(x,y,w,.16,.29,white)
   if t.get('sport')=='basketball':
    m.stroke(arc(x,y,1.7,n=16),.14,.29,white)
    for s in [-1,1]:
     z=y+s*d/2
     m.slab(x,z-2.56*s,4.7,5,.275,'d7855a')
     m.stroke(arc(x,z-5*s,2,n=16),.127,.29,white)
     m.stroke(arc(x,z,6.1,0,-s*pi,18),.14,.29,white)
     m.shaft(x,z+.48*s,.1,.22,3.7,'344e5c',6)
     m.cube(x,z,1.75,.15,2.77,3.9,'f6f5e4')
   else:
    for s in [-1,1]:
     m.slab(x+s*.38*w,y,.12,d,.291,white)
     m.slab(x,y+s*.21*d,w*.75,.12,.291,white)
    m.cube(x,y,w,.084,.96,1.16,white)
 push(m,'室外球场','07 运动场地')
m=Mesh()
for x,y,w,h in [(362,205,6,57),(401,202,6,45),(417,254,48,3)]:
 for j in range(3):m.cube(x+(j-1)*(w/3),y,w/3,h,.18,.58+j*.31,'b5c3be','e3dccc')
for xx in [349.2,371]:
 ww=5.9 if xx<360 else 12.32
 m.cube(xx,276,ww,11,.25,4.27,'d5755f')
 m.cube(xx,281.52,ww-.78,.19,.32,3.42,'48535a')
 for j in range(14):m.cube(xx+(j-6.5)*(ww-1)/14,281.56,.051,.085,.31,3.51,'aab5b4')
for xx in [352.72,364.27]:
 for yy in [268,280]:m.shaft(xx,yy,.24,.1,8.2,'a9b1b3')
for i in range(4):
 a=343+7.8*i;b=a+7.8;u=7.6+1.62*(i%2);v=16.82-u
 m.face([(a,u,265),(a,u,283),(b,v,283),(b,v,265)],'fbf9ee')
 m.face([(a,u,283),(b,v,283),(b,v-.32,283),(a,u-.32,283)],silver)
m.cube(358.54,280.5,12.19,1.04,4.92,6.41,ice,bottom=True)
letters(m,'游泳中心',358.54,281.05,5.66,.93,ink,spacing=1.44)
forbidden.append(block(358.5,275,38,33))
forbidden.append(get(161293271))
push(m,'游泳中心池畔','07 运动场地')
streetmesh()
print('landscape',W.faces,flush=True)
# groves and tree-lined streets, using actual geometry to reserve clearances
ok=site.buffer(-3)-union([buf(p,2.25) for p in builds])-union(forbidden)
sh.prepare(ok)
sights=union(clearances).buffer(3.85);sh.prepare(sights)
coords={};trees=[]
def seed(x,y,r,flower=False,fixed=False):
 if sh.contains_xy(sights,x,y):return
 # Leave both gate-to-sign sightlines open while retaining the tree canopy north of the crossing.
 if 144<x<232 and 658<y<710:
  f=(x-187.7)/((144.05 if x<187.7 else 230.95)-187.7)
  if abs(y-(717+(life_crossing-717)*f))<10:return
 if not fixed and not sh.contains_xy(ok,x,y):return
 if (174<x<202 and y>602) or (167<x<208 and 426<y<470) or (303<x<363 and 370<y<412):return
 if not site.contains(Point(x,y)):return
 a=int(x/9);b=int(y/9)
 for u in range(a-1,a+2):
  for v in range(b-1,b+2):
   for s,t,j in coords.get((u,v),[]):
    if (x-s)**2+(y-t)**2<(.86*(r+j))**2:return
 coords.setdefault((a,b),[]).append((x,y,r))
 trees.append((x,y,r,flower))
for x,y in rows:seed(x,y,3.5,False,True)
for y in [619,628,637,644,662,672]:
 for side in [-1,1]:seed(186+side*16,y,3.69,False,True)
for l,w in sorted(roadlines,key=lambda a:-a[1]):
 for k in np.arange(1,l.length,9.3):
  q=l.interpolate(k);s=l.interpolate(k+1)
  a=atan2(s.y-q.y,s.x-q.x)
  for sign in [-1,1]:
   d=(w/2+4.2)*sign
   seed(q.x+sin(a)*d,q.y-cos(a)*d,R.uniform(3.25,4.75),w==10 and int(k/40)%4==0)
for j in range(10500):
 x=R.uniform(6,1317);y=R.uniform(5,843)
 lush=(310<y<424 and x>384) or (872<x<983 and 447<y<710) or (x>1140 and y>359)
 if not lush and j>5400:continue
 seed(x,y,R.uniform(2.7,5.9) if lush else R.uniform(2.25,4.9),R.random()<(.1 if lush else .03))
# Multiple intersecting alpha-cut branches plus a tapered trunk give a full crown from all directions.
# Beyond the playable edge, a distant tree line continues the two gate views.
for j in range(21):
 for x,y0 in [(-17-j%3*6,236+j*9.2),(94+j*9.6,803+j%3*6)]:
  if not site.contains(Point(x,y0)) and roads.distance(Point(x,y0))>3:trees.append((x,y0,6.2+j%4,False))
# Limited planting along the outer edges of the West 5 and parcel-service paths.
for x,z,r in [(85.5,123,3.35),(85.5,137,3.5),(88,156,3.1),(90,169,3.2),(148,135,3.82),(146,157,3.2),(150,171,3.54),(74,65,4.7),(85,67,4.1)]:
 if sh.contains_xy(ok,x,z) and all(hypot(x-u,z-v)>.86*(r+rr) for u,v,rr,_ in trees):trees.append((x,z,r,False))
for j in range(0,len(trees),125):
 m=Mesh();m.leaf=True
 for x,y,r,fl in trees[j:j+125]:
  a=F.random()*2*pi;h=r*F.uniform(1.37,1.72)
  if 143<x<232 and 610<y<730:r*=1.30;h*=1.18
  m.shaft(x,y,r*.079,.02,h-.15,'725e48',5,r*.041)
  m.shaft(x,y,r*.083,.01,min(h/3,1.1),'e6e0d2',5,r*.079)
  near=(y>575 and 96<x<282) or (326<y<440 and x<820) or (150<x<220 and 420<y<530)
  t=F.choice(['d9e5ae','ffffeb','d2deb6','ccd7ba','f7ffe6','d2e6ba','d9dba3'])
  for k in range(5 if near else 3):
   q=a+k*pi/(5 if near else 3)
   tx=tex(F.randint(10,12) if fl else F.randint(1,9),t)
   u=r*cos(q)*1.28;v=r*sin(q)*1.28
   leanX=v*(.31 if k%2 else -.28);leanY=-u*(.31 if k%2 else -.28)
   H=h+F.uniform(.88,1.37)*r;lo=h-.87*r
   m.face([(x-u-leanX,lo,y-v-leanY),(x-u+leanX,H,y-v+leanY),(x+u+leanX,H,y+v+leanY),(x+u-leanX,lo,y+v-leanY)],tx)
  for n in range(2 if near else 1):
   u=1.033*r*cos(a+n);v=1.033*r*sin(a+n)
   q=r*.433*(-1 if n else 1)
   m.face([(x-u+v,h-q,y-v-u),(x-u-v,h+q,y-v+u),(x+u-v,h+q,y+v+u),(x+u+v,h-q,y+v-u)],tex(F.randint(10,12) if fl else F.randint(1,9),t))
  if near:
   for k in range(3):
    u=r*.67*cos(k*2.095+a);v=r*.67*sin(k*2.095+a)
    m.face([(x-r*.05,h*.31,y),(x+r*.05,h*.31,y),(x+u+r*.091,h,y+v),(x+u-r*.085,h,y+v)],'64523c')
    m.face([(x,h*.31,y-r*.05),(x,h*.31,y+r*.05),(x+u,h,y+v+r*.081),(x+u,h,y+v-r*.085)],'6e6251')
 push(m,'林冠组团 %02d'%(1+j//125),'08 校园植被',kind='trees')
print('trees',len(trees),flush=True)
buildings=[o['extras'] for o in W.js['nodes'] if o.get('extras',{}).get('kind')=='building']
report=dict(buildings=len(buildings),osm=sum(1 for o in buildings if o['source']=='osm'),levels=sum(1 for o in buildings if o.get('known')),trees=len(trees),faces=W.faces,site_m2=round(site.area))
report['signs']=sum('sign' in b for b in buildings)
assert report['signs']==len(signs),[s['title'] for s in signs.values() if s['title'] not in [b.get('sign',{}).get('title') for b in buildings]]
print(report)
json.dump(report,open('report.json','w'),indent=2)
W.write(out/'shipai.glb')
