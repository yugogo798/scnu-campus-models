# Local east/south plan. Window frames and sills project out along each wall normal.
F=random.Random(20261214)
def tex(i,t='ffffff'):return (i,t)
ivory='eee9de'
def quad(m,x,y,w,z,k,c):
 m.wall((x+w/2,y),(x-w/2,y),z,k,c)
def panels(m,x,y,w,z,k,c,num=1):
 for j in range(num):quad(m,x-w*.5+w*(j+.5)/num,y,w/num,z,k,c)
def bar(m,a,b,w,h,k,c):
 x,y=a;u,v=b
 m.cube((x+u)/2,(y+v)/2,hypot(u-x,v-y),w,h,k,c,a=atan2(v-y,u-x),bottom=True)
def faceblock(m,a,b,h,k,d,c):
 # Five visible surfaces of a projecting stone sill, back embedded in the facade.
 x,y=a;u,v=b;L=hypot(u-x,v-y)
 n=(v-y)/L*d;r=(x-u)/L*d
 q=(x+n,y+r);s=(u+n,v+r)
 m.wall(q,s,h,k,c)
 m.face([flat(q,k),flat(a,k),flat(b,k),flat(s,k)],tone(c,1.07))
 m.face([flat(q,h),flat(s,h),flat(b,h),flat(a,h)],tone(c,.57))
 m.wall(a,q,h,k,tone(c,.83));m.wall(s,b,h,k,tone(c,.83))
def facade(m,a,b,base,step,f,style,trim='ebeae5',mode=0):
 x,y=a;u,v=b;dx=u-x;dy=v-y;L=hypot(dx,dy)
 if L<3.35:return
 dx/=L;dy/=L
 def pos(l,r):return (x+l*dx+dy*r,y+l*dy-dx*r)
 def strip(a,b,z,k,c,r):m.wall(pos(a,r),pos(b,r),z,k,c)
 glass=style=='glass';brick=style=='brick';res=style=='res'
 width=3.22 if res else 3.74 if brick else 3.92
 n=max(1,round((L-1)/width))
 margin=.33 if L>6 else .2
 span=(L-2*margin)/n
 main=(L>11 or brick) and (abs(dx)>.42 or not res)
 hasDark=style=='sport'
 for j in range(f):
  z=base+step*j
  lo=z+step*(.08 if glass else .224 if res else .25)
  hi=z+step*(.91 if glass else .812 if res else .854)
  for i in range(n):
   mid=margin+(i+.5)*span
   w=span*(.95 if glass else .755 if res else .806 if brick else .87)
   if res and i%6==3:w*=.66
   a=mid-w/2;b=mid+w/2
   if hasDark:tx=F.choice([33,34,35,42])
   elif glass:tx=F.randint(32,47)
   elif res:tx=F.randint(16,23)
   else:tx=F.randint(8,15)
   if (i==n//2 and j==0 and L>20 and not brick and not res):
    strip(a,b,z+.2,hi,tex(tx,'a5b0af'),.087)
   else:
    strip(a,b,lo,hi,tex(tx,F.choice(['f4f5ef','ffffff','deded9','ebedef'])),.085)
   if main:
    # independent projecting ledges on window bays
    faceblock(m,pos(a-.10,.016),pos(b+.10,.016),lo-.124,lo+.02,.31 if not res else .44,'d7d4c9' if not brick else 'f7eee0')
    if brick or mode:
     strip(a-.085,a+.035,lo,hi+.028,trim,.158)
     strip(b-.035,b+.085,lo,hi+.028,trim,.158)
     strip(a-.08,b+.08,hi-.035,hi+.116,trim,.152)
  if not main:continue
  strip(.13,L-.13,z+step-.38,z+step-.06,tone(trim,.75),.076)
  faceblock(m,pos(-.015,.01),pos(L+.015,.01),z+step-.22,z+step-.02,.36 if brick else .205,trim)
  if brick:
   for i in range(0,n):
    strip(margin+i*span,margin+(i+1)*span,z+.065,lo-.14,tex(1,'ebddd7'),.048)
 if main:
  for i in range(0,n+1,1 if brick else 4):
   q=margin+i*span;d=.115 if not res else .08
   faceblock(m,pos(q-d,.012),pos(q+d,.012),base+.12,base+step*f,.27,trim)
def building(m,p,f,style='class',h=0,step=3.55,roof=False,wall=None,detail=True):
 p=p.simplify(.18)
 if not wall:wall=F.choice({'res':['d8c9b2','e8d9c4','e4d9ce','e4d6be','ece8dd'],'class':['ece9e2','e0dfd8','e6e1d7','dededb'],'brick':['bd6b54'],'glass':['c7d4d7'],'sport':['e0e5e4']}[style])
 trim='f6f1e7' if style!='glass' else 'e7eff1'
 H=h+step*f
 m.prism(p,h,H,wall,False,cap=True)
 m.prism(buf(p,.15),h,h+.61,'847e75','c9c6b9')
 for q in polylist(p):
  shape=orient(q)
  for ring in [shape.exterior,*shape.interiors]:
   for a,b in zip(list(ring.coords),list(ring.coords)[1:]):
    facade(m,a,b,h,step,f,style,trim)
 m.prism(p.buffer(.46,quad_segs=1,join_style=2),H,H+.53,trim,F.choice(['acaeaa','aeb2ae','b3b0aa','a1a5a7']))
 if not roof:
  m.prism(p-buf(p,-.28),H+.53,H+.98,'c2bbae',trim)
  if detail and p.area>145:
   x,y=p.representative_point().coords[0];x1,y1,x2,y2=p.bounds
   if p.contains(block(x,y,5,4)):
    m.cube(x,y,5,4,H+.54,H+2.66,wall)
    m.cube(x,y,5.51,4.55,H+2.66,H+2.95,trim)
    quad(m,x,y+2.02,2.91,H+.79,H+2.32,tex(49))
   for s in [-1,1]:
    for j in range(1 if p.area<700 else 3):
     a=x+s*((x2-x1)*.24+j*2.3);b=y+(y2-y1)*.13
     if p.contains(block(a,b,2,2)):
      m.cube(a,b,1.78,1.78,H+.56,H+1.63,'8e9596','dedfdc')
      m.shaft(a,b,.61,H+1.63,H+1.75,'5a6667')
 return H+.56
def stairs(m,x,y,w,h,n,run,posts=True):
 for i in range(n):
  z=.23+(h-.23)*(1-i/n)
  m.cube(x,y+run*(i+.49),w,run*1.025,0,z,'a39a8b','e1dcd1')
  m.cube(x,y+run*(i+.965),w,.043,z-.018,z+.012,'e9e6d9')
  if posts:
   for q in [-1,1]:
    for off in [w*.5,w*.185]:
     u=x+off*q
     m.cube(u,y+run*(i+.5),.31,run+.016,.1,z+.23,'ddd9cc')
     if i%3==0:m.shaft(u,y+run*(i+.5),.043,z,z+.96,'706f67',6)
     m.wall((u,y+run*i),(u,y+run*(i+1)),z+.92,z+.99,'646361')
def entry():
 m=Mesh();x=188;y=726.5
 for side in [-1,1]:
  for d,w,h in [(8.65,3.58,12.15),(19,2.83,7.9)]:
   q=x+side*d
   for j in range(round(h/.71)):
    H=h/round(h/.71)
    m.cube(q,y,w,3.92,j*H,(j+1)*H,'9b9381')
    m.cube(q,y,w+.064,3.98,j*H+.02,(j+1)*H-.013,tex(48,F.choice(['ffffff','f5f3ed','fafaf8'])))
    m.cube(q,y+2.013,w*.74,.085,j*H+.021,(j+1)*H-.018,tex(48))
   m.cube(q,y,w+.2,4.18,.01,.74,'b2ac9d')
   for j in range(4):
    m.cube(q,y,w+.3+(.9 if j in (0,3) else .26),4.35+(.69 if j in (0,3) else .2),h+j*.33,h+(j+1)*.33,'ebe6db' if j!=1 else 'cec6b6','c6c1b0',bottom=True)
   for t in [-.55,.55] if d<10 else []:
    m.cube(q+t,y+2.14,.18,.34,3.48,4.14,'2d3538')
    m.shaft(q+t,y+2.31,.126,3.69,4.27,'212a2d',10,.204)
    m.shaft(q+t,y+2.31,.204,4.27,4.69,'fff5de',10,.06)
    m.shaft(q+t,y+2.31,.061,4.69,4.82,'f4e9d4',10,.006)
  m.cube(x+side*14,y,7.96,2.86,5.68,7.8,tex(48),bottom=True)
  m.cube(x+side*14,y,8.3,3.6,7.8,8.2,'eee9db',bottom=True)
  for z in [5.7,6.04,7.57]:m.cube(x+side*14,y+1.47,7.96,.11,z,z+.11,'d5ccbb')
  for b in range(22):
   a=x+side*(10.46+b*.335)
   top=4.3+.33*sin(b*pi/21)
   m.cube(a,y,.066,.083,.25,top,'25302f');m.shaft(a,y,.071,top,top+.13,'3d4344',6,0)
  for z in [.48,.74,3.78,3.97]:m.cube(x+side*14,y,7.5,.14,z,z+.084,'2b3331')
  for t in range(6):
   m.cube(x+side*(21.27+t*1.54),y,1.53,1.29,.03,4.23,tex(48),bottom=True)
  m.cube(x+side*25.17,y,9.26,1.62,4.23,4.45,'e9e4da')
  for t in range(12):
   m.cube(x+side*6.93,y-1.2-t*.44,.075,.07,.27,6.8,'2a2e2e')
  for z in [.71,1.17,6.43]:m.cube(x+side*6.93,y-3.61,.11,5.19,z,z+.1,'262d2e')
  for z in [707,715]:
   m.shaft(x+side*8.7,z,.99,.16,1.12,'844537',16,1.28)
   m.shaft(x+side*8.7,z,1.36,1.10,1.27,'af5746',16)
   m.shaft(x+side*8.7,z,1.23,1.26,1.31,'66583b',16)
   for k in range(23):
    a=k*2.4;r=1.0*sqrt(k/22)
    m.shaft(x+side*8.7+r*cos(a),z+r*sin(a),.36,1.3,1.43+1.26*(1-r*r),'487134' if k<13 else 'ae263b',7,.16)
 m.cube(x,y,15,3.1,8.55,11.16,'c9c3b6',bottom=True)
 panels(m,x,y+1.566,14.7,8.55,11.16,tex(48),7)
 for j in range(1,7):m.cube(x-7.35+2.1*j,y+1.582,.014,.043,8.55,11.16,'a19986')
 for z in [8.34,11.13]:m.cube(x,y,15,3.47,z,z+.24,'efeadd',bottom=True)
 for off,c in [(.01,'61382b'),(.068,'be2518')]:write_chars(m,'华南师范大学',x,y+1.604+off,8.95+off,10.26,1.77,c)
 for side in [-1,1]:
  for j in range(4):
   u=188+side*(12.7+3.29*j)
   m.shaft(u,728.2,.055,7.9,10.4,'90928f')
   m.face([(u,10.4,728.2),(u+.91,10.21,728.16),(u+1.66,10.39,728.25),(u+1.57,9.46,728.25),(u+.79,9.24,728.16),(u,9.44,728.2)],['d6322e','f8a938','34a692','d73542'][j])
  for v in [731.45,734.16,736.87]:
   m.cube(x+side*5.88,v,.58,2.05,.09,.75,'d94532')
   m.cube(x+side*5.88,v,.64,2.07,.49,.59,'f7f4e5')
 push(m,'石牌正门','06 地标建筑',kind='building',source='approx',label='石牌正门')
 builds.extend([block(x+d,y,4,4) for d in [-19,-8.65,8.65,19]])
def first(m,p):
 # Lower classroom bars, red brick tower and recessed side galleries
 building(m,p,4,step=3.83,wall='c29276',detail=False)
 for x in [136,254]:
  for y in [541,585]:
   m.cube(x,y,18.8,19.5,15.87,17.15,'f7ead5')
   m.hip(x,y,19.8,20.25,17.15,20.1,tex(6),.25)
 for side in [-1,1]:
  mid=190+side*25
  building(m,block(mid,556,31,29.7),6,'brick',15.85,3.7,detail=False)
  quad(m,mid,570.98,31,15.86,38.04,tex(1))
  facade(m,(mid+15.5,571.04),(mid-15.5,571.04),15.87,3.69,6,'brick',ivory,1)
  m.cube(mid,556,31.71,31.5,38.59,39.13,'f6ebd4')
  for j in range(1,8):
   x=mid-15.5+3.875*j;m.cube(x,571.51,.48,.51,16,35.05,ivory)
  for z in [34.51,38.17]:m.cube(mid,571.47,31.62,.9,z,z+.49,'f7edde')
  x=190+side*7.52
  m.cube(x,556,5.3,33,15.86,39.78,tex(1))
  for j in range(6):
   z=16+j*3.69
   quad(m,x,572.55,2.16,z+1.05,z+2.83,tex(9))
   m.cube(x,572.73,2.55,.6,z+.9,z+1.06,ivory)
  # recessed bays on each side of the entry
  for j in range(4):
   u=190+side*(19.1+5.97*j)
   m.cube(u,595.54,5.95,2.69,.1,16.42,'c5825b')
   for k in range(4):
    z=.17+k*4.05
    quad(m,u,596.91,5.95,z+.06,z+3.95,tex(11+k,'9f9891'))
    m.cube(u,597.66,5.86,1.36,z+.36,z+1.1,'bb7653')
    m.cube(u,597.92,6.03,1.37,z+1.1,z+1.23,'e5d6bf')
    m.cube(u,597.74,6.01,1.38,z+3.72,z+4.07,'f2dfc4')
   m.cube(u+side*2.97,598.17,.52,.69,.06,16.6,'ebd9b8')
  m.cube(190+side*28,596.84,24.8,4.23,16.4,17.11,'ede0c3',bottom=True)
 m.cube(190,556,10.21,35,15.8,40.68,'f5eedc')
 for j in range(5):
  m.cube(186+j*2,573.61,1.13,.37,16,38.6,tex(38))
 for j in range(7):
  m.cube(190,573.95,10.25,.67,16+j*3.65,16.5+j*3.65,'f9efdf')
 for j in range(6):
  m.cube(185+j*2,574,.3,.64,16,39.2,'f6ecdb')
 for z,w in [(39.28,21.2),(40.19,22.4),(41.87,23.8)]:
  m.cube(190,556,w,36.4,z,z+.55,'f2e5c9',bottom=True)
 m.cube(190,556,19.68,34.98,40.73,41.87,'92674b')
 panels(m,190,573.61,18.72,40.74,41.85,tex(10),8)
 m.hip(190,556,23.7,36,42.42,45.63,tex(6),.29)
 m.face([(177.86,42.42,574.31),(180.47,45.63,571.62),(199.53,45.63,571.62),(202.14,42.42,574.31)],tex(6))
 m.cube(190,571.62,19.2,.32,45.56,45.82,'9e4e2b')
 for s in [-1,1]:
  m.face([(190+12.12*s,42.42,574.31),(190+9.53*s,45.63,571.62),(190,45.62,562.11),(190+12.12*s,42.42,561.88)],tex(6))
 m.cube(190,593.38,32.4,9.82,.21,20.25,'d7b595')
 panels(m,190,598.32,32.4,.36,20.18,tex(2),4)
 for j in range(5):
  z=.41+j*2.64
  for i in range(8):quad(m,183.07+i*1.98,598.59,1.978,z,z+2.61,tex(32+(j%3),'a3bcbb'))
  m.cube(190,598.65,16.22,.39,z+2.43,z+2.66,'303e3d')
 for i in range(7):
  x=183.7+2.1*i;quad(m,x,598.46,.81,15.53,18.22,tex(10))
  m.cube(x,598.67,1.04,.43,15.4,15.55,'eddec6')
 for s in (-1,1):
  x=190+s*11.95
  m.cube(x,598.53,6.43,.57,2.75,14.12,'9e7652')
  m.cube(x,598.82,6.19,.36,2.91,13.97,tex(51))
  for j in range(30):
   z=3.05+j*.347;u=x+s*(1.9-.68*math.cos(j*.46))
   m.cube(u,599.063,.23,.123,z,z+.35,'ad895e')
  m.cube(190+8.29*s,598.62,.51,.68,.51,15,'efd9b9')
 for z in [14.53,19.6,20.29]:m.cube(190,593.75,33.25,10.64,z,z+.45,'f3e5cb',bottom=True)
 m.cube(190,599.04,14,2.81,3.18,3.57,'dac29f',bottom=True)
 for x in [183.7,196.3]:m.cube(x,599.77,.69,.68,.05,3.21,'e4dac2')
 stairs(m,190,600.08,14.81,.97,5,.32,False)
 # University crest on the cornice
 quad(m,190,599.34,2.86,17.61,20.74,tex(56))
def library():
 m=Mesh()
 p=block(187,417,96,42)-block(187,412,21,13)
 # Elevated connection above the cross street, no piers on the roadway.
 m.cube(196,389.5,9,14,7.4,10.8,'719799')
 for h in (7.1,10.8):m.cube(196,389.5,9.4,14,h,h+.34,'e4e3dd')
 building(m,p,5,'class',step=4.27,wall='dcdedb')
 # Deep arches, portholes, and the rounded glass reading room over the stairs.
 for side in [-1,1]:
  for j in range(3):
   u=187+side*(15.9+8.72*j)
   m.cube(u,438.58,8.73,1.24,0,22.11,'848f8d')
   for k in range(5):
    h=.39+4.17*k
    panels(m,u,439.24,8.63,h+.86,h+3.29,tex(34+k,'87b498'),3)
    quad(m,u,439.26,2.4,h+.44,h+.86,'924942')
   for s in [-1,1]:m.cube(u+4.36*s,439.94,.94,2.84,.14,22.31,'f1f0e9')
   archrim(m,u,441.36,17.58,3.89,1.02,ice)
   for k in range(24):
    def pt(i,top):
     a=i*pi/24
     return (u+4.37*cos(a),22.36 if top else 17.58+4.37*sin(a),441.355)
    m.face([pt(k,False),pt(k,True),pt(k+1,True),pt(k+1,False)],ice)
  u=187+side*9.36
  m.cube(u,439.71,4.58,3.81,0,23.51,'edede7')
  for j in range(4):
   z=6.09+j*4.26
   disc(m,u,441.64,z,1.06,'655e57');disc(m,u,441.66,z,.925,'44635b')
   for dx in [-.48,.48]:quad(m,u+dx,441.69,.058,z-.76,z+.76,ice)
   quad(m,u,441.69,1.72,z+.34,z+.4,ice)
 m.cube(187,438.41,14.22,2.68,3.51,21.47,'283c37')
 panels(m,187,439.78,14.18,4.05,8.58,tex(36,'547767'),8)
 panels(m,187,439.78,14.18,8.59,21.47,tex(33,'70bf85'),8)
 for b,t,c in [(8,10.05,'c4c9d2'),(10.05,13.76,'477869'),(13.76,15.87,'c4c9d2')]:
  drum(m,187,439.6,7.21,b,t,c,28,.66)
 m.cube(187,437.36,25.7,11.22,20.43,26.26,'e2e4e2',bottom=True)
 panels(m,187,443.02,25.2,21.33,23.46,tex(34,'86af99'),10)
 for j in range(-4,5):quad(m,187+1.69*j,443.04,.54,24.08,25.43,'577d74')
 for i in range(8):
  a,b=i*pi/16,(i+1)*pi/16
  m.shaft(187,434.64,5.9*cos(a),26.26+3.75*sin(a),26.26+3.75*sin(b),'79bdb3',32,5.9*cos(b))
 m.cube(187,440.42,35,3.56,0,4.04,'bbb9b0')
 stairs(m,187,442,35.7,4.04,23,.305)
 for j in range(3):
  for side in [-1,1]:
   m.cube(187+side*(18.39+j*.36),444.98,1.11,8.43,0,4.42-.22*j,'cbcfc9')
 builds.append(p)
 push(m,'图书馆','06 地标建筑',kind='building',source='approx',label='图书馆',floors=5,**mount(m,p,'图书馆'))
def office(m,p):
 for side in (-1,1):
  x=332+side*28.1
  building(m,block(x,360,13.7,22.5),6,'class',step=3.79,wall='d8d9d6')
  m.cube(x,360,14.41,23.57,23.21,24.04,'905440',bottom=True)
  m.cube(332+side*21.6,371.5,1.21,1.18,.14,23.18,'ebebe3')
 building(m,block(332,360.06,43.1,23.04),8,'class',step=3.7,wall='dbdfde')
 m.cube(332,372.13,43.21,1.15,.12,29.74,'d7d2ca')
 for j in range(8):
  z=j*3.7
  panels(m,332,372.74,41.99,z+.95,z+2.98,tex(8+j,'958e86'),11)
  panels(m,332,372.87,42.44,z+2.98,z+4.55,tex(3),10)
  m.cube(332,372.93,42.81,.55,z+2.99,z+3.12,'d3d1c7')
 for s in (-1,1):
  m.cube(332+s*21.18,372.81,.85,.83,.18,30.08,'eae7e0')
  for level,(off,w,b,t) in enumerate([(1.86,3.87,8.29,16.34),(4.28,4.98,16.34,23.58),(6.44,6.02,23.58,30.29)]):
   q=332+s*off
   m.cube(q,374.41,w,3.18,b,t,'355461',bottom=True)
   for j in range(3):
    for i in range(3):
     x=q-w/2+w/6+i*w/3
     quad(m,x,376.038,w/3,b+j*(t-b)/3,b+(j+1)*(t-b)/3,tex(32+(level*3+i+j)%10,['92a9ab','d3e5ee','ffffff'][level]))
 for z in [29.8,30.45]:m.cube(332,361.8,44.83,28.64,z,z+.57,'834937','bb775c',bottom=True)
 m.cube(332,373.82,23,5.54,6.54,7.35,'934d3d',bottom=True)
 m.cube(332,373.51,34,4.48,.07,2.82,'c4bfb5')
 for i in range(8):
  m.cube(321.15+i*3.08,375.5,.46,.53,2.8,6.54,'b3a898')
 stairs(m,332,375.69,23,2.82,15,.33)
 for s in [-1,1]:
  for x in [331,333]:
   m.shaft(x,361+s*4,1.11,31,32.8,'537e79',18)
