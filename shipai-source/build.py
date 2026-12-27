from mesh import *
import random,sys
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
os.chdir(Path(__file__).parent)
out=Path(sys.argv[1] if len(sys.argv)>1 else '../input').resolve()
out.mkdir(exist_ok=True,parents=True)
R=random.Random(1933)
W=World()
data=json.load(open('geometry.json',encoding='utf8'))
site=Polygon(data['site']).buffer(0)
obs={a['id']:a for a in data['objects']}
def get(i):return Polygon(obs[i]['xy']).buffer(0)
def union(polys):
 return sh.union_all(polys,grid_size=.005).buffer(0)
def push(m,n,g,**kw):
 W.put(m,n,g,kw)
def buf(p,r):return p.buffer(r,quad_segs=3)
def write_chars(m,label,x,y,h,width,high,c='ba3429'):
 from matplotlib.path import Path as MPath
 path=os.environ.get('SCNU_FONT','C:/Windows/Fonts/STXINGKA.TTF')
 if '學' in label and Path('C:/Windows/Fonts/simkai.ttf').exists():path='C:/Windows/Fonts/simkai.ttf'
 if not Path(path).exists():return
 text=TextPath((0,0),label,size=100,prop=FontProperties(fname=path))
 bb=text.get_extents();p=Polygon()
 for pts in text.to_polygons():
  p=p.symmetric_difference(Polygon(pts).buffer(0))
 for tri in sh.constrained_delaunay_triangles(p.simplify(.22)).geoms:
  m.face([(x-width/2+(u-bb.xmin)*width/bb.width,h+(v-bb.ymin)*high/bb.height,y) for u,v in list(tri.exterior.coords)[:3]],c)
m=Mesh()
for r,h,k,side,top in [(1.25,-1.35,-.09,'8c8f87','c6c2b9'),(0,-.09,0,'75935e','839f64')]:
 m.prism(buf(site,r),h,k,side,top,cap=h==-1.35)
push(m,'石牌校园边界 · 基座','01 地形')
lake=get(166879557)
isle=oval(660,344,11,7)
water=union([lake-isle,get(166879556),get(166887233)])
m=Mesh()
m.patch(buf(water,2.4),.055,'96b578')
m.patch(buf(water,.84),.108,'d9ccb0')
m.patch(water,.13,'4da8b2')
m.patch(buf(water,-2.4),.145,'3794a7')
m.patch(buf(water,-5.0),.164,'31859e')
for _ in range(120):
 x,y=R.uniform(627,984),R.uniform(320,389)
 if water.contains(Point(x,y)):m.slab(x,y,R.uniform(1.5,5),.15,.21,'89caca',-.16)
push(m,'中心湖与校园水系','02 水岸景观')
roadlines=[];walks=[];plazas=[]
for i,o in obs.items():
 t=o['tag'];hw=t.get('highway')
 if not hw or i==328122431:continue
 if hw in ['footway','path','steps','pedestrian']:
  if t.get('area')=='yes':plazas.append(get(i))
  else:walks.append(pathline(o['xy'],2.5))
 if hw in ['service','residential','unclassified']:
  w=10 if hw=='unclassified' else 4 if hw=='residential' else 6.4
  roadlines.append((LineString(o['xy']),w))
for ps in [[(188,705),(187,613)],[(187,528),(187,512),(173,500),(173,481),(187,466),(187,454)],[(187,512),(201,500),(201,481),(187,466)],[(157,327),(157,113),(156,62)],[(216,123),(216,318)],[(81,261),(216,261)],[(81,213),(156,213)],[(17,329),(19,80)],[(580,314),(574,201)],[(577,196),(849,195)],[(655,310),(656,109)],[(579,232),(847,231)],[(849,267),(847,193),(1029,192)],[(1039,308),(1275,308)],[(1044,364),(1232,363)],[(1120,276),(1120,367)],[(1174,274),(1174,370)],[(607,703),(607,666),(691,660),(730,667),(731,837)],[(733,741),(824,742),(850,711)],[(835,618),(821,742),(793,822)],[(599,668),(544,667),(518,673),(516,775)],[(603,529),(738,527)],[(680,429),(683,594)],[(749,501),(827,500)],[(224,453),(224,526)],[(120,611),(119,686)],[(501,437),(506,318)],[(515,737),(331,735)],[(234,328),(234,316),(340,315)]]:
 roadlines.append((LineString(ps),4.6 if ps[0][0]!=188 else 8))
roadlines=[(l,w) for l,w in roadlines if l.coords[0]!=(501.,437.)]
for ps in [[(842,726),(912,725),(947,740),(991,719),(1033,776)],[(1038,771),(1013,729),(1076,663),(1053,592)],[(921,725),(926,702),(959,675),(990,634)],[(1103,377),(1223,381)],[(1281,273),(1311,273)],[(552,598),(553,548)]]:
 roadlines.append((LineString(ps),5.3))
# Resolve narrow lanes as connected polylines before applying any visual road mask.
# A footprint intersecting the centreline is a model error, not a reason to crop the road.
def relink(idx,points,w=None):
 roadlines[idx]=(LineString(points),w or roadlines[idx][1])
relink(8,[(604.18,596.96),(603,654),(602.59,661.08),(602.17,790.41),(599,806),(599,821),(601,845)],3.7)
relink(35,[(294.8,453),(292.9,465),(292.8,487),(295.73,527.33),(297,611.6)])
relink(55,[(517,773),(513,784),(527,787),(562,786),(602,789)],5)
relink(61,[(389,609),(432,605.5),(517,601),(604,597)])
relink(63,[(481,700),(493,719),(493.7,732.25)],4.6)
relink(66,[(389,609),(373,609.05),(332,609.05),(297,611.6),(223,611.8),(187,613),(108,612.5),(71,612)])
relink(70,[(394.67,448.19),(441.43,444.21),(499.96,439.23),(589.81,431.58),(733,418),(750,414),(828,407.75),(840,397)])
relink(71,[(388.26,526),(295.73,524.6),(187,523.4),(71,523.8)])
relink(72,[(188,705),(187,672),(174,662),(173,650),(176,640),(187,631),(187,613)],4.8)
relink(75,[(157,327),(157,266),(140,260),(140,222),(157,214),(157,113),(156,62)],3.8)
relink(84,[(849,267),(847,191),(1029,191)])
relink(90,[(733,741),(824,742),(848,718),(844,710)])
relink(91,[(835,618),(821,742),(816,778),(815,802),(793,822)])
relink(98,[(515,733.05),(488,733.05),(464,734.7),(391,734.7),(390,701.38)],3.45)
relink(101,[(1038,771),(1006,728),(1055,666),(1076,663),(1053,592)])
relink(105,[(552,601),(553,589),(586,587),(586,548),(516,548)])
roadlines.append((LineString([(602.17,790.41),(605,806),(605,821),(601,845)]),3.7))
roadlines.append((LineString([(187,672),(198.6,662),(199,651),(198,643),(187,631)]),4.6))
# Shift junctions together, preserving connectivity across the narrow residential grid.
for i in [28,*range(38,55)]:
 coords=[]
 for x,y in roadlines[i][0].coords:
  if 1028<x<1033 and y<160:x-=2.4
  if 1072<x<1075 and y<144:x=1075.1
  if 1123<x<1127 and 45<y<143:x=1122.9
  if 1170<x<1173 and 48<y<144:x=1170.56
  if 1223<x<1228 and 71<y<77:x+=1.8
  if 1092<x<1095 and 189<y<192:x=1094.51
  if 118<y<121:y=118.34
  if 96<y<99:y=96
  if 141<y<143:y=140.3
  if 1140<x<1243 and 261<y<269:y=270
  coords.append((x,y))
 relink(i,coords,8.4 if i==28 else 2.65)
relink(50,[(1033.21,190.73),(1094.51,190.45),(1092.72,207.84),(1089.73,214.86),(1085.55,242.21),(1081.11,271.24)],2.85)
# The paths follow gaps between actual blocks. Keep the central axis open.
# Clearance for the handball steps, west porches, hotel and side entrances.
relink(3,[(365.17,453.13),(342,451.85),(301,451.85),(268,453.38),(78.29,453.98)])
relink(17,[(342.24,329.54),(340.85,292),(340.85,267),(348,260),(370.47,259.48)])
relink(18,[(376.54,389.7),(164.62,389.19),(135,390.55),(104,390.55),(78.39,388.98)])
relink(21,[(332.73,702.2),(333.19,752.81),(337.82,765),(346,771),(362,776),*list(roadlines[21][0].coords)[6:]])
relink(36,[(78.29,453.98),(79.3,432),(78.39,388.98),(78.48,329.84)])
relink(37,[(129,454),(129,389)])
relink(31,[(742,416),(743,467),(745,520),(748,562),(752,596)],5.6)
relink(90,[(731,724),(815,724),(842,708)],4)
relink(91,[(835,618),(821,742),(821,799),(793,822)])
relink(97,[(732,770),(821,770)],3.6)
relink(100,[(823,726),(912,725),(947,740),(991,719),(1006,728)],4.6)
relink(101,[(1006,728),(1055,666),(1076,663),(1053,592)],5.3)
roadlines.append((LineString([(947,740),(945,774),(941,795),(945,813),(949,834)]),4.6))
roadlines.extend([(LineString(ps),3.8) for ps in [
 [(388,528),(442,525),(508,521)],[(389,569),(451,567),(514,564)],
 [(791,310),(792,195),(792,96)],[(655,163),(849,163)],
 [(746.5,553),(753,550.5),(829,550.5)],[(742,470),(825,468),(844,467)]
]])
parking=box(405,462,488,510)
plazas.append(parking)
roadlines.append((LineString([(388,491),(416,491),(416,471),(478,471),(478,500),(416,500),(416,491)]),3.8))
roads=union([buf(l,w/2) for l,w in roadlines]).intersection(site)
for a in [[(616,369),(623,384),(662,398),(695,404),(715,386),(731,382),(775,379),(832,390)],[(599,428),(598,381),(615,321)],[(377,463),(379,604)],[(82,455),(74,527)],[(159,328),(159,389),(189,389),(189,393)],[(384,364),(485,354),(527,367),(597,364)],[(482,395),(456,432)],[(494,411),(568,399),(602,411)],[(863,639),(884,681),(937,653),(871,643),(935,689)],[(912,440),(925,465),(897,492),(948,519)]]:
 walks.append(pathline(a,3))
builds=[];rows=[];forbidden=[block(733,354,17,54),block(189,726,63,19),block(646,346,46,17),block(842,343,12,75)]
walks.extend([pathline(a,3) for a in [[(598,381),(607,353),(622,353)],[(730,332),(690,317),(614,319)],[(759,375),(826,353),(844,350)],[(836,392),(907,378)],[(401,352),(496,346),(571,323)],[(494,354),(494,316)],[(526,376),(571,356)],[(471,407),(454,448)],[(450,389),(450,435)],[(86,433),(127,432),(137,411)],[(120,431),(132,451)],[(185,442),(186,454)],[(327,405),(251,409),(241,447)],[(292,408),(293,389)],[(952,469),(934,455),(934,430),(996,427),(1037,421),(1036,393)],[(85,688),(108,687),(108,681)],[(394,476),(412,476),(414,467),(448,456)],[(1276,274),(1250,240),(1242,180),(1233,139)],[(643,730),(606,730)],[(534,348),(577,425)],[(801,642),(769,641)]]])
walks.extend(pathline(a,2.3) for a in [
 [(174,525),(161,485),(173,454)],[(199,525),(214,480),(192,454)],
 [(161,485),(186,491),(214,480)],[(187,525),(187,501)],
 [(510,556),(562,580),(599,570)],[(517,576),(543,563),(580,561),(600,569)]
])
plazas+=[block(186,653,64,110),block(194,601,115,15),block(187,491,47,55),block(330,380,61,17),oval(493,384,31,30),block(188,721,73,16),block(550,733,81,14)]
plaza=union(plazas).intersection(site)
park=union([get(i) for i in [166879825,1472219315,1472219299] ]+[block(327,417,90,47)])
m=Mesh()
m.patch(park-water,.025,'79b471')
m.patch(plaza-water,.067,'dfd4bd')
life_crossing=652
axis_beds=[(625,15.4),(641,14),(665,16),(682,15)]
for x in [161,211]:
 for y,length in axis_beds:
  m.prism(block(x,y,8,length),.082,.43,'e9e3ce','679d58')
  if y!=682:rows.append((x,y))
for i in [167195006,1472219311,1472219337]:
 p=get(i);m.patch(p,.081,'b3b2a7');forbidden.append(p)
for i in [1472219299,1472219315]:
 p=get(i)
 for j in range(11):
  x1,y1,x2,y2=p.bounds
  m.patch(block(x1+(x2-x1)*(j+.5)/11,(y1+y2)/2,(x2-x1)/14,y2-y1).intersection(p)-water,.049,'77a956')
push(m,'文化广场 · 林园 · 石铺广场','03 道路与广场')
def streetmesh():
 m=Mesh()
 # Maintain a clear apron around facade projections, avoid roads across buildings.
 masked=union([buf(b,.18) for b in builds])
 space=site-masked-buf(water,.1)
 used=roads.intersection(space)
 paths=union(walks).intersection(space)
 m.patch(parking,.15,'a7a9a4')
 for x in range(421,476,3):
  for z in (480,492):m.slab(x,z,.12,5,.199,'fff8e6')
 m.patch(paths,.104,'e4d9c0')
 m.patch(buf(roads,1.5).intersection(space),.16,'e2dcca')
 m.patch(used,.196,'939da0')
 for l,w in roadlines:
  if w<6 or l.length>1400:continue
  for k in np.arange(4,l.length-2,8):
   q=l.interpolate(k);s=l.interpolate(k+2.9)
   if 172<q.x<200 and 611<q.y<684:continue
   if space.contains(q) and space.contains(s):m.stroke([(q.x,q.y),(s.x,s.y)],.17,.232,'f7ecd2')
 for x,y,a in [(62,330,0),(94,330,0),(145,330,0),(247,330,0),(328,330,0),(399,326,-.08),(563,316,-.03),(715,311,-.03),(833,310,0),(1045,273,0),(187,626,pi/2),(187,680,pi/2),(270,453,0),(200,613,0),(126,613,0),(313,613,0),(610,597,0)]:
  for j in range(-4,5):m.slab(x-j*sin(a)*.7,y+j*cos(a)*.7,3.4,.37,.255,'fff9e8',a)
 for d in [0,1]:
  for x in range(40,850,25):
   y=(330 if x<374 else (328-(x-374)*.085 if x<491 else max(310,318-(x-491)*.03))) + (-6 if d else 6)
   if not space.contains(Point(x,y)) or roads.distance(Point(x,y))<.62 or any(v.contains(Point(x,y)) for v in clearances):continue
   m.shaft(x,y,.13,.15,5.45,'426065',6)
   m.shaft(x,y,.48,5.45,5.93,'ffebba',6,.32)
 push(m,'玉兰路 · 紫荆路 · 青松路 · 林荫道','03 道路与广场')
 forbidden.extend([buf(used,1.6),buf(paths,.45),plaza,water])
# Raised footbridge, curving approach and zig-zag path
m=Mesh()
for j in range(32):
 y=335+1.25*j; v=pi*j/32; vv=v+pi/32;h=.24+2.4*sin(v);h2=.24+2.4*sin(vv)
 m.face([(728,h,y),(728,h2,y+1.25),(738,h2,y+1.25),(738,h,y)],'efe5d3')
 for x in [728,738]:
  m.face([(x,h-.65,y),(x,h,y),(x,h2,y+1.25),(x,h2-.65,y+1.25)],'c4bda6')
  m.cube(x,y,.32,.32,h,h+1.1,'fbf4dc')
  m.cube(x,y+.625,.32,1.26,h+.65,h+.92,'f3ecd4')
for y in [339,371]:m.cube(733,y,10,2,0,1,'d3cab1')
zz=[(622,353),(636,353),(636,346),(646,346),(646,340),(658,340)]
m.prism(pathline(zz,2.6),.22,.86,'ab9980','f3e3c7')
for a,b in zip(zz,zz[1:]):
 ax,ay=a;bx,by=b
 L=hypot(bx-ax,by-ay)
 for s in [-1,1]:
  dx=1.12*(ay-by)*s/L;dy=1.12*(bx-ax)*s/L
  m.cube((ax+bx)/2+dx,(ay+by)/2+dy,L,.17,1.58,1.76,'e2d3b0',a=atan2(by-ay,bx-ax))
  for j in range(0,int(L),2):
   m.shaft(ax+dx+(bx-ax)*j/L,ay+dy+(by-ay)*j/L,.118,.86,1.68,'f3e7d0',6)
for x,y in zz:m.shaft(x,y,.38,.1,1.15,'ece4d6')
push(m,'中心湖 · 白桥与曲廊','02 水岸景观')
m=Mesh()
for j in range(6):
 r=23-j*1.5
 m.patch(oval(495,384,r,r,60),.22+j*.026,('d9b58e','f7e7c9')[j%2])
for j in range(4):
 g=pathline(arc(495,384,19+j*1.7,.17,pi-.17),1.66)
 m.prism(g,.22,.58+j*.46,'b58e71','efd8b2')
m.cube(495,375,25,8,.24,1.1,'d7bb9b','f8e9d2')
push(m,'文化广场 · 露天剧场','03 道路与广场')
m=Mesh()
m.shaft(186,652,10,.1,.93,'394749',64)
m.shaft(186,652,9.33,.93,.97,'617c76',64)
m.shaft(186,652,5,.95,1.74,'32474c',32)
m.cube(186,652,11,1.4,1.7,3.9,(48,'a7c1b3'))
write_chars(m,'华南师范大学',186,652.73,2.08,9.2,1.42)
push(m,'一课前广场 · 水景校名石','02 水岸景观')
for module in ['detail.py','signs.py','street.py','layout.py','forecourt.py','architecture.py','art.py','gardens.py','grounds.py']:
 exec(compile(Path(module).read_text(encoding='utf-8'),module,'exec'))
