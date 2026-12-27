# Paving fields, edging, planters, monument aprons, palms and the water court.
m=Mesh()
def paving(x,y,w,d,z,nx,ny,c):
 for j in range(ny):
  for i in range(nx):
   m.slab(x+w*((i+.5)/nx-.5),y+d*((j+.5)/ny-.5),w/nx+.004,d/ny+.004,z,tex(55,tone(c,F.uniform(.97,1.01))))
paving(187.7,740.86,72,25.59,.074,8,3,'e5dfd9')
paving(187.7,722.15,50,12,.209,8,2,'ebe6e1')
for dx in [-24,-12,12,24]:
 m.slab(187.7+dx,737,.21,18.1,.095,'817f7b')
for y in [730.07,745.11]:
 m.slab(187.7,y,72,.29,.09,'86827a')
paving(186,649,39.55,72,.231,5,8,'e8e3d9')
paving(189,605.25,98,11.57,.134,10,1,'f1ede8')
paving(332,400,32,40,.146,4,4,'d6d2cf')
paving(400,393,22,21,.206,3,3,'d7d5cf')
paving(570,372,13,17,.18,2,2,'dddacf')
for i in [-1,1]:
 for q in [7.9,8.23,19.5]:m.slab(186+q*i,649,.165,72,.251,'8a8782')
 for y in [625,644,663,682]:
  m.slab(186+i*13.83,y,10.99,.215,.254,'9d938b')
 for y,length in axis_beds:
  m.cube(186+i*22,y,4.8,length-.65,.29,.59,'afa99f','627846')
# Round fountain with water plane clipped to a disk, stone coping and foam jets
for j in range(48):
 a=2*pi*j/48;b=2*pi*(j+1)/48
 def radpt(d,q,h):return (186+d*cos(q),h,652+d*sin(q))
 m.face([radpt(5.0,a,1),radpt(5,b,1),radpt(9.38,b,1),radpt(9.38,a,1)],tex(50,'92b4ba'))
 m.face([radpt(9.39,a,1.1),radpt(9.39,b,1.1),radpt(10,b,1.1),radpt(10,a,1.1)],'36403f')
 m.face([radpt(10,a,.2),radpt(10,a,1.12),radpt(10,b,1.12),radpt(10,b,.2)],'33383a' if j%2 else '394241')
 if j%3==0:
  ox,oy=186+7.79*cos(a),652+7.79*sin(a)
  m.shaft(ox,oy,.112,1.01,1.13,'878d80',10)
  for k in range(8):
   def jet(t):return radpt(7.79-t*1.9,a,1.1+2.6*t*(1-t))
   x,h,y=jet(k/8);u,t,v=jet((k+1)/8)
   m.face([(x-.028,h,y),(x+.028,h,y),(u+.028,t,v),(u-.028,t,v)],'cde3df')
for side in [-1,1]:
 for x in [187+side*20,187+side*25]:
  m.cube(x,444,1.12,9.76,.2,.64,'a39c92','6d8950')
# low hedges with distinct rounded clusters, retained along the main walkway
def hedge(x,y,d,r):
 for i in range(int(d/r)):
  q=y-d/2+i*r+r/2;w=r*F.uniform(.75,1.05);h=.5+F.uniform(.45,1)*r
  m.shaft(x,q,w,.36,h,'426a31',8,w*.84)
  m.shaft(x,q,w*.84,h,h+.31,F.choice(['709839','798f37','4f8129','799933']),8,w*.46)
for side in [-1,1]:
 for y,length in axis_beds:hedge(186+side*20.6,y,length-.9,.91)
 for x in [332+side*14.2,332+side*15.45]:hedge(x,406,19,1)
 hedge(400+side*6.21,390,12,.85)
 hedge(570+side*5.12,368,10,.68)
for i in range(6):hedge(186+(-1 if i<3 else 1)*(10.95+i%3*.65),713,3.9,.78)
def palm(x,y,h):
 m.shaft(x,y,.35,.2,h,'75664e',10,.21)
 for j in range(1,int(h/.29)):
  m.shaft(x,y,.34-j*.13/(h/.29),.29*j,.29*j+.05,'958069',10)
 for k in range(21):
  q=2.4*k
  u,v=cos(q),sin(q);span=F.uniform(2.64,3.95)
  slope=-2.7+k*.236
  for i in range(12):
   t=i/12;r=t*span;l=.69*sin(pi*t)**.6+.12
   z=h+slope*t+5*t*(1-t)
   for s in [-1,1]:
    a,b=x+r*u,y+r*v
    m.face([(a,z,b),(a+u*.38,z+.12,b+v*.38),(a+u*.83+s*l*v,z-.54,b+v*.83-s*l*u),(a+u*.51+s*l*v,z-.62,b+v*.51-s*l*u)],F.choice(['3a6332','386937','62873b','466929','376434']))
for x,y,h in [(309,383,8),(354,384,7),(306,392,9),(357,392,9),(162,663,8),(211,663,8),(161,627,8),(211,627,8)]:palm(x,y,h)
for u in [-1,1]:
 for j in range(4):palm(486+u*(11+6.89*j),416,5.6+.34*(j%2))
 for j in range(3):palm(570+u*8,366+6*j,8.84)
for j in range(5):m.cube(493,410+j*.45,10.6,.47,.21,.98-j*.16,'b38774','d8c8bf')
for j in range(12):
 m.cube(390,389+j*.92,.79,.92,.09,1.04,'995a45','be836a')
m.shaft(332,402,5.93,.149,.54,'ada89b',48)
m.shaft(332,402,5.54,.536,.58,'429693',48)
m.shaft(332,402,2.83,.578,.77,'5e9594',48)
m.shaft(332,402,.083,.758,17.83,'c4c5bf',8)
for side in [-1,1]:
 for xx,yy,h in [(316+side*13,454,6.98),(447+side*18.35,711,7.48),(395+side*14.7,715,7.85)]:
  if roads.distance(Point(xx,yy))>1:palm(xx,yy,h)
west_rng=F.getstate()
for x in [97,104,132,139]:palm(x,102.43,8.64+(x%3)*.34)
for z in [180,194,282,300]:palm(86.1,z,7.4)
F.setstate(west_rng)
push(m,'中轴铺地 · 叠水 · 小叶绿篱 · 棕榈','02 水岸景观')
m=Mesh()
hotel_court(m)
push(m,'粤海酒店停车坪与石匾','03 道路与广场')
