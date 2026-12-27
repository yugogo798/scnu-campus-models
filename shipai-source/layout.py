"""Street blocks for the Shipai campus. X east, Z south, metres in the project frame.
The reference plan expresses adjacency. Spacing follows the OSM street network;
online map labels were checked by hand against the roads, gates and building shapes.
"""
# Three parts of the teaching/experiment block use the same outside wall.
LIFE2=LIFE
LIFE='生科院一号楼'
BIZ=1472219320
DEV=1472219293
GRAD='研究生院'
AUD='礼堂'
# Separate the business building from the technology development company by the hotel.
profiles.pop(DEV)
signs[DEV]=spec('科技开发总公司',(491,739),'教学','科技开发公司 华师大科技开发总公司',note='地理楼以南、酒店以东的南侧楼群。')
profiles[BIZ]=('产业大楼',(797,584),5,'e5d7bc')
signs[BIZ]=spec('产业大楼',(797,584),'教学','产业楼 未来科技研究院 教育人工智能研究院',note='青松东路北侧，研究生公寓以南。书吧入口按街景布置在西侧。')
linked[BIZ]=[('book',spec('华师书吧',(769,584),'生活','书吧 书店 六龙 青松东路',note='产业大楼西侧临街店面，具体铺位按街景推定。'))]
linked.pop(DEV)
# The two life-science buildings flank the entrance axis. The old tourism sign
# is on the courtyard's southern wing, not a freestanding building in the road.
english[LIFE]=english.pop(LIFE2)
# The two signs are physically identical. Side labels only disambiguate the map.
for k,x,side,number,n,col,aliases in [
 (LIFE,140,'西','一',6,'d79d84','生科楼 生物学院 生命科学 生科 一号楼 生科院1号楼 动物标本馆'),
 (LIFE2,235,'东','二',5,'ede9df','生科院2号楼 生命科学学院二号楼 生态科学研究所 生命科学学院2号楼')]:
 target=(x,life_crossing)
 label='生命科学学院（'+side+'楼）'
 profiles[k]=(label,target,n,col)
 signs[k]=spec(label,target,'学院','生科院 生科院'+number+'号楼 生科'+side+'楼 '+aliases,'生命科学学院',
               '从正门进校，位于中轴'+side+'侧，主入口朝向喷水池旁的横向步道。')
 signs[k]['inscription']='生命科学学院'
signs[HOTEL].update(note='酒店北侧为停车坪，入口石匾与地理科学学院北立面平行。')
signs[HOTEL]['aliases']+=['粤海大酒店','酒店停车坪','华师粤海大酒店']
signs[GEO]['note']='北侧台阶通向架高的门前平台，西侧是酒店停车坪。'
linked[LIFE2]=[(TOUR,signs.pop(TOUR))]
linked[LIFE2][0][1].update(target=(267,680),aliases=['旅管','旅游学院','旅游管理学院旧址'],note='沿用街景拍摄时的院名，南翼铺位为估算。')
profiles.pop(TOUR)
profiles.pop(NET)
linked[MATH]=[(NET,signs.pop(NET)),('net',linked.pop(NET)[0][1])]
linked[MATH][0][1].update(target=(352,617),note='青松西路南侧，实验大楼北座。')
linked[MATH][1][1].update(target=(377,643),aliases=['网络信息中心','实验大楼东门'],note='实验大楼沿杏坛路的一侧。')
signs[MATH].update(note='实验大楼南座，北面为生物光子学研究院，东面为网络中心。')
profiles[MATH]=('数学科学学院',(346,678),6,'eeeef0')
# Western quadrangle: open lawn opposite the library, graduate building on the west.
signs.pop('第二课室大楼')
signs[GRAD]=spec('研究生院',(95,487),'教学','研究生院楼 原第二课室大楼 第二课室大楼 二课 二教 第二教学楼 研招办',note='一课西北、图书馆西南。旧称第二课室大楼。',style='stone')
signs[MARX].update(title='桃李园',aliases=['桃李园','原桃李园','顺德厅','学生活动中心','马克思主义学院旧址','马院旧址'],departments=[],category='生活',note='西六宿舍南侧、美术学院对面。按照片保留红楼外观。')
profiles[MARX]=('桃李园',(55,432),4,'b67561')
linked[167194969]=[('marx',college('马克思主义学院',(121,382),'马院 马克思学院 文科楼南面','按文科楼办公点定位，桃李园保留街景旧址。'))]
signs[167194969]['note']='文科楼在图书馆西北。在线地图将马克思主义学院标在此楼，旧址位于桃李园。'
signs[ART].update(note='紫荆西路南侧，桃李园南面，研究生院以西。')
signs[LAB]['note']='根据街景保留网络教育学院入口，南侧实训、物理和工程技术三个入口共用楼体。'
signs[167194997].update(title='研究生公寓B栋',aliases=['研究生公寓','研公','研宿','研公B栋','研公B'])
signs[1472219361]['aliases']+=['研公A']
signs[CARD].update(aliases=['东九','东9','东区第九学生公寓','东九宿舍','一卡通','校园卡'],note='东九首层，陶园东侧，与建设银行共用沿街立面。')
signs[HANDBALL]['target']=(410,308.8)
signs['创新创业课程开发与研究中心']=spec('创新创业课程开发与研究中心',(453,553),'教学','大学生创新创业课程开发与研究中心 国际汉语教师证书认证考试培训中心',note='停车场与东十六之间，按地图标注位置估算。')
signs[KIDS]['target']=(942,124)
profiles[KIDS]=(KIDS,(942,124),3,'ddac84')
signs[QIN]['target']=(784,420)
profiles[QIN]=(QIN,(784,420),6,'eee9e2')
signs[QIN]['aliases']+=['沁园楼','进修教师宿舍']
signs[QIN]['note']='东十以东、研究生公寓A栋以北，临紫荆中路。'
signs['继续教育学院'].update(target=(747,788),note='南操场以东，礼堂南侧。')
signs['校医院'].update(target=(930,425),note='东湖以南，教工俱乐部以东。')
signs[AUD]=spec('礼堂',(775,759),'教学','小礼堂 南区礼堂 礼堂楼',note='按所给平面图在南操场东侧、继续教育学院北侧示意。',style='clay')
for nm,target,alias in [
 ('东十宿舍',(710,429),'东十 东区第十学生公寓 东区10栋 东10'),
 ('东十六宿舍',(451,592),'东十六 东区16栋 东16'),
 ('东十一宿舍',(644,506),'东十一 东区11栋 东11'),
 ('西区第一学生宿舍',(48,180),'西一 西一栋 西1'),
 ('西区第三学生宿舍',(48,312),'西三 西三栋 西3'),
 ('西区第四学生宿舍',(118,312),'西四 西四栋 西4'),
 ('西区第五学生宿舍',(118,117),'西五 西五栋 西5'),
 (1190961041,(470,243),'专家楼 中区学生公寓')]:
 signs[nm]=spec('专家楼' if nm==1190961041 else nm,target,'教学' if nm==1190961041 else '宿舍',alias,style='res',dist=14)
# More precise corner outlines for the connected buildings. All enter the
# collision pass and are used again by the plan and GIS.
def quadrangle(x,z,w,d,dx,dz):
 return block(x,z,w,d)-block(x,z,dx,dz)
shapes={
 '图书馆北座':quadrangle(196,362,46,42,22,13),
 LIFE:box(74,621,140,677)-box(94,635,124,663),
 GRAD:box(80,487,124,519)-box(99,496,111,507),
 CARD:quadrangle(638,455,62,36,30,13),
 '东十宿舍':quadrangle(710,447,48,36,24,14),
 '东十一宿舍':box(609,506,672,520).union(box(609,509,621,524)),
 QIN:box(751,420,831,459)-box(775,432,804,446),
 '校医院':box(913,390,951,425)-box(925,401,941,415),
 AUD:box(750,733,805,759).union(box(740,738,752,755)).union(box(803,738,811,755)),
 KIDS:box(910,84,975,124)-box(927,96,961,111),
}
# Dormitory and classroom wing fronts. Include the external courtyard with the road test.
def wing_style(k,x,z):
 if k==MATH and z<637:return NET
 if k==LIFE2:return TOUR if z>659 else LIFE
 return k

exec(compile(Path('west.py').read_text(encoding='utf-8'),'west.py','exec'))
