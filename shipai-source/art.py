# Modelling coordinates in this file are (side, front, height) in metres.
# Each monument has its own pivot, orientation and homogeneous scale.
class Statue:
 def __init__(self,m,x,y,h,s=1,a=0):
  self.m=m;self.x=x;self.y=y;self.h=h;self.s=s;self.a=a
 def p(self,v):
  x,y,h=v
  return (self.x+self.s*(cos(self.a)*x-sin(self.a)*y),self.h+self.s*h,self.y+self.s*(sin(self.a)*x+cos(self.a)*y))
 def ring(self,levels,c,n=20,drape=0):
  prev=None
  for z,x,y,a,b in levels:
   P=[]
   for i in range(n):
    q=i*2*pi/n; f=1+drape*(cos(8*q+z*.71)+.66*sin(11*q-z))
    P.append(self.p((x+a*f*cos(q),y+b*f*sin(q),z)))
   if prev:
    for j in range(n):
     self.m.face([prev[j-1],P[j-1],P[j],prev[j]],tone(c,1-.025*cos(j*4.19)))
   else:self.m.face(P,c)
   prev=P
  self.m.face(P[::-1],c)
 def oval(self,x,y,z,a,b,d,c,n=12):
  self.ring([(z+d*sin(q),x,y,max(.0002,a*cos(q)),max(.0002,b*cos(q))) for q in np.linspace(-pi/2,pi/2,n//2+2)],c,n)
 def limb(self,A,B,r,s,c,n=10):
  a=np.array(A,float);b=np.array(B,float);D=b-a;D/=np.linalg.norm(D)
  u=np.cross(D,[0,0,1] if abs(D[2])<.9 else [1,0,0]);u/=np.linalg.norm(u)
  v=np.cross(D,u)
  q=[u*cos(t)+v*sin(t) for t in np.arange(n)*pi*2/n]
  L=[self.p(a+r*z) for z in q];H=[self.p(b+s*z) for z in q]
  for j in range(n):self.m.face([L[j-1],H[j-1],H[j],L[j]],c)
  self.m.face(L,c);self.m.face(H[::-1],c)
 def box(self,x,y,z,w,d,h,c):
  a,b,q=self.p((x,y,z));self.m.cube(a,q,self.s*w,self.s*d,b,b+self.s*h,c,a=self.a,bottom=True)
 def cord(self,ps,r,c):
  for a,b in zip(ps,ps[1:]):self.limb(a,b,r,r,c,7)
 def head(self,x,y,z,c,beard=0,scholar=False,glasses=False):
  # neck, brow ridge, jaw, eyelids, cheeks, ears, hair, moustache
  S=self;dark=tone(c,.66);shade=tone(c,.84)
  S.ring([(z+q,x,y+v,a,b) for q,v,a,b in [(-.165,.043,.05,.04),(-.126,.027,.094,.09),(-.06,.014,.114,.112),(.025,.006,.119,.133),(.102,0,.113,.119),(.157,0,.078,.082),(.17,0,.042,.047)]],c,24)
  for j in [-1,1]:
   S.oval(x+j*.119,y,z-.006,.021,.026,.045,shade)
   S.oval(x+j*.117,y+.018,z-.006,.011,.01,.029,dark)
   S.oval(x+j*.051,y+.124,z+.013,.029,.011,.008,dark)
   S.limb((x+j*.015,y+.137,z+.039),(x+j*.09,y+.091,z+.035),.016,.009,shade)
   S.oval(x+j*.056,y+.104,z-.02,.036,.017,.026,c)
   if glasses:
    S.cord([(x+j*.052+.044*cos(q),y+.155,z+.006+.041*sin(q)) for q in np.linspace(0,2*pi,15)],.005,'453a2b')
    S.limb((x+j*.098,y+.155,z+.015),(x+j*.124,y+.017,z+.013),.004,.004,dark)
  if glasses:S.limb((x-.019,y+.156,z+.017),(x+.019,y+.156,z+.017),.004,.004,dark)
  S.limb((x,y+.123,z+.03),(x,y+.157,z-.04),.014,.023,c)
  S.oval(x,y+.143,z-.042,.033,.025,.016,c)
  S.oval(x,y+.127,z-.085,.039,.008,.005,dark)
  S.oval(x,y-.034,z+.07,.129,.133,.111,shade,18)
  if scholar:
   S.oval(x,y-.068,z+.174,.069,.062,.049,shade)
   S.limb((x-.12,y-.044,z+.156),(x+.12,y-.044,z+.156),.009,.009,dark)
   for j in [-1,1]:
    S.limb((x+j*.111,y-.024,z+.033),(x+j*.135,y-.112,z-.23),.034,.033,shade)
  if beard:
   S.ring([(z-.12-beard,x,y+.19,.021,.012),(z-.08-beard*.71,x,y+.18,.077,.057),(z-.124,x,y+.105,.107,.074),(z-.062,x,y+.113,.09,.038)],shade,26,.038)
   for j in [-1,1]:
    S.limb((x,y+.159,z-.057),(x+j*.098,y+.141,z-.113),.016,.03,dark)
    for k in range(4):
     S.cord([(x+j*(.036+.017*k),y+.17-.006*k,z-.107),(x+j*(.025+.015*k),y+.235-.006*k,z-.11-beard*.57),(x+j*(.007+.003*k),y+.198,z-.117-beard)],.006,shade)
def ancient(S,j):
 c=['d7c6ac','d6c4a5','cfbda3'][j];hi=tone(c,1.08);mid=tone(c,.91);dark=tone(c,.74)
 for side in [-1,1]:
  S.oval(side*.165,.088,.067,.117,.231,.061,dark)
  S.limb((side*.158,0,.065),(side*.135,0,.62),.092,.121,mid)
 S.ring([(.096,0,.01,.402,.255),(.168,0,.002,.394,.259),(.38,0,0,.347,.21),(.89,0,0,.283,.179),(1.13,0,0,.238,.157),(1.42,0,0,.296,.166),(1.55,0,-.012,.306,.138),(1.63,0,-.013,.132,.116)],c,64,.036)
 S.ring([(1.02,0,0,.273,.181),(1.1,0,0,.27,.183)],mid)
 S.limb((0,0,1.53),(0,.006,1.76),.108,.095,c)
 for s in [-1,1]:
  S.cord([(s*.115,.083,1.614),(-s*.095,.18,1.256),(-s*.143,.136,1.05)],.027,hi)
  for k in range(4):
   S.cord([(s*(.096+.073*k),.263-k*k*.01,.113),(s*(.053+.059*k),.21-k*k*.007,.49),(s*(.03+.056*k),.18-k*k*.009,1.022)],.009,mid)
  S.cord([(s*.054,.194,1.063),(s*.073,.24,.52),(s*.113,.255,.24)],.026,hi)
  S.limb((s*.066,.203,.32),(s*.119,.272,.203),.024,.031,mid)
  h=1.23 if j==0 else 1.06 if j==1 else 1.13
  S.limb((s*.237,.006,1.471),(s*.37,.112,h-.18),.132,.168,c,19)
  # suspended sleeve folds
  S.ring([(.59,s*.365,.23,.065,.065),(.69,s*.345,.21,.164,.123),(h-.10,s*.326,.202,.165,.109),(h+.04,s*.265,.251,.165,.119)],mid,34,.035)
  S.limb((s*.346,.143,h-.12),(s*.158,.359,h),.156,.161,hi,17)
  S.limb((s*.166,.341,h),(s*.124,.372,h+.015),.165,.161,mid,17)
  S.limb((s*.153,.352,h+.01),(s*.071,.407,h+.064),.075,.047,c,12)
  S.oval(.028*s,.405,h+.062,.074,.055,.053,c)
  for k in range(4):
   S.limb((s*.005,.464,h+.031+k*.017),(s*.083,.44,h+.044+k*.017),.01,.009,hi)
 if j==1:
  S.limb((-.46,.39,1.159),(.37,.39,1.159),.058,.058,dark,16)
  for q in range(10):S.limb((-.46,.39+.069*cos(q*.628),1.159+.069*sin(q*.628)),(.368,.39+.069*cos(q*.628),1.159+.069*sin(q*.628)),.012,.012,c)
 if j==2:
  S.box(0,.34,1.23,.37,.08,.165,mid)
  for k in range(4):S.box(0,.385,1.247+k*.038,.368,.02,.009,dark)
 S.head(0,.02,1.772,c,.366 if j==0 else .166 if j==2 else 0,True)
def tao(S):
 c='a18360';d='66523b'
 for s in [-1,1]:
  S.oval(s*.134,.089,.056,.088,.17,.064,d)
  S.limb((s*.126,0,.075),(s*.115,0,.92),.085,.11,c)
 S.ring([(.22,0,.005,.31,.211),(.87,0,0,.246,.142),(1.1,0,0,.222,.147),(1.44,0,0,.276,.157),(1.58,0,0,.114,.101)],c,48,.02)
 S.cord([(0,.131,1.56),(.13,.129,1.34),(.2,.057,1.12),(.249,.012,.24)],.012,d)
 for z in [1.2,1.34,1.44]:S.oval(.126,.142,z,.021,.013,.008,'ae8d61')
 S.limb((0,0,1.53),(0,.032,1.68),.089,.084,c)
 S.head(0,.043,1.714,c,glasses=True)
 for s in [-1,1]:
  S.limb((s*.197,0,1.432),(s*.298,.068,1.065),.108,.085,c)
  S.limb((s*.298,.068,1.065),(s*.131,.325,1.176),.085,.071,c)
  S.oval(s*.106,.332,1.21,.045,.07,.054,c)
  S.limb((s*.021,.27,1.206),(s*.218,.263,1.269),.036,.03,d)
  S.m.face([S.p(p) for p in [(0,.18,1.18),(0,.416,1.24),(s*.219,.386,1.311),(s*.215,.16,1.25)]],'ab9267')
def thinker(S):
 c='636d60';d='445442'
 S.ring([(.06,0,-.06,.444,.363),(.29,0,-.135,.352,.322),(.66,0,-.129,.36,.33),(.706,.01,-.12,.28,.27)],d,14,.08)
 S.oval(0,-.089,.785,.305,.278,.18,c,18)
 for s in (-1,1):
  a=s*.201;y=.363 if s==1 else .408
  S.limb((s*.143,-.09,.754),(a,y,.735),.168,.125,c,19)
  S.oval(a,y,.725,.122,.137,.121,c)
  S.limb((a,y,.72),(s*.223,y-.09,.122),.102,.061,c,18)
  S.oval(a,y-.068,.472,.095,.102,.171,c,15)
  S.oval(s*.226,y+.018,.083,.091,.183,.057,c,14)
 S.ring([(.78,0,-.083,.206,.174),(.98,.008,.012,.215,.189),(1.19,0,.139,.31,.205),(1.34,-.032,.22,.335,.183),(1.398,-.04,.255,.239,.126)],c,26)
 S.limb((0,.211,1.329),(-.031,.353,1.37),.152,.114,c)
 S.head(-.034,.411,1.386,c,.054)
 S.oval(-.045,.367,1.488,.139,.15,.102,d,16)
 S.limb((-.282,.219,1.307),(.128,.396,.89),.122,.093,c,15)
 S.limb((.128,.396,.89),(-.025,.528,1.173),.09,.055,c,15)
 S.oval(-.04,.534,1.203,.064,.064,.078,c)
 S.limb((.243,.186,1.303),(.336,.317,.877),.107,.089,c)
 S.limb((.336,.317,.877),(.227,.574,.711),.084,.052,c)
 S.oval(.214,.569,.662,.063,.052,.095,c)
def foundation(m,x,y,w,d,h,title):
 m.cube(x,y,w+.94,d+.94,.1,.36,'76766c','e3ddd1')
 m.cube(x,y,w+.43,d+.4,.37,.56,'51544e','989584')
 m.cube(x,y,w,d,.55,h,'9c584a' if title=='陶行知' else '454843')
 m.cube(x,y,w+.14,d+.14,h,h+.11,'545953')
 write_chars(m,title,x,y+d/2+.012,.67,w*.78,min(h-.76,.37),'d3b680')
def landmark(m,x,y,name,r,ref):
 forbidden.extend([block(x,y+4,r*2,19),oval(x,y,r,r)])
 push(m,name,'09 校园雕塑',kind='heritage',label=name,source=ref)
# Build the group in local coordinates, with the inscription facing +Z.
m=Mesh();x=0;y=0
m.cube(x,y,12,10,.1,.29,'8b7a6b','dbd2bf')
m.cube(x,y,6.54,3.77,.29,.68,'474b44','4b4d4b')
m.cube(x,y,5.54,2.86,.68,1.02,tex(48))
for j,(q,r,s,a) in enumerate([(0,.33,2.17,0),(-1.543,-.46,1.896,-.116),(1.538,-.46,1.91,.108)]):
 ancient(Statue(m,x+q,y+r,1.02,s,a),j)
m.cube(x,y+1.89,7.25,1.063,.28,.57,'252e31')
m.face([(x-3.627,.582,y+2.43),(x-3.627,.925,y+1.38),(x+3.627,.925,y+1.38),(x+3.627,.582,y+2.43)],'25292b')
tmp=Mesh();write_chars(tmp,'學 而 不 厭　誨 人 不 倦',0,0,0,5.91,.65,'d9c496')
for i in range(0,len(tmp.p),3):
 m.face([(x+u,.664+v*.327,y+2.225-v) for u,v,_ in tmp.p[i:i+3]],'d8c9a8')
for side in [-1,1]:
 for j in range(9):
  m.cube(x+side*5.47,y-4.1+j*.83,.22,.825,.25,1.19,'995632')
# Campus axes are +X east and +Z south. Rotate the whole monument to -X (west).
west=Mesh()
project(west,m,400,389,pi/2)
landmark(west,400,389,'孔子师生群雕',6.4,'文化广场西侧 · 示意点位')
m=Mesh();x=570;y=367
m.shaft(x,y,5,.07,.27,'c7beb2',32)
foundation(m,x,y,2.68,2.1,1.53,'陶行知')
tao(Statue(m,x,y,1.656,1.521))
landmark(m,x,y,'陶行知像',4.8,'文化广场 · 示意点位')
m=Mesh();x=187;y=490
m.shaft(x,y,9.3,.13,.29,'bcb9ae',48)
m.shaft(x,y,6.41,.29,.32,'d3cab5',48)
foundation(m,x,y,3.3,2.91,1.526,'思想者')
thinker(Statue(m,x,y,1.642,1.86,.17))
landmark(m,x,y,'思想者',8.9,'一课北面花园 · 示意点位')
