"""West residential precinct. Local front is +Z. Distances in metres.
Photos of the dining hall, West 2 and West 4: https://www.sohu.com/a/820753871_120744300
Station siting: https://www.sohu.com/a/335445259_671218
Door offsets, courtyard sizes and the parcel shop are approximations.
"""
YONG=1221344175
WEST2=167195000
WEST4='西区第四学生宿舍'
WEST4N='西四宿舍北翼'
WEST5='西区第五学生宿舍'
PARCEL='西区菜鸟驿站'
west_sites={YONG,WEST2,WEST4,WEST4N,WEST5,PARCEL}
signs[YONG].update(target=(118,98),note='西五以北的学二饭堂。南入口朝宿舍区，西侧外梯为外观示意，上二楼请走厅内楼梯。')
signs[YONG]['aliases']+=['学二饭堂','学二食堂','学生第二饭堂','西区食堂']
signs[WEST5].update(target=(118,116),note='北面为雍园，南面是西区菜鸟驿站。')
signs[WEST2].update(target=(94,188.5),note='西区菜鸟驿站以南，南侧为西区篮球场。')
signs[WEST4].update(target=(92.5,291.5),note='在西二以南，隔篮球场相望。')
signs[PARCEL]=spec(PARCEL,(121.2,159.5),'生活','菜鸟驿站 西区驿站 西区快递站 取快递 快递点 收发 寄件',note='西五与西二之间的单层蓝色铁皮棚，西端为顺丰快递。门向、尺寸和货架为示意。',style='blue',dist=15)
# Paved passages connect to the north-south lane leading in from the west gate.
walks.extend([box(83,160,153,170.15),box(84,144,152,148),box(84,114,91,208),
              box(84,268,91,315),box(85,53,89,102),box(91,102.5,146,104.7)])
clearances.extend([box(84,70,151,117),box(86,143,152,171),box(84,115,92,206),box(84,267,92,316)])
def west_faces(p):
 for ring in [orient(p).exterior,*orient(p).interiors]:
  for a,b in zip(ring.coords,list(ring.coords)[1:]):
   x,z=(a[0]+b[0])/2,(a[1]+b[1])/2
   yield x,z,atan2(a[1]-b[1],a[0]-b[0]),hypot(a[0]-b[0],a[1]-b[1])
def west_cond(q,x,z,h):
 q.cube(x,z,1.07,.47,h,h+.72,'d7d5cc','f3f1e8',bottom=True)
 disc(q,x-.114,z+.244,h+.358,.293,'565e5d')
 disc(q,x-.114,z+.25,h+.358,.095,'889697')
 for j in range(-2,3):q.cube(x-.114,z+.262+j*.001,.58,.026,h+.35+j*.1,h+.37+j*.1,'b7bdb5')
 q.cube(x+.36,z+.245,.17,.033,h+.43,h+.53,'397888')
def west_flight(q,x1,x2,z,h1,h2,w,steps):
 # Folded exposed stair runs and cream tubular handrails, in a side elevation.
 for j in range(steps):
  x=x1+(x2-x1)*(j+.5)/steps
  h=h1+(h2-h1)*(j+1)/steps
  q.cube(x,z,abs(x2-x1)/steps+.006,w,h-.37,h,'eae3d9','c6bdb1',bottom=True)
  if j%3==0:
   for k in [-1,1]:q.shaft(x,z+k*w*.477,.034,h,h+1.01,'f0e5cf')
 for side in (-1,1):
  for y in [.46,.7,.98]:
   r=z+side*w*.477
   q.face([(x1,h1+y,r),(x1,h1+y+.06,r),(x2,h2+y+.06,r),(x2,h2+y,r)],'ffefda')
def west_guard(q,x1,x2,z,h):
 for j in range(8):q.shaft(x1+(x2-x1)*j/7,z,.039,h,h+1.01,'eae3d6')
 for y in [.44,.7,.98]:q.cube((x1+x2)/2,z,x2-x1,.068,h+y,h+y+.059,'fff3dd')
def west_yong(m,p):
 stone='ac6752';wall='ad7857';edge='f8f5ec'
 m.prism(p,0,9.68,wall,False)
 m.prism(p.buffer(.065,join_style=2),.01,.76,'9d9c91','c6c3b8')
 m.prism(p.buffer(.73,join_style=2),9.68,10.22,edge,'bbb8af',cap=True)
 m.prism(p.buffer(.49,join_style=2)-p.buffer(.26,join_style=2),10.21,10.63,'ebe4d9',edge)
 for x,z,a,w in west_faces(p):
  q=Mesh()
  if x<91 and w>16:
   # Deep west loggia. Half landing between the upper and lower doors.
   q.cube(0,2.14,w+1,4.68,9.63,10.47,edge,'c2bcb0',bottom=True)
   q.cube(-3.88,1.93,10.56,3.93,4.64,4.98,'c38b69','dedad3',bottom=True)
   for u in [-9.55,-.68,9.52]:
    q.cube(u,3.92,.74,.76,.16,9.68,stone)
    for j in range(1,13):
     q.cube(u,3.92,.752,.77,j*.72,j*.72+.025,'d7977b')
   for u in [-7.7,8.27]:q.cube(u,3.69,2.05,.67,.2,9.65,'be8761')
   for j in range(12):q.cube(-8.5+1.55*j,2.56,.18,5.12,9.35,9.73,edge,bottom=True)
   for h in [.8,4.98]:
    q.cube(-2,.07,6.53,.24,h,h+3.18,'e6dfd4')
    panels(q,-2,.2,5.8,h+.04,h+2.81,tex(33,'b1c7b3'),5)
   q.cube(6.32,2.06,1.85,3.68,2.62,2.89,'ebeae4',bottom=True)
   west_flight(q,1.4,5.42,3,.8,2.89,1.67,13)
   west_flight(q,5.42,1.4,1.2,2.89,4.98,1.67,13)
   west_guard(q,-7.6,1.4,3.855,4.98)
   west_guard(q,5.4,7.18,3.855,2.89)
   q.cube(-3.32,2.13,10.1,4.31,.11,.795,'a8a295','d1c9bc')
   for j in range(4):q.cube(-3.32,4.37+j*.32,10.3,.34,.12,.68-j*.14,'9a9185','d5cfc5')
   # Diamond stone inset on the stair return.
   q.cube(8.57,2,2.13,3.95,.33,9.63,'b68162')
   q.face([(9.65,5.8,2),(9.65,7.1,3.25),(9.65,8.4,2),(9.65,7.1,.75)],'412d26')
  else:
   front=z>=97
   count=max(2,round(w/5.6))
   span=w/count
   for j in range(count):
    u=-w/2+(j+.5)*span
    q.cube(u,.01,span-.14,.24,.78,9.6,'386060')
    for k in range(5):
     for c in range(3):
      quad(q,u+(c-1)*(span-.29)/3,.155,(span-.29)/3-.04,.88+k*1.74,2.55+k*1.74,
           ['538e80','76b29e','6eaa95','4e897a','609c88'][(j*13+k*3+c*7)%5])
     q.cube(u,.177,span-.09,.13,.78+k*1.74,.885+k*1.74,'d7e6d9')
    for c in (-1,1):q.cube(u+c*(span-.29)/6,.18,.071,.12,.81,9.62,'e7eee1')
    q.cube(u-span/2+.065,.204,.354,.49,.24,9.71,stone)
    if front and abs(x-118)>9:
     for s0 in (-1,1):west_cond(q,u+s0*.595,.59,.84)
   for j in range(count*3):
    u=-w/2+(j+.5)*span/3
    if front and abs(x-118)<.05 and abs(u)<3.95:continue
    q.cube(u,.65,.115,1.39,9.37,9.75,edge,bottom=True)
  project(m,q,x,z,a)
 # Service enclosures and rooftop extractor cowls, well behind the parapet.
 for side in [-1,1]:
  m.cube(118+side*13,83,7,3.3,10.19,11.03,'a1a7a3','d8d8d2')
  for j in range(3):
   m.shaft(118+side*13+j*1.87-1.87,83,.74,11,11.3,'778785',16)
   m.shaft(118+side*13+j*1.87-1.87,83,.61,11.29,11.34,'465353',16)
 for x0 in (101,135):
  m.cube(x0,102.4,9.1,1.02,.09,.38,'ddd7c7','647834')
  for j in range(11):m.shaft(x0+(j-5)*.81,102.4,.56,.33,.75+.08*(j%2),'6b933c',8,.42)
def west_dorm(m,p,key):
 five=key==WEST5
 coral='d77358' if not five else 'b2785e'
 white='eeeae1'
 step=3.28;H=step*6+.17
 m.prism(p,0,H,white,False)
 m.prism(p.buffer(.07,join_style=2),.06,6.41 if not five else .59,coral if not five else '998b82',False)
 m.prism(p.buffer(.33,join_style=2),H,H+.48,coral,'b4b4ac',cap=True)
 m.prism(p-p.buffer(-.21,join_style=2),H+.48,H+.87,'d2cbc2',white)
 for x,z,a,w in west_faces(p):
  if w<3.8:continue
  q=Mesh()
  lng=abs(cos(a))>.8
  main=w>25 and lng
  openwing=five and main and (z>140 or z<119)
  # Keep the paired volumes and the joining stair clear of one another.
  if key in [WEST4N,WEST4] and not lng and w>12:continue
  n=max(1,round(w/(3.45 if lng else 5.7)))
  stepX=(w-.42)/n
  for i in range(6):
   h=.21+i*step
   if main:
    q.cube(0,.14,w,.36,h+2.89,h+3.16,white if i>0 or five else coral)
    q.cube(0,.21,w,.47,h+2.75,h+2.89,coral)
   for j in range(n):
    u=stepX*(j-(n-1)*.5)
    if key!=WEST4N and i==0 and abs(u)<4.6 and (not lng and x<95 or five and z<117):continue
    hi=h+2.66;lo=h+(.41 if openwing else .9 if lng else 1.32)
    q.cube(u,.112,stepX*.93,.126,lo-.23,hi+.093,coral)
    quad(q,u,.19,stepX*.79,lo,hi,tex(16+(i*5+j*7)%8,'dededa'))
    if openwing:
     q.cube(u,.51,stepX,.95,h+.12,h+.24,white,bottom=True)
     q.cube(u,.907,stepX,.134,h+.24,h+.79,'e6d2bb')
     q.cube(u,.92,stepX,.11,h+1.12,h+1.18,'775d50')
     for j2 in range(6):q.cube(u+(j2-2.5)*stepX/6,.92,.047,.054,h+.76,h+1.13,'775d50')
     q.cube(u-stepX*.5,.49,.16,.95,h+.14,h+3.42,'f0eadc')
    elif main and j%2==0:
     west_cond(q,u+stepX*.287,.46,h+.72)
    elif not lng:
     q.cube(u,.186,stepX*.88,.39,hi,hi+.115,coral)
     q.cube(u+stepX*.48,.16,.13,.32,h,h+3.28,white)
  project(m,q,x,z,a)
 if five:return
 for x in ([103,134] if key in (WEST4,WEST4N) else [105,136]):
  for z in ({WEST2:[178,199],WEST4:[305],WEST4N:[278]}[key]):
   m.shaft(x,z,1.97,H+.48,H+2.29,'968579',20)
   m.shaft(x,z,2.025,H+2.25,H+2.39,'c8bcb0',20)
   m.shaft(x,z,.36,H+2.39,H+2.61,'747876',12)
 if key==WEST4N:return
 # Open scissors at the east end, the other end has the covered main doorway.
 q=Mesh()
 span=11.42 if key==WEST2 else 15
 for j in range(5):
  h=.14+j*step
  q.cube(0,1.14,span,2.23,h,h+.14,white)
  q.cube(0,1.2,2.32,2.32,h+1.45,h+1.78,'cec9bd')
  for d in [-1,1]:
   west_flight(q,d*span/2,d*1.05,1.64,h+.14,h+1.78,.97,10)
   west_flight(q,d*1.05,d*span/2,.57,h+1.78,h+step+.14,.97,10)
 q.cube(0,1.14,span,2.3,.14+5*step,.28+5*step,white)
 west_guard(q,-span/2,span/2,2.24,.28+5*step)
 q.cube(0,1.12,span+.21,2.83,H,H+.48,coral,'b4b4ac',bottom=True)
 project(m,q,142.18 if key==WEST2 else 140.9,188.78 if key==WEST2 else 291.5,-pi/2)
def parcel_sheet(m,left,right,z0,z1,h0,h1):
 # Folded seams run down the fall of the roof, with a thin metal return at the verge.
 def strip(a,b,c,d,colour):
  pts=[(a,h0+c,z0),(a,h1+c,z1),(b,h1+d,z1),(b,h0+d,z0)]
  m.face(pts if z1>z0 else pts[::-1],colour)
 strip(left,right,0,0,'247dd2')
 n=round((right-left)/.36)
 for j in range(n):
  x=left+(j+.5)*(right-left)/n
  strip(x-.05,x-.021,0,.045,'56a2e1')
  strip(x-.021,x+.021,.045,.045,'378ee1')
  strip(x+.021,x+.05,.045,0,'15599f')
 for x in [left,right]:
  strip(x-.045,x+.045,.058,.058,'77b5e7')
  m.face([(x,h0+.06,z0),(x,h1+.06,z1),(x,h1-.125,z1),(x,h0-.125,z0)],'134d87')
 m.cube((left+right)/2,z1,right-left+.085,.09,h1-.12,h1+.045,'195799','56a2e1',bottom=True)

def west_parcel(m,p):
 # One light steel shed, a narrow SF bay under the same ridge at the west end.
 m.prism(p,.03,.33,'929795',False)
 m.prism(p,.32,3.59,'2179bf',False)
 for x,z,a,w in west_faces(p):
  q=Mesh()
  gable=w<12
  def top(u):return 3.59+(.76*(1-abs(u)/5.5) if gable else 0)
  if gable:q.face([(-5.5,3.58,0),(5.5,3.58,0),(0,4.35,0)],'277dc3')
  # Trapezoidal ribs of blue colour-coated sheet, not a glass curtain wall.
  n=round(w/.26)
  for j in range(n):
   u=w*((j+.5)/n-.5)
   for v,d,t,e,c in [(-.047,.001,-.024,.038,'4099d9'),(-.024,.038,.024,.038,'2886d2'),(.024,.038,.047,.001,'10538c')]:
    q.face([(u+v,.32,d),(u+t,.32,e),(u+t,top(u+t),e),(u+v,top(u+v),d)],c)
  q.cube(0,.031,w+.04,.093,.32,.414,'134e83')
  for s in [-1,1]:q.cube(s*(w/2-.035),.024,.132,.133,.22,3.56,'154771')
  if gable:
   for k in [-1,1]:
    q.cube(k*2.93,.071,1.66,.097,2.27,2.86,'143e5b')
    for j in range(6):q.cube(k*2.93,.148,1.58,.114,2.31+j*.094,2.35+j*.094,'a2bace')
   if x<101:
    q.cube(0,.127,5.35,.153,1.34,2.22,'263344')
    q.cube(0,.207,5.36,.045,1.33,1.406,'dc302d')
    letters(q,'顺丰快递',0,.211,1.814,.584,'fffefa',spacing=1.28,depth=.034)
  project(m,q,x,z,a)
 for s in [-1,1]:
  parcel_sheet(m,99.58,136.42,154,154+s*5.92,4.39,3.523)
  for x in [100.18,135.82]:
   m.shaft(x,154+s*5.644,.084,.13,3.53,'afbbc6')
 m.cube(118,154,37,.285,4.354,4.482,'15599e','449ae0',bottom=True)
 # Projecting lean-to, posts, rain gutter and cross braces along the collection side.
 parcel_sheet(m,99.75,136.25,159.54,161.37,3.142,2.96)
 m.cube(118,161.24,36.38,.142,2.803,2.95,'435970',bottom=True)
 m.cube(118,160.47,36.42,1.77,2.937,2.952,'90a8b7',bottom=True)
 for x in [100.12,106.4,111.33,116.26,126.14,131.07,135.88]:
  m.cube(x,161.197,.106,.107,.14,2.926,'587082')
  m.cube(x,160.42,.105,1.72,2.82,2.958,'435566',bottom=True)
  m.cube(x,161.197,.137,.138,.18,.651,'f1ba44')
  for j in range(2):m.cube(x,161.197,.141,.141,.23+j*.207,.31+j*.207,'30393d')
  for s in [-1,1]:
   if x+s*.58<100 or x+s*.58>136:continue
   for dz in [-.04,.04]:
    m.face([(x,2.32,161.2+dz),(x+s*.58,2.84,161.2+dz),(x+s*.47,2.84,161.2+dz),(x,2.43,161.2+dz)],'465a70')
 # Shuttered openings and narrow ticket windows. Both thresholds share the paved apron.
 m.cube(118,160.6,36.38,2.56,.073,.221,'898d90','bdbfbc')
 m.cube(106.4,159.579,.19,.119,.22,3.54,'c9d6dc')
 for x in [103.2,121.2]:
  half=1.03 if x<106.4 else 1.63
  m.cube(x,159.57,2*half+.18,.086,.225,2.99,'283b4c')
  for s in [-1,1]:m.cube(x+s*(half+.075),159.636,.143,.188,.223,2.929,'a8bbc1')
  for j in range(7):m.cube(x,159.66,2*half,.126,2.631+j*.049,2.672+j*.049,'b2c3cc','d2dce1',bottom=True)
  m.cube(x,159.755,2*half+.251,.299,2.857,2.99,'5f7787',bottom=True)
 for x in [101.225,105.17,109,113.89,128.64,133.48]:
  w=.93 if x<106 else 2.84
  m.cube(x,159.61,w+.16,.156,1.04,2.18,'b8c9d1')
  n=2 if w<1 else 4
  for j in range(n):quad(m,x+w*((j+.5)/n-.5),159.7,w/n-.033,1.11,2.115,tex(33+j%3,'8aa1ae'))
  m.cube(x,159.761,w+.23,.428,1.021,1.086,'8fa0aa','d4dbdf',bottom=True)
  m.cube(x,159.721,w,.037,1.876,1.915,'abc1cc')
 for x,s in [(117.8,'取件'),(124.6,'寄件')]:
  m.cube(x,159.61,1.32,.129,1.38,1.99,'edf6fd')
  letters(m,s,x,159.681,1.68,.397,'0c5898',depth=.02)
 for x in [103.2,121.2]:
  sf=x<106.4
  w=6.22 if sf else 10.44
  m.cube(x,161.32,w+.08,.212,2.697,3.688,'d4e1e9',bottom=True)
  m.cube(x,161.445,w,.092,2.734,3.647,'232b36' if sf else '0559b0')
  m.cube(x,161.501,w,.04,2.726,2.807,'ed3537' if sf else '4dc4f8')
  if sf:
   letters(m,'SF',x-1.976,161.504,3.223,.705,'fffdfa',spacing=.594,depth=.033)
   m.cube(x-1.191,161.52,.037,.039,2.94,3.52,'ef4148')
   letters(m,'顺丰快递',x+.77,161.498,3.219,.6,'ffffff',spacing=1.3,depth=.039)
  else:letters(m,PARCEL,x,161.498,3.222,.697,'ffffff',spacing=1.43,depth=.039)
 # Low wire roll cages beside the loading bays.
 for x in [107.47,114.97,127.04,134.53]:
  z=160.38
  for s in [-1,1]:
   for k in [-1,1]:
    m.cube(x+s*.49,z+k*.322,.065,.133,.222,.373,'36424c')
    m.cube(x+s*.49,z+k*.322,.039,.041,.33,1.544,'a5b8c0')
  m.cube(x,z,1.056,.719,.339,.419,'5f7481')
  for i in range(3):
   for j in range(2):
    h=.419+i*.264;u=x+.468*(j-.5)
    if i==2 and j:continue
    m.cube(u,z,.442,.54,h,h+.254,'b98752','d6ae76')
    m.cube(u,z,.058,.549,h,h+.256,'e7c590')
    m.cube(u+.087,z+.273,.094,.012,h+.108,h+.175,'fff9ef')
  for j in range(6):
   h=.47+j*.209
   for k in [-1,1]:m.cube(x,z+k*.322,1.015,.024,h,h+.021,'96a7ae')
  for j in range(7):m.cube(x+(j-3)*.138,z+.322,.014,.014,.401,1.531,'a1b2ba')
def west_model(key,p):
 m=Mesh()
 if key==YONG:
  p=Polygon([(119.06,66.53),(151.92,76.29),(144.25,102),(127,98),(109,98),(90,101),(90,76)])
  west_yong(m,p)
  return p,2,m
 if key==PARCEL:
  p=block(118,154,36,11)
  west_parcel(m,p)
  return p,1,m
 if key==WEST5:p=box(93,116,145,143)-box(103,125,135,134)
 if key==WEST4:p=p.union(box(92.5,284,101,300))
 west_dorm(m,p,key)
 return p,6,m
def west_door(m,p,key):
 data=signs[key].copy()
 if key==PARCEL:
  sf=spec('顺丰快递',(103.2,159.5),'生活','顺丰速运 顺丰 西区顺丰 西区顺丰快递 SF sf 快递 寄件',note='西区蓝色铁皮棚最西边的小间，紧邻菜鸟驿站。门向和陈设为示意。',style='dark',dist=13)
  for shop in [data,sf]:
   u,v=shop['target']
   shop['focus']=[u,v+2.04,3.22,0]
  return dict(sign=data,entrances=[sf])
 x,z,a=signPosition(p,data['target'])
 q=Mesh()
 if key in (WEST5,WEST4,WEST2):
  focus=doorway(m,x,z,a,data)
  clearances.append(block(x-sin(a)*6,z+cos(a)*6,13,12,a))
  return dict(sign=dict(data,focus=[round(v,4) for v in focus]),entrances=[])
 assert key==YONG
 h,w=8.32,12.64
 # Wide threshold and a clear centre pair for the continuous walk-in aperture.
 q.slab(0,3.39,w+1.56,6.78,.177,tex(55))
 q.cube(0,1.235,w,2.51,.16,.795,'a09c8f','d6cfc2')
 for j in range(4):q.cube(0,2.67+j*.38,w+.18*j,.383,.14,.665-j*.133,'9f9a90','d9d5cc')
 q.cube(0,.225,8.4,.51,.79,3.45,'153747')
 for i in range(8):
  u=(i-3.5)*1.02
  quad(q,u,.499,.988,.81,3.34,tex(32+i%6,'b9d7d3'))
  q.cube(u+.48,.519,.046,.085,.81,3.4,'b0bcb9')
 for d in (-1,1):
  q.cube(d*4.45,.367,.56,1.25,.75,3.66,'f3f2ec')
  for j in range(2):q.cube(d*(1.46+.91*j),.582,.04,.1,1.65,2.3,'ede9d4')
 q.cube(0,.27,7.53,.79,4,10.66,'bc8063')
 for d in (-1,1):q.cube(d*1.84,.657,3.55,.27,4.32,10.79,'c28f75')
 for r,sz,c in [(.81,1.28,'e9ded2'),(.84,1.15,'477b73')]:
  q.face([(-sz,5.98,r),(0,5.98+sz,r),(sz,5.98,r),(0,5.98-sz,r)],c)
 letters(q,'雍园',0,.85,h,2.31,'fac766','simkai.ttf',1.54,.13)
 q.cube(0,1.82,16.3,3.83,4.16,4.49,'efefec','e1e0da',bottom=True)
 for i in range(-6,7):q.cube(i*1.21,2,.138,3.78,3.96,4.19,'eff1ed',bottom=True)
 q.cube(0,.5,12.1,1.22,3.34,4.04,'f7f7f3')
 q.cube(0,1.14,7.7,.08,3.4,3.99,'a13222')
 letters(q,'欢迎回家',0,1.21,3.68,.397,'ffdc8a','simkai.ttf',1.52,.025)
 project(m,q,x,z,a)
 return dict(sign=dict(data,focus=[x,z+.99,h,0]),entrances=[])
