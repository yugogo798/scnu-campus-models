"""Photo-guided exteriors. Targets are in the original east/south metre grid.
The same GLB node owns all doors, including the ones on perpendicular faces."""
CS,GEO,HOTEL,LIFE,MATH,LAB,IT=161293269,301010895,167195005,167194966,167194968,167194977,427363443
HANDBALL,SPORT,GYM,COURT,LED=166880129,166881415,166880131,1472219325,1472219324
TIAN,MARX,TAO,EXAM,APT,BIZ=278026419,1372280745,166883166,348684704,348684709,1472219293
QIN,PSY,ART,NET,KIDS,CARD,TOUR='沁园','心理学院','美术学院','实验大楼','华南师大附属幼儿园','东区宿舍 · 一卡通服务大厅','旅游管理学院'
# label, street side, storeys, wall material
profiles={
 CS:('计算机学院',(316,460),7,'edf0ef'),GEO:('地理科学学院',(447,717),6,'f2f2ee'),
 HOTEL:('华师粤海酒店',(401,749.6),12,'93a1ab'),LIFE:('生命科学学院',(268,620),6,'cd8b7d'),
 MATH:('数学科学学院',(346,678),5,'ebeae6'),LAB:('校史文博馆',(478,616),3,'edece2'),
 IT:('教育信息技术学院',(565,653),5,'ededeb'),TAO:('陶园',(539,453),5,'efebd4'),
 SPORT:('体育科学学院',(458,308),4,'eef2f1'),GYM:('体育教学训练馆',(662,645),4,'295da6'),
 HANDBALL:('手球馆',(410,308.8),5,'c67567'),COURT:('南区篮（排）球馆',(743,629),3,'cfab83'),
 LED:('广州市LED工业研究开发基地',(793,631),4,'eeeae4'),TIAN:('田家炳教育书院',(538,303),6,'dca396'),
 MARX:('马克思主义学院',(55,432),4,'b67561'),QIN:(QIN,(785,422),6,'eee9e2'),
 ART:(ART,(63,475),6,'b77965'),PSY:(PSY,(344,595),7,'ecedec'),
 NET:('生物光子学研究院',(438,581),6,'e6e9e7'),TOUR:(TOUR,(260,694),3,'c5bbae'),
 CARD:('校园一卡通服务大厅',(618,437),7,'f2eadc'),KIDS:(KIDS,(895,172),3,'f4d587'),
 EXAM:('广东省教育考试院',(359,765),10,'999ea0'),APT:('汉普敦公寓',(358,717),8,'686968'),
 BIZ:('产业大楼',(491,739),5,'e5d7bc')
}
categories={HOTEL:'生活',TAO:'生活',QIN:'生活',CARD:'生活',KIDS:'生活',APT:'生活',EXAM:'教学',BIZ:'教学',LED:'教学',LAB:'教学',HANDBALL:'运动',COURT:'运动',GYM:'运动'}
english={CS:'School of Computer',GEO:'School of Geography',LIFE:'School of Life Science',PSY:'School of Psychology',MATH:'School of Mathematics',IT:'School of Information Technology',TOUR:'School of Tourism Management',NET:'COLLEGE OF BIOPHOTONICS',CARD:'Campus Ecard Service Center','net':'Network Center','opt':'School for Information and Optoelectronic Science and Engineering'}
for key,(title,target,f,col) in profiles.items():
 if key not in signs:
  cat=categories.get(key,'学院')
  signs[key]=spec(title,target,cat,schools=title if cat=='学院' else '',note='按街景特征补建，位置与高度为示意。')
 signs[key].update(target=target,title=title)
signs[HOTEL]['range']=31
signs[HOTEL]['aliases']+=['粤海酒店','华师大厦酒店','GDH']
signs[NET]['aliases']+=['激光生命科学','激光大楼','实验大楼']
signs[BIZ]['aliases']+=['科技开发总公司']
signs[LAB].update(aliases=['校史馆','文博馆'],note='北面文博馆与网络教育学院，南面三个实训和实验教学入口。')
signs[CS].update(note='计算机学院正门朝北。南面为信息光电子科技学院，西侧设计算机学院侧门。')
signs[167194988]['aliases'].append('行政中心')
# An entrance can be a different destination without being a different building.
linked={
 CS:[('opt',college('信息光电子科技学院',(327,514),'光电学院 信息光电 计算机学院背面')),('side',spec('计算机学院侧门',(300,476),'教学','计算机侧门'))],
 LAB:[('training',spec('教师教育教学技能实训中心',(447,678),'教学','教师教学技能实训中心 实训中心')),
 ('physics',spec('物理与电信工程学院',(466,678),'学院','物理学科基础课实验教学示范中心 物电 物理学院','物理与电信工程学院')),
 ('engineering',spec('广东高校计算机网络与信息系统工程技术研究中心',(485,678),'教学','网络工程技术研究中心')),
 ('online',college('网络教育学院',(445,616),'网院'))],
 NET:[('net',spec('网络中心',(425,570),'教学','网络信息中心'))],
 LED:[('led',spec('光电子材料与技术研究院',(804,631),'教学','光电材料'))],
 CARD:[('bank',spec('中国建设银行',(648,437),'生活','建行 建设银行'))],
 BIZ:[('book',spec('华师书吧',(480,761),'生活','书吧 书店'))],
}
ice='f7f6f0';ink='173d70';gold='ffcf69';silver='c7cdd0';charcoal='243039'
def vertical(q,text,x,r,h,size,c):
 for i,ch in enumerate(text):letters(q,ch,x,r,h-i*size*1.27,size,c,'simkai.ttf',depth=.035)
def disc(q,x,r,z,rad,c):
 for j in range(16):
  a=j*pi/8;b=a+pi/8
  q.face([(x,z,r),(x+rad*cos(a),z+rad*sin(a),r),(x+rad*cos(b),z+rad*sin(b),r)],c)
def archrim(q,x,r,z,rad,t,c):
 for j in range(24):
  pts=[(x+b*cos(a),z+b*sin(a),r) for a,b in [(j*pi/24,rad),(j*pi/24,rad+t),((j+1)*pi/24,rad+t),((j+1)*pi/24,rad)]]
  q.face(pts,c);q.face([pts[0],pts[3],(pts[3][0],pts[3][1],r-.45),(pts[0][0],pts[0][1],r-.45)],tone(c,.69))
def drum(q,x,r,w,h,k,c='478dc3',n=18,depth=1):
 pts=arc(x,r,w,0,pi,n)
 for i,(a,b) in enumerate(zip(pts,pts[1:])):
  a=(a[0],r+(a[1]-r)*depth);b=(b[0],r+(b[1]-r)*depth)
  q.wall(a,b,h,k,tone(c,.86+.14*sin(pi*i/n)) if isinstance(c,str) else c)
  q.shaft(*a,.044,h,k,'566878',5)
  q.face([(x,k,r),flat(b,k),flat(a,k)],silver)
def elevation(m,p,master):
 key=master
 title,target,f,col=profiles[key]
 p=p.simplify(.18);step=3.68 if key not in (HANDBALL,GYM,COURT) else 4.16
 H=f*step
 m.prism(p,.02,H,col,'b7b7b2',True)
 m.prism(buf(p,.25),H,H+.36,ice,'bfc5c3')
 m.prism(p-buf(p,-.29),H+.36,H+.88,'c9c7c0',ice)
 for g in polylist(p):
  shape=orient(g)
  for ring in [shape.exterior,*shape.interiors]:
   for a,b in zip(ring.coords,list(ring.coords)[1:]):
    w=hypot(b[0]-a[0],b[1]-a[1])
    if w<2.5:continue
    angle=atan2(a[1]-b[1],a[0]-b[0]);x=(a[0]+b[0])/2;y=(a[1]+b[1])/2
    key=wing_style(master,x,y)
    faceTarget=(352,617) if key==NET else (267,680) if key==TOUR else target
    q=Mesh();front=LineString([a,b]).distance(Point(faceTarget))<2.6
    north=cos(angle)<-.8;south=cos(angle)>.8
    csback=key==CS and south
    continuous=key in (CS,HOTEL,EXAM,NET,CARD,ART,HANDBALL)
    n=max(1,round((w-.7)/(4.05 if key!=QIN else 3.64)))
    bay=(w-.7)/n
    for j in range(f):
     h=j*step
     if key==COURT and (south or north):
      quad(q,0,.045,w,h+.02,h+.057,'a48a70');continue
     if key==HANDBALL and front and j in [3,4]:continue
     if key in (CS,IT,GEO,SPORT,MATH) and not csback:quad(q,0,.031,w,h+.02,h+.49,'c5dce6')
     if key in (HOTEL,EXAM) and j<2:quad(q,0,.034,w,h,h+step,'c7b49e')
     if key==HANDBALL and front and j>0:quad(q,0,.063,w,h,h+step,'393636')
     for i in range(n):
      u=bay*(i+.5-n/2)
      size=bay*(.993 if continuous else .66 if key in [TAO,SPORT] else .803)
      lo,hi=h+.94,h+step-.61
      if key==HANDBALL and front and j>0:lo=h+.02;hi=h+step-.02
      if key==GYM and front and abs(u)<8:size*=.73;lo=h+1.81;hi=h+2.61
      if key==QIN and j>=2:
       quad(q,u,.056,bay,h+.09,h+3.64,'a26f61')
       if i%5==1:
        quad(q,u,.073,bay-.42,lo,hi,'676862')
        for k in range(5):q.cube(u,.28,bay-.16,.54,lo+k*.42,lo+.15+k*.42,ice)
        continue
      if key==TOUR:quad(q,u,.057,bay,h+.12,h+.93,'cc9e50')
      if csback:quad(q,u,.057,bay,h+.89,h+3.13,'983d54')
      tint='726763' if key==CS else '9cc8e3' if key in [HOTEL,EXAM,GEO] else '916f65' if key==HANDBALL else 'd7dcdc'
      if csback:size-=.27
      quad(q,u,.105,size,lo,hi,tex((32 if continuous else 8)+(i+3*j)%8,tint))
      if continuous or key in (GEO,MATH,TOUR,LAB):
       for k in range(1,4 if not continuous else 3):
        quad(q,u+size*(k/(4 if not continuous else 3)-.5),.124,.05,lo,hi,'424347' if continuous else silver)
      if key in (CS,HOTEL,LIFE,ART,TIAN,EXAM,MATH,PSY):
       q.cube(u,.28,bay-.02,.53,lo-.15,lo,'ccd4d6' if key==HOTEL else ice,bottom=True)
      if (key in (MATH,LIFE,PSY,TOUR,LAB,SPORT) or csback) and j>0 and (3*i+2*j)%5<3 and w>13:
       v=u+.31
       q.cube(v,.34,.89,.58,lo-.74,lo-.16,'d9d7c9',ice,bottom=True)
       disc(q,v+.09,.638,lo-.45,.233,'777674')
       disc(q,v+.09,.641,lo-.45,.064,'bbb8b1')
       quad(q,v-.31,.64,.14,lo-.32,lo-.26,'3b6b97')
     if key in (HOTEL,CS,CARD,NET,EXAM):
      wide=key in (CARD,NET)
      q.cube(0,.52 if wide else .39,w,1.03 if wide else .78,h+.03,h+(.99 if wide else .26),col if key!=HOTEL or j>1 else 'beaf9d',ice,bottom=True)
      if wide:q.cube(0,.97,w,.064,h+1.08,h+1.17,'676660')
     if key==GYM and front:
      for side in [-1,1]:
       q.cube(side*w*.305,.29,w*.337,.54,h,h+step,'484c51')
       for k in range(12):q.cube(side*w*.305,.65,w*.34,.38,h+k*step/12,h+.083+k*step/12,silver)
       q.cube(side*9.21,.58,1.89,.17,h,h+step,'ddab53')
    if key in (GEO,LIFE,TIAN,QIN,TOUR,LAB,BIZ,COURT,GYM) and w>7:
     for i in range(n+1):
      u=(i-n/2)*bay
      if key==COURT and i%3:continue
      shade={LIFE:'e9b9a6',TOUR:'b9ad9b',COURT:'ad835b',BIZ:'336c8c'}.get(key,ice)
      q.cube(u,.34,1.14 if key==LIFE else .53 if key in (QIN,TIAN) else .28,.68,0,H,shade)
    if key==HANDBALL and front:
     q.cube(0,.55,w,1.13,12.25,H,'e5826a',bottom=True)
     for side in [-1,1]:q.cube(side*.45*w,.74,w*.1,1.24,12.26,H,ice)
     panels(q,0,1.137,w*.8,14.56,16.21,tex(34,'665455'),16)
     for i in range(-12,13):q.cube(i*1.27,1.31,.145,.43,14.09,16.86,ice)
     q.cube(0,1.67,w,3.38,3.64,4.23,'c27164',bottom=True)
     for s in [-1,1]:stairs(q,s*w*.358,3.32,5.43,4.23,22,.255,False)
    if key==HOTEL and front:
     q.cube(0,.54,w,1.1,H-1.6,H+1.6,'91a0ac')
     letters(q,'GDH',-13,1.14,H,2.35,gold,spacing=.86)
     letters(q,title,3.5,1.14,H,2.25,gold,spacing=1.44)
     q.cube(w*.445,.44,w*.105,.95,7.25,H-1.59,'a1b1bf')
     q.cube(0,1,w+.38,2.04,7.04,7.66,'bdb3a7',bottom=True)
    if key==HOTEL and south and w>8:
     for j in range(2,f):quad(q,0,.81,w,j*step+.7,j*step+2.94,tex(36,'89c8c5'))
    if key==CS and front:
     for j in range(1,f):q.cube(0,.48,w*.93,.99,j*step-.28,j*step+.08,ice,bottom=True)
    if key==MARX and front:
     u=w*.351
     for j in range(f):
      q.shaft(u,-.2,7.1,j*step,(j+1)*step,col,8)
      for a0 in range(4):
       aa=a0*pi/4+.02;bb=aa+pi/4-.04
       q.wall((u+7.22*cos(aa),-.2+7.22*sin(aa)),(u+7.22*cos(bb),-.2+7.22*sin(bb)),j*step+.91,j*step+2.88,tex(11,'84615b'))
      q.shaft(u,-.2,7.29,j*step+3.31,j*step+3.5,'e4d2bd',8)
     for k in range(8):q.shaft(u+6*cos(k*pi/4),6*sin(k*pi/4),.28,H,H+2.51,col)
     q.shaft(u,0,7.46,H+2.5,H+2.79,ice,8)
    if (key==CS and sin(angle)>.8 and w>40) or (front and key in [SPORT,NET,LED]):
     u= -w*.5+4 if key!=CS else -w*.5+4.5
     for j in range(1,f):
      drum(q,u,.12,3.91,j*step,(j+1)*step-.07,'356ba4' if key in (CS,SPORT) else '418c8b' if key==LED else '9aaeb4',14,.84)
     if key==CS:
      # A side flight runs parallel to the facade, clear of the road.
      ramp=Mesh();stairs(ramp,0,0,2.24,3.82,19,.31,False);project(q,ramp,1,1.73,-pi/2)
    project(m,q,x,y,angle)
 return H+.88
def portal(m,p,key,s,kind):
 if kind==LIFE2:kind=LIFE
 x,y,a=signPosition(p,s['target'])
 q=Mesh()
 def boxf(u,v,w,d,z,t,c):q.cube(u,v,w,d,z,t,c,bottom=True)
 h=7.63 if kind==CS else 6.45 if kind in (QIN,PSY,ART,IT) else 4.92
 r=4.05 if kind in (CS,LIFE,IT,GEO,HOTEL,PSY,NET,'net') else 3.17
 width={CS:13.6,HOTEL:14.9,GEO:19.6,IT:17,LIFE:21.1,'engineering':15.7,'physics':18.9,'training':16.2,'opt':17.2,NET:20.1,'net':19.9,TOUR:17.9,QIN:12.3,CARD:20,'bank':16,ART:12,LED:15.5,'led':14.8}.get(kind,12.65)
 title=s.get('inscription',s['title']);text={'side':'计算机学院','engineering':'广东高校计算机网络与信息系统工程技术研究中心',KIDS:'华南师大附属幼儿园'}.get(kind,title)
 dark=kind in (NET,'net','opt',ART)
 bg=charcoal if dark else '2367ab' if kind==GYM else 'a4604e' if kind==TAO else silver if kind in (MATH,'side',EXAM,'physics','training') else ice
 color=gold if kind in (NET,TAO,QIN,ART,TIAN,MARX,SPORT,'opt',HOTEL) else ice if dark or kind==GYM else 'b63129' if kind in (BIZ,'book') else ink
 frame='bc7767' if kind in (QIN,ART,TIAN,MARX,TAO) else charcoal if dark else 'dfc9a4' if kind in (IT,'physics') else ice
 threshold=1.04 if kind in (QIN,TIAN,PSY,ART,TAO,GEO,IT) else .49
 if kind==GEO:
  geography_terrace(q,threshold)
 else:
  q.slab(0,4.1,width+.92,8.2,.218,tex(55))
  steps=5 if threshold>1 else 2
  boxf(0,1.35,width,2.69,.03,threshold,'c2bcb3')
  stairs(q,0,2.68,width+.4,threshold,steps,.37,False)
 # Full-height recessed glazing, reveal, door rails, handles and transom.
 boxf(0,.51,9.12,1.08,threshold,h+.07,'202e34')
 for i in range(6):
  u=(i-2.5)*1.36
  quad(q,u,1.069,1.32,threshold+.03,h-.6,tex(32+i,'755342' if kind in (TOUR,ART) else '8299a4'))
  boxf(u+.68,1.102,.061,.091,threshold,h-.67,'555454')
  if i in [2,3]:boxf(u*.17,1.24,.052,.052,threshold+.63,threshold+1.68,'f9e9c7')
 boxf(0,1.12,8.16,.074,3.05,3.11,'7da1bc')
 for side in [-1,1]:
  u=side*(width/2-.71)
  if kind in (GEO,IT,LIFE,TOUR):u=side*width*.334
  if kind==LIFE:
   for dx in [-.63,.63]:q.shaft(u+dx,r-.86,.41,.1,h,ice,14)
  else:boxf(u,r-.79,1.46 if kind==CS else .89,1.53 if kind==CS else .86,.16,h,frame)
  if kind==CS:
   for j in range(4):boxf(u,r-.79,1.48,1.56,1.08+j*1.58,1.19+j*1.58,'944b43')
  if kind in (GEO,TAO):
   q.shaft(side*3.1,r-.53,.064,h-1.27,h-.4,gold)
   q.shaft(side*3.1,r-.53,.31,h-1.26,h-.77,'d72a24',12)
  if kind in (QIN,TAO,PSY,IT,TIAN):
   for k in range(3):
    u=side*(width*.5+1.46+k*1.53)
    boxf(u,1.62,1.49,2.44,.09,.62,'b5ab94')
    q.shaft(u,1.6,.88,.59,1.43,'43693b',9,.62)
 if kind==IT:
  for u in [-3.16,3.16]:boxf(u,r-.78,.65,.82,0,h,'e5d4b4')
 if kind==HANDBALL:h=3.47
 if kind==COURT:
  boxf(0,1.36,10,2.75,4.53,4.93,'c4a07c')
  letters(q,title,0,1.15,6.12,1.36,ink,spacing=1.26);project(m,q,x,y,a)
  return [x-sin(a)*1.15,y+cos(a)*1.15,6.12,math.degrees(a)]
 if kind==PSY:
  for u in [-3.82,3.82]:boxf(u,.83,.91,1.37,6.3,22.66,'c0d4c9')
  archrim(q,0,1.51,22.65,3.36,.92,'c0d4c9')
 if kind==ART:
  boxf(6,.95,9,1.98,h,22.67,'bc7f69')
  vertical(q,'美术楼',7.6,1.98,20.51,1.95,gold)
  for i in [-1,1]:
   boxf(i*4.7,1.22,1.85,.15,.93,h-.57,ice if i==-1 else '172838')
   disc(q,i*4.7,1.32,4.72,.72,'bf3938')
 if kind==SPORT:vertical(q,'体育科学学院',-6,1.45,14.24,1.08,gold)
 if kind==NET:
  boxf(1,.88,15.05,1.79,h,22.48,ice)
  for j in range(4):drum(q,-1.07,1.78,1.29,6.59+3.59*j,9.22+3.59*j,'7996a5',9)
  for xx,words in [(6.56,'激光生命科学'),(5.26,'教育部重点实验室')]:vertical(q,words,xx,1.82,19.39,.86,'ab482c')
 if kind==TIAN:
  for j in range(4):
   z=5.34+j*3.68
   drum(q,0,.64,5.6,z,z+2.44,'8daaba',14,.26)
   boxf(0,1.15,12,2.22,z+2.44,z+2.65,ice)
 if kind==KIDS:
  for j,c in enumerate(['af52a2','4589c4','56ae62','f4cb3a','e96431']):archrim(q,0,2.31,4.65,5.39+.34*j,.351,c)
  for side in [-1,1]:
   for u in range(4):q.shaft(side*(8+u),2.2,.45,.12,1.9+.28*(u%2),['39a5d1','ec8d42','93bc46','f59e76'][u])
   for xx,zz,rr in [(0,2.2,1.53),(1.1,2.67,1.13),(-.75,2.8,1.03)]:disc(q,side*6.6+xx,2.62,zz,rr,'6ac9de')
   disc(q,side*6.6,2.68,2.87,.15,ink)
 if kind==HOTEL:
  for side in [-1,1]:
   u=side*12.24
   boxf(u,1.04,9.2,2.11,.12,7.01,'b49d88')
   for j in range(2):panels(q,u,2.12,7.99,.88+j*3.23,2.98+j*3.23,tex(35,'78a1ae'),3)
   for dx in [-4.24,4.24]:boxf(u+dx,1.45,.82,1.97,.13,7.18,'beaf98')
  boxf(0,r*.5,width,r,h-.87,h+.52,'9baab7')
  boxf(0,r-.16,10,.44,h-.71,h+.32,charcoal)
  letters(q,'欢迎光临华师粤海酒店',0,r+.09,h-.22,.53,'ff5837')
 elif kind==QIN:
  boxf(0,1.48,12.88,2.98,4.08,4.51,ice)
  for side in [-1,1]:boxf(side*5.58,1.25,1.29,2.58,.5,9.26,'ba7767')
  boxf(0,1.25,12.45,2.58,8.17,9.34,'ba7767')
  boxf(0,1.31,10,.34,4.47,8.17,'313135')
  for j in range(18):boxf((j-8.5)*.543,1.66,.33,.31,4.48,8.16,ice)
  r=2.14;letters(q,'沁园',0,r,6.31,1.98,gold,'simkai.ttf',2.01,.13)
 else:
  th=.61 if kind in (HANDBALL,TAO,TIAN) else 1.75 if kind in (CS,LIFE) else 1.44
  boxf(0,r/2,width,r,h-th/2,h+th/2,bg)
  boxf(0,r/2,width+.09,r+.1,h-th/2-.058,h-th/2,'767b7e')
  if kind==CS:
   for d in [-1,1]:
    q.face([(d*6.78,h+.876,r+.06),(d*6.63,h+.876,r+.06),(d*5.07,h-.88,r+.06),(d*5.22,h-.88,r+.06)],'96483b')
  if kind==HANDBALL:
   h=3.91;r=3.49;color=ice
  if kind in (TAO,TIAN):
   h+=1.03
   for u in [-3.34,3.34]:boxf(u,r-.3,.087,.14,h-.8,h+.37,'505659')
  en=english.get(kind)
  crest=kind in (GEO,IT,PSY,MATH,LIFE,TOUR,CS,'side','net',CARD)
  fs=min((width-2.33-crest*1.65)/(1.36*len(text)),.78 if en else .86)
  if kind==LIFE:fs=.95
  if kind==TAO:fs=1.55
  if kind=='physics':fs=.52
  if kind==HANDBALL:fs=.46
  sp=1.37 if len(text)<10 else 1.07
  u=.88 if crest else 0
  if crest:quad(q,u-len(text)*sp*fs*.5-.92,r+.06,-1.02,h-.59,h+.59,tex(57))
  letters(q,text,u,r+.074,h+(.19 if en or kind=='physics' else 0),fs,color,'simkai.ttf' if kind in [TIAN,ART,MARX,TAO] else 'msyhbd.ttc',sp)
  if en:
   letters(q,en,u,r+.074,h-.478 if kind==LIFE else h-.393,min(.308 if kind==LIFE else .257,(width-2.34)/len(en)/.71),color,'arialbd.ttf',.743,.006)
  if kind=='physics':letters(q,'物理学科基础课实验教学示范中心',0,r+.081,h-.36,.39,ink,spacing=1.04,depth=.005)
 project(m,q,x,y,a)
 end=21 if kind==LIFE else 15 if kind!=HOTEL else 42
 clearances.append(block(x-sin(a)*end/2,y+cos(a)*end/2,max(width,14),end+1,a))
 return [x-sin(a)*r,y+cos(a)*r,h,math.degrees(a)]
def streetDoors(m,p,key):
 def create(kind,s):
  data=s.copy()
  data['focus']=[round(v,4) for v in portal(m,p,key,data,kind)]
  return data
 return dict(sign=create(key,signs[key]),entrances=[create(k,v) for k,v in linked.get(key,[])])
