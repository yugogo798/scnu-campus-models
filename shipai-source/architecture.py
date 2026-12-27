def hall(m,p):
 building(m,p,2,'sport',step=6.4,detail=False)
 x,y=p.centroid.coords[0];x0,y0,x2,y2=p.bounds
 w=(x2-x0)*.95;d=(y2-y0)*.9
 for j in range(24):
  q=(j+.5)/24
  h=13.4+3.8*sin(pi*q)
  m.cube(x,y+(q-.5)*d,w,d/24+.07,13.29,h,'9aaeb5','c9d9db' if j%3 else 'e9efed')
def grandstand(m):
 for j in range(9):
  m.cube(227-j,217,.992,130,0,1+j*.49,'cbc8b8','40809c' if j%3 else 'e4c67b')
 for y in range(157,282,10):
  m.cube(220,y,.4,.55,3.8,10,'637a7d')
 m.cube(224,218,12.6,133,10,10.55,'eeeddd',bottom=True)
def other_entry(name,x,y,a):
 m=Mesh()
 def beam(u,v,w,d,h,H,c):
  m.cube(x+cos(a)*u-sin(a)*v,y+sin(a)*u+cos(a)*v,w,d,h,H,c,a=a,bottom=True)
 if name=='西门':
  q=Mesh()
  for side in [-1,1]:
   u=side*7.74;h=10.4 if side==1 else 5.04
   q.cube(u,0,3.28,2.56,0,h,'903e36')
   q.cube(u,1.31,1.88,.14,1.31,h-.94,'ebe1d4')
   q.cube(u,1.52,3.68,.96,.03,.83,'864837')
   for k in range(5):q.shaft(u+k*.63-1.25,1.61,.48,.79,1.52,'46733a',6,.21)
   for j in range(14):
    a0=j*.57;b0=a0+.57;z0=7.78-.28*a0;z1=7.78-.28*b0
    q.face([(side*a0,z0,.94),(side*b0,z1,.94),(side*b0,z1,-5.38),(side*a0,z0,-5.38)],'253c56')
    for k in [0,.46]:q.face([(side*a0,z0+k,.94),(side*b0,z1+k,.94),(side*b0,z1+k+.065,.94),(side*a0,z0+k+.065,.94)],silver)
    q.face([(side*a0,z0,.94),(side*b0,z1+.46,.94),(side*b0,z1+.54,.94),(side*a0,z0+.08,.94)],ice)
   q.shaft(side*6,-5.1,.097,.06,6.13,silver)
   for j in range(7):
    q.cube(side*(6.12-j*.21),0,.061,.098,.25,2.25,silver)
  # Matching inner return, visible from the west rental bay.
  q.cube(7.74,-1.31,1.88,.14,1.31,9.46,'ebe1d4')
  rear=Mesh()
  vertical(rear,'华南师范大学',-7.74,1.398,8.62,1.02,'741e24')
  project(q,rear,0,0,pi)
  for side in [-1,1]:
   for j in range(14):
    x1=side*j*.57;x2=side*(j+1)*.57
    u=7.75-j*.1596;v=u-.1596
    for h in [0,-.43]:q.face([(x1,u+h,-5.39),(x2,v+h,-5.39),(x2,v+h+.05,-5.39),(x1,u+h+.05,-5.39)],silver)
    q.face([(x1,u,-5.4),(x2,v-.43,-5.4),(x2,v-.36,-5.4),(x1,u+.07,-5.4)],silver)
   for h in [.87,1.94]:q.cube(5.53*side,0,1.34,.06,h,h+.065,silver)
  vertical(q,'华南师范大学',7.74,1.398,8.62,1.02,'741e24')
  q.cube(-13.74,0,9.2,1.24,.06,4.43,'964c3c')
  for i in range(6):quad(q,-17+i*1.24,.66,1.17,1.4,3.39,tex(49))
  project(m,q,x,y,a)
  forbidden.append(block(x+6,y,32,37))
  push(m,name,'06 地标建筑',kind='building',source='approx',label=name)
  return
 if name=='南门':
  for u in [-5.3,5.3]:beam(u,-1,.14,14,.238,.27,'f3c04c')
  for v in [-4.6,-6.5]:beam(0,v,10.54,.26,.235,.278,'eab544')
  for i in range(13):beam(0,-3.16+.55*i,2.98,.56,.04,.25,['eab842','44454b'][i%2])
  for s0 in [-1,1]:
   for j in range(7):beam(s0*(1.34+.48*j),.2,.48,.12,.91,1.02,['efefeb','c34c37'][j%2])
  m.shaft(x+7.05,y-3,.035,.06,2.21,'86846e')
  m.shaft(x+7.05,y-3,1.64,2.21,2.97,'f5c641',12,.04)
 for side in [-1,1]:
  beam(side*7,0,1.1,2.8,0,5.1,'d6cbb3')
  beam(side*7,0,1.5,3.1,5.1,5.5,'fbf5e5')
  if name=='南门':beam(side*4,0,.32,.32,0,1.3,'d46c4e')
 if name!='南门':
  forbidden.append(block(x,y,25,16,a))
  push(m,name,'06 地标建筑',kind='building',source='approx',label=name)
  return
 beam(0,.25,2.5,3.6,.12,3.25,'d1c5af')
 beam(0,.25,2.55,3.65,1.18,2.95,'4d7780')
 beam(0,.25,3.55,4.25,3.25,3.64,'f7f0df')
 beam(0,.25,3.63,4.3,3.64,3.88,'ad5c44')
 forbidden.append(block(x,y,25,16,a))
 push(m,name,'06 地标建筑',kind='building',source='approx',label=name)
entry();library()
for nm,x,y,a in [('西门',6,330,pi/2),('东北门',1288,273,-pi/2),('南门',602,815,0),('东南门',945,813,-.22)]:other_entry(nm,x,y,a)
names={161293269:'计算机学院',1372280745:'马克思主义学院',278026419:'田家炳教育书院',167194977:'校史文博馆 · 教师教学技能实训中心',166880129:'手球馆',166883166:'陶园',1472219360:'西区看台'}
heights={167194969:6,167194988:8,161293269:6,166883166:3,1191273590:2,365982489:18,365982491:18,166880129:2,166880131:2,1472219325:2,1472219360:1,1472219291:1,167195005:12,334895532:12,167194997:12,328122428:10,1472219290:7}
special={166827821:first,167194988:office,166880129:hall,166880131:hall,1472219325:hall,1472219360:lambda m,p:grandstand(m)}
inventory=[]
for i,o in obs.items():
 t=o['tag']
 if 'building' not in t or i==1372630667:continue
 p=get(i)
 # The double stair flight belongs on the apron in front of the hall.
 if i==HANDBALL:p=Polygon([(x,z-6.25 if z>300 else z) for x,z in p.exterior.coords])
 builds.append(p)
 name=names.get(i,t.get('name',''))
 res=t['building']=='residential' or '宿舍' in name or '公寓' in name or '教师新村' in name
 f=int(t.get('building:levels',heights.get(i,R.choice([5,6,7]) if p.area>320 else 3)))
 style='res' if res else 'glass' if i in [334895532,167195005,1472219320] else 'class'
 m=Mesh()
 if i in profiles:
  f=profiles[i][2];name=' · '.join([profiles[i][0]]+[v['title'] for _,v in linked.get(i,[]) if v['title']!='计算机学院侧门'])
 if i in special and i not in profiles:special[i](m,p)
 else:
  if i==161293269:p=p-courtyard(161293272)
  if i==166883166:p=p-block(547,499,24,30)
  if i==LAB:p=p-box(449,634,482,661)
  builds[-1]=p
  if i in profiles:elevation(m,p,i)
  else:building(m,p,f,style,step=3.19 if res else 3.66)
 # Preserve the seeded facade sequence for the rest of the campus.
 if i in west_sites:
  p,f,m=west_model(i,p)
  builds[-1]=p
 if i in signs and i not in profiles and i not in special:name=signs[i]['title']
 label=name or ('北区住宅' if res else '校园楼宇')+str(i)[-4:]
 push(m,label,'06 地标建筑' if i in special else '04 公开轮廓建筑',kind='building',source='osm',osm=i,label=label,floors=f,known='building:levels' in t and i not in profiles,**mount(m,p,i))
 inventory.append([i,label,round(p.centroid.x),round(p.centroid.y),f,'building:levels' in t])
def extra(name,x,y,w,d,f=6,a=0,style='res',hip=False):
 p=shapes[name] if name in shapes else block(x,y,w,d,a)
 if name=='心理学院':
  p=courtyard(167194972)-courtyard(167194971)-courtyard(167194975)
 if name not in west_sites and (not site.contains(p) or any(g.intersects(p) for g in builds) or p.intersects(water)):
  raise ValueError(('Invalid or overlapping building',name,x,y,p.bounds))
 m=Mesh()
 if name in profiles:
  f=profiles[name][2];H=elevation(m,p,name)
 else:H=building(m,p,f,style,step=3.25 if style=='res' else 3.69,roof=hip)
 if hip:m.hip(x,y,w,d,H,H+2.65,'bd6742',.58,a)
 if name in west_sites:
  p,f,m=west_model(name,p)
  assert site.contains(p) and not p.intersects(water) and not any(g.intersection(p).area>.001 for g in builds)
  x,y=p.centroid.coords[0]
 builds.append(p)
 nameForSign=signs[name]['title'] if name in signs and name!=CARD else name
 n=nameForSign if name in signs else name+' · '+str(len(builds))
 mapped=name=='心理学院'
 push(m,n,'04 公开轮廓建筑' if mapped else '05 补建体量',kind='building',source='osm' if mapped else 'approx',osm=167194972 if mapped else None,label=nameForSign,floors=f,**mount(m,p,name))
 inventory.append(['',name,x,y,f,False])
for j,y in enumerate([91,118,144,174,200,277,305]):
 extra({3:'西区第一学生宿舍',6:'西区第三学生宿舍'}.get(j,'西区宿舍'),47,y,47,13,6,hip=j%3==0)
for y,key in [(123,WEST5),(148,PARCEL),(278,WEST4N),(305,WEST4)]:
 extra(key,118,y,51,12,6)
extra('西区宿舍',109,44,45,12,6)
extra(ART,45,475,36,38,6,style='class')
extra('美术学院南楼',48,506,31,19,4,style='class')
extra(GRAD,102,503,44,32,5,style='class')
extra('图书馆北座',196,362,46,42,5,style='class')
extra('附小北楼',934,162,53,16,4,style='class')
extra('附小西北楼',889,180,30,10,3,style='class')
extra(PSY,344,577,59,36,6,style='class')
extra(LIFE,107,649,66,56,6,style='class')
for j,y in enumerate([119,146,178,213,250,281]):
 for k,(x,w) in enumerate([(617,59),(691,56),(763,47),(819,42)]):
  if j<2 and k==0:continue
  extra('中区教工宿舍',x,y,w-j%3*4,12+(k%2)*2,6+(k+j)%2,hip=j%4==1)
extra(KIDS,942,104,65,40,3,style='class')
extra('附属幼儿园西楼',882,117,30,16,3,style='class',hip=True)
extra('校医院',932,407,38,35,4,style='class')
for y in [293,323,348]:
 for x,w in [(1081,54),(1147,40),(1204,45)]:
  extra('南区教工宿舍',x,y,w,13,6,hip=y==348)
extra(CARD,638,455,62,36,7)
extra('东十宿舍',710,447,48,36,7)
extra('东十一宿舍',640,514,62,14,7)
extra(QIN,791,440,80,39,6,style='class')
extra('南区学生公寓',779,684,68,14,6)
extra('国防生公寓',779,710,66,14,6)
extra(AUD,775,746,67,26,3,style='brick')
extra('继续教育学院',779,788,64,20,5,style='class')
extra('东区学生公寓',872,697,49,24,7)
extra('东区学生公寓',919,751,35,16,7)
extra('环境教育中心',865,755,40,14,4,style='class')
extra('华师高教新村',981,688,44,15,6,-.5)
extra('附小西侧楼群',876,220,27,33,4,style='class')
extra('附小西侧楼群',876,269,27,38,4,style='class')
extra('菜鸟驿站北楼',557,756,60,20,3,style='class')
extra('东十六宿舍',451,585,85,14,6)
extra('创新创业课程开发与研究中心',453,546,73,15,4,style='class')
print(len(inventory),'building records plus library and entrances')
# Forecourt planters and the primary approach
m=Mesh()
for s in [-1,1]:
 for y,length in axis_beds:
  x=186+s*25
  for j in range(5):
   m.shaft(x+1.6*s,y-5.5+j*2.75,1.22,.4,1.23,'4f8946',7,.92)
  for z in [y-5,y+5]:
   m.cube(x-3.8*s,z,.86,3.45,.37,.6,'985931')
   m.cube(x-3.5*s,z,.12,3.56,.56,1.18,'a46546')
   for v in [-1,1]:m.cube(x-3.8*s,z+v*1.35,.38,.28,.07,.4,'536361')
 for y in [623,641,666,679,702]:
  x=186+15*s
  m.shaft(x,y,.24,0,.83,'374c51')
  m.shaft(x,y,.098,.83,5.27,'30474e')
  m.shaft(x,y,.46,5.25,5.91,'fff6d9',8,.34)
  m.shaft(x,y,.52,5.9,6.21,'42565b',8,0)
for s in [-1,1]:
 for j in range(6):
  x=186+s*(5.5+.54*j)
  y=651.4+1.4*math.sin(.6*j)
  m.shaft(x,y,.11,1.06,1.97+.77*math.cos(.84*j),'9fd5dc',6,.06)
push(m,'正门中轴 · 灯具和绿化带','03 道路与广场')
