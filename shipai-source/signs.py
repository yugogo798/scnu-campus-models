# Building plates in local metres. Pointers choose a real edge, never a floating map pin.
courts=json.load(open('courts.json'))
def courtyard(i):return Polygon(courts[str(i)])
clearances=[]
SCHOOLS='学院'
def spec(name,target,cat='校园',aliases='',schools='',note='',style='blue',dist=19):
 return dict(title=name,target=target,category=cat,aliases=aliases.split(),departments=schools.split(),note=note,style=style,range=dist)
def college(name,target,aliases='',note='',style='blue',dist=19):
 return spec(name,target,SCHOOLS,aliases,name,note,style,dist)
signs={
 167194978:college('教育科学学院',(263,378),'教科院 教科楼 教育学院','教育科学学院院楼'),
 '美术学院':college('美术学院',(68,475),'美院 美术楼 美术学院楼','紫荆西路，马克思主义学院对面。按校方路线图估算。','clay',16),
 167194969:spec('文科楼',(119,341),SCHOOLS,'文楼 外文学院 外文 外院 外语学院 外语 历院 历史学院 哲社 哲社学院 哲学学院','外国语言文化学院 历史文化学院 哲学与社会发展学院','三院共用楼名，分牌用于导览。','stone',21),
 167194968:college('数学科学学院',(346,617),'数科院 数学楼 数学学院 数院 数科','教学科研楼，毗邻青松西路。',dist=13.1),
 167194966:college('生命科学学院',(268,620),'生科院 生科楼 生物学院 生命科学 生科','青松西路南侧。','jade'),
 301010895:college('地理科学学院',(445,730),'地科 地科院 地理楼 地理学院','地理楼，靠近正门东侧。','blue',16),
 427363443:college('教育信息技术学院',(565,653),'教信院 教信 教信楼 教育技术学院 电教楼','教育信息技术学院院楼。'),
 161293269:college('计算机学院',(327,514),'计科 计院 计算机楼 计算机学院楼 计科院','采用公开地图的内院与外轮廓。'),
 '心理学院':college('心理学院',(344,595),'心理楼 心院 心理学系 心理学 心理学院楼','按公开地图的双天井轮廓补建。','blue',13.1),
 1372280745:college('马克思主义学院',(55,432),'马院 马克思学院 桃李园 原桃李园 顺德厅','原桃李园，紫荆西路美术学院对面。','clay',17),
 278026419:spec('田家炳教育书院',(538,303),SCHOOLS,'田家炳楼 田家炳书院 国文学院 国文院 国际文化学院楼','国际文化学院','田家炳教育书院楼内设国际文化学院。','stone'),
 '继续教育学院':college('继续教育学院',(744.5,764),'继教院 继续教育学院办公楼','南区，按校园示意图估算。','blue',16),
 166827821:spec('第一课室大楼',(190,600.48),'教学','一课 一教 第一教学楼 一课南座 第一课室 一课西座',style='custom',dist=18),
 '第二课室大楼':spec('第二课室大楼',(111,490.5),'教学','二课 二教 第二教学楼',style='stone',dist=17),
 1472219290:spec('第三课室大楼',(555,710),'教学','三课 三教 第三教学楼',style='stone'),
 167194988:spec('行政大楼',(332,376.6),'教学','行政楼 办公楼 校行政楼 本科生院',style='custom',dist=23),
 '图书馆':spec('图书馆',(187,443.6),'教学','校图书馆 石牌图书馆 总馆',style='existing',dist=38),
 167194977:spec('校史文博馆',(462,616),'教学','校史馆 博物馆 文博馆 教师教学技能实训中心 实训中心','', '按文博馆地图点位在北面设牌，另一面保留底图的实训中心标识。','stone',20),
 1472219320:spec('未来科技研究院',(788,584),'教学','未来院',style='blue',dist=16),
 334895532:spec('电子科技大厦',(300,744),'教学','科技大厦',style='blue',dist=15),
 429447917:spec('兴华楼',(135,719),'教学','兴华',style='stone',dist=16),
 166883166:spec('陶园',(539,453),'生活','陶园饭堂 陶园食堂 陶园餐厅',style='dining'),
 1221344175:spec('雍园',(131,70),'生活','雍园食堂 雍园饭堂 雍园餐厅',style='dining',dist=16),
 '沁园':spec('沁园',(785,418),'生活','沁园食堂 沁园饭堂 沁园餐厅',note='按校园示意图估算。',style='dining',dist=16),
 '校医院':spec('校医院',(934,422),'生活','医院 校医 医疗',note='按校园示意图估算。',style='hospital'),
 167195005:spec('华师粤海酒店',(401,750),'生活','粤海宾馆',style='dark',dist=16),
 328122427:spec('教工俱乐部',(884,437),'生活','教职工俱乐部',style='stone'),
 166880129:spec('手球馆',(410,315),'运动','体育馆',style='sport'),
 166880131:spec('体育教学训练馆',(660,645),'运动','体训馆 体育馆 训练馆',style='sport'),
 1472219325:spec('南区篮（排）球馆',(743,628.7),'运动','篮球馆 排球馆 南区球馆 篮排球馆',style='sport'),
 328122428:spec('星河楼',(184,119),'宿舍','西七 西区第七学生宿舍 西七宿舍 西七栋',note='西区第七学生宿舍。',style='stone',dist=16),
 167195000:spec('西区第二学生宿舍',(121,171.5),'宿舍','西二 西二栋 西二宿舍',style='res',dist=14),
 328122388:spec('西区第六学生宿舍',(48,343),'宿舍','西六 西六栋 西六宿舍',style='res',dist=14),
 167194997:spec('研究生公寓',(825,530),'宿舍','研公 研宿',style='res',dist=15),
 1472219361:spec('研究生公寓A栋',(793,493),'宿舍','研公A栋',style='res',dist=13),
 1304889162:spec('留学生公寓',(527,225),'宿舍','留学生宿舍',style='res',dist=15),
 427363438:spec('东十四宿舍',(714,518),'宿舍','东十四 东14 东十四栋',style='res',dist=13),
 427363439:spec('东十三宿舍',(713,537),'宿舍','东十三 东13 东十三栋',style='res',dist=13),
 427363440:spec('东十二宿舍',(719,585),'宿舍','东十二 东12 东十二栋',style='res',dist=13),
 166887234:spec('东十九宿舍',(650,542),'宿舍','东十九 东19 东十九栋',style='res',dist=13),
 1372630670:spec('明德楼',(995,275),'教学','附小明德楼',note='华师附小区域。',style='stone',dist=14),
 1372630671:spec('行健楼',(990,163),'教学','附小行健楼',note='华师附小区域。',style='stone',dist=14)
}
# Cached native vector outlines, with correct counter cutouts, bevel depth and outward normals.
@lru_cache(None)
def glyph(ch,font):
 path=os.environ.get('SCNU_SIGN_FONT','C:/Windows/Fonts/'+font)
 if not Path(path).is_file():raise RuntimeError('Please set SCNU_SIGN_FONT to a Chinese TrueType font')
 outline=TextPath((0,0),ch,size=100,prop=FontProperties(fname=path))
 g=Polygon()
 for pts in outline.to_polygons():
  g=g.symmetric_difference(Polygon(pts).buffer(0))
 g=sh.simplify(g,.58,preserve_topology=True)
 x0,y0,x1,y1=g.bounds
 def point(x,y):return ((x-(x0+x1)*.5)/100,(y-(y0+y1)*.5)/100)
 faces=[];edges=[]
 for part in polylist(g):
  part=orient(part)
  for tri in sh.constrained_delaunay_triangles(part).geoms:
   ring=orient(tri).exterior
   faces.append([point(x,y) for x,y in list(ring.coords)[:3]])
  for ring in [part.exterior,*part.interiors]:
   q=[point(x,y) for x,y in ring.coords]
   edges.extend(zip(q,q[1:]))
 return faces,edges
def letters(m,txt,x,y,z,height,color,font='msyhbd.ttc',spacing=1.16,depth=.068):
 for i,ch in enumerate(txt):
  if ch.isspace():continue
  front,sides=glyph(ch,font)
  u=x+(i-(len(txt)-1)/2)*height*spacing
  def t(q,v):return (u+q[0]*height,z+q[1]*height,y+v)
  for f in front:m.face([t(q,depth) for q in f],color)
  if depth>.01:
   for a,b in sides:m.face([t(a,0),t(b,0),t(b,depth),t(a,depth)],tone(color,.61))
def project(m,q,x,y,angle):
 c=cos(angle);s=sin(angle)
 base=len(m.p)
 m.p.extend((x+c*u-s*r,h,y+s*u+c*r) for u,h,r in q.p)
 m.i.extend(base+i for i in q.i);m.c.extend(q.c);m.uv.extend(q.uv)
def signPosition(p,target):
 point=Point(target)
 edges=[]
 for g in polylist(p.simplify(.18)):
  pts=list(orient(g).exterior.coords)
  for u,v in zip(pts,pts[1:]):
   l=LineString([u,v])
   if l.length>=10:edges.append((l.distance(point),l))
 d,l=min(edges,key=lambda t:t[0])
 assert d<2.6,(target,d)
 a,b=l.coords
 offset=min(8.7,l.length*.5)
 x,y=l.interpolate(min(l.length-offset,max(offset,l.project(point)))).coords[0]
 return x,y,atan2(a[1]-b[1],a[0]-b[0])
def doorway(m,x,y,a,s):
 q=Mesh();title=s['title'];sty=s['style'];units=s['departments']
 def boxf(u,r,w,d,b,t,color,cap=None):q.cube(u,r,w,d,b,t,color,cap,bottom=True)
 def plate(u,r,z,w,h,back,edge):
  boxf(u,r-.065,w+.093,.116,z-h*.5-.05,z+h*.5+.05,edge)
  boxf(u,r,w,.076,z-h*.5,z+h*.5,back)
 if sty=='existing':return [x,y,22.2,0]
 if sty=='custom':
  h=3.53 if '第一' in title else 7.12
  plate(0,.08,h,12.12,1.08,'eadfc7','796348')
  letters(q,title,0,.125,h,.805,'763929','simkai.ttf',1.54)
  project(m,q,x,y,a)
  return [x,y,h,0]
 colors={'blue':('edece4','14569b','546e79'),'clay':('f6ecdc','9d2922','795439'),
   'jade':('faf4e4','175e52','45675f'),'hospital':('f8fbf8','126556','517f80'),
   'stone':('e7decc','694335','75564a'),'res':('284956','fff3d7','967954'),
   'sport':('224d75','f5f5ea','678898'),'dark':('413634','ffda92','92724c'),
   'dining':('653125','ffd893','a47d4e')}
 bg,ink,rail=colors[sty]
 dorm=sty=='res';dine=sty=='dining'
 crest=sty in ('jade','blue','clay') and s['category']=='学院'
 stacked=len(units)>1
 secondary=title=='田家炳教育书院'
 h=4.45 if not dorm else 3.96
 size=1.27 if dine else 1.03 if len(title)<=5 else .90
 if dorm:size=.68
 w=max(8.15 if dorm else 11.1,(len(title)+1.7)*size*1.19+1.76*crest)
 if stacked:w=16
 if secondary:w=14
 if title=='美术学院':w=11.9
 # Entrance threshold, steps, stone piers, transom and paired door handles
 dw=6.68 if not dorm else 4.8
 # Extend entrance paving to the nearest path. Kerbs and low shrubs frame the approach.
 wpad=dw+3.18
 for j in range(2):
  for i in range(2):q.slab((i-.5)*wpad/2,3.24+j*4.45,wpad/2+.004,4.45,.151,tex(55,'fbf7ec'))
 for side in (-1,1):
  q.slab(side*(wpad/2-.32),5.35,.14,8.35,.155,'786956')
  px=side*(wpad/2+.61)
  boxf(px,1.79,1.43,2.58,.08,.62,'968675','aab293')
  boxf(px,1.79,1.53,2.65,.62,.74,'e5ded2','7a7954')
  for k in range(4):
   q.shaft(px,1.08+.49*k,.64,.69,1.16+.06*(k%2),'45642a',9,.59)
   q.shaft(px,1.08+.49*k,.59,1.16+.06*(k%2),1.43+.06*(k%2),['779c41','619139'][k%2],9,.32)
 for j in range(4):
  boxf(0,1.34+j*.38,dw+1.67+.13*j,2.68,.13,.79-.148*j,'b3a997','ddd8cb')
 for k in [-1,1]:
  boxf(k*(dw/2+.36),.93,.72,1.94,.15,h-.18,tex(3))
  boxf(k*(dw/2+.36),.94,.8,2.08,.21,.89,'746f66')
  boxf(k*(dw/2+.36),1.93,.29,.14,2.16,2.89,rail)
  boxf(k*(dw/2+.36),2.018,.2,.09,2.28,2.82,'fff3d8')
  boxf(k*(dw/2+1.18),1.14,.17,2.51,.23,h-.33,rail)
  boxf(k*(dw/2+1.18),1.4,.41,.46,.22,h-.29,'efebe3')
 boxf(0,.42,dw,.36,.73,h-.33,'1d3846')
 for i in range(6):
  u=dw*((i+.5)/6-.5)
  quad(q,u,.677,dw/6-.045,.83,h-.58,tex(32+i,'b1cbd2'))
  boxf(u+dw/12,.708,.066,.072,.78,h-.52,'8e9fa3')
 for k in [-1,1]:
  boxf(k*.14,.8,.063,.088,1.44,2.39,'f8d791')
 boxf(0,.70,dw,.104,3.03,3.13,'8e9fa3')
 # Canopy, cap, recessed soffit and lettering
 canopy=2.7 if not dorm else 2.3
 t=1.73 if not dorm else 1.32
 if secondary:t=2.32;h=4.89
 boxf(0,canopy/2,w+.24,canopy,h-t/2,h+t/2,'dfdacf','c4bdb3')
 boxf(0,canopy/2,w+.59,canopy+.36,h+t/2,h+t/2+.135,rail)
 boxf(0,canopy/2,w+.37,canopy+.18,h-t/2-.095,h-t/2+.01,rail)
 plate(0,canopy+.063,h,w,t-.05,bg,rail)
 r=canopy+.105
 if crest:
  at=-.5*size*1.19*len(title)-.135
  quad(q,at,r+.018,1.07,h-.599,h+.6,tex(57))
 if stacked:
  letters(q,title,-5.2,r,h,1.09,ink,'simkai.ttf',1.24)
  boxf(-2.58,r+.024,.04,.051,h-.62,h+.62,rail)
  for i,unit in enumerate(units):
   u=[-.84,2.50,5.91][i]
   boxf(u,r+.041,3.18,.069,h-.49,h+.49,'244770')
   letters(q,unit,u,r+.08,h,.347 if i==2 else .37,'f7f8ed',spacing=1.01,depth=.007)
 elif secondary:
  letters(q,title,0,r,h+.36,.91,ink,'simkai.ttf',1.32)
  letters(q,'国际文化学院',0,r,h-.61,.54,'194774',spacing=1.34,depth=.018)
 else:
  letters(q,title,.78 if crest else 0,r,h,size,ink,'simkai.ttf' if sty in ('stone','dining') else 'msyhbd.ttc',1.46 if len(title)<5 else 1.18)
 project(m,q,x,y,a)
 return [x-sin(a)*r,y+cos(a)*r,h,math.degrees(a)]
def mount(m,p,key):
 if key in west_sites and key in signs:return west_door(m,p,key)
 if key in profiles:return streetDoors(m,p,key)
 if key not in signs:return {}
 data=signs[key].copy()
 if data['style'] in ['existing','custom']:
  x,y=data['target'];a=0
 else:x,y,a=signPosition(p,data['target'])
 front=doorway(m,x,y,a,data)
 # Keep the footpath and line of sight free of procedural trees
 end=data['range']+5
 clearances.append(block(x-sin(a)*end/2,y+cos(a)*end/2,16 if key==167194969 else 13,end+2,a))
 data['focus']=[round(v,4) for v in front]
 entrances=[]
 for _,s in linked.get(key,[]):
  x,y,a=signPosition(p,s['target'])
  entrances.append(dict(s,focus=[round(v,4) for v in doorway(m,x,y,a,s)]))
  clearances.append(block(x-sin(a)*9,y+cos(a)*9,14,20,a))
 return {'sign':data,'entrances':entrances}
