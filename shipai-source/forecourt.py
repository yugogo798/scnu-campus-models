"""Gate-facing entrances, geography terrace and the hotel drop-off court.
All coordinates in metres. The hotel monument follows the geography wall,
independently of the slightly rotated hotel tower and its canopy.
"""
hotel_apron=union([box(378.7,712.4,410.62,737.6),box(388.4,704.42,410.62,715),box(379.1,736.55,420.05,749.36)])
# Keep any new landscaping off streets and outside footprints.
assert not hotel_apron.intersects(get(GEO).union(get(HOTEL)))
forbidden.append(hotel_apron)
clearances.extend([hotel_apron,box(430,704,464,717)])
def geography_terrace(q,y):
 # Broad stone landing and a single shallow flight of six risers.
 q.slab(0,6.55,33.2,13.1,.216,tex(55,'d4cfc5'))
 q.cube(0,4.1,32,8.2,.024,y-.019,'90877a','827d75')
 for j in range(6):
  for i in range(20):
   q.slab((i-9.5)*1.6,(j+.5)*8.2/6,1.587,8.2/6-.014,y,tex(55,'e6dfd3' if (i+j)%3 else 'dfd9cc'))
 q.slab(0,7.92,31.87,.22,y+.008,'856b59')
 stairs(q,0,8.2,17.6,y,6,.4,False)
 for side in [-1,1]:
  q.slab(side*5.35,4.08,.18,8.16,y+.01,'907a67')
  # Granite coping, planting strips and a bench on each side of the landing.
  q.cube(side*12.41,7.48,7.16,1.46,y-.04,y+.37,'ab9783','71594b')
  q.cube(side*15.39,3.4,1.21,6.8,y-.04,y+.37,'ab9783','71594b')
  for j in range(11):
   u=side*(9.35+.61*j)
   q.shaft(u,7.48,.55,y+.36,y+.82,'45642e',9,.46)
   q.shaft(u,7.48,.47,y+.81,y+.98,['86a746','6f963b'][j%2],9,.29)
  for j in range(9):
   q.shaft(side*15.4,.51+j*.714,.53,y+.35,y+1.13,'507733',9,.41)
  for off in [-1,1]:q.cube(side*11.6+off,5.67,.2,.52,y,y+.41,'536164')
  for j in range(4):q.cube(side*11.6,5.42+j*.165,3,.144,y+.39,y+.47,'a56c47')
  # Sloping stainless-steel handrails at the stair edges.
  u=8.61
  for j in range(4):
   q.shaft(side*u,8.12+j*.8,.049,.18,y+.88-.267*j,'788384',8)
  for height in [.48,.91]:
   for dx in [-.05,.05]:
    a=side*u+dx;t=y+height
    q.face([(a,t,8.08),(a,t+.067,8.08),(a,t-.745,10.52),(a,t-.81,10.52)],'667477')
   q.face([(side*u-.05,t+.067,8.08),(side*u+.05,t+.067,8.08),(side*u+.05,t-.745,10.52),(side*u-.05,t-.745,10.52)],'c3cbcb')
def parked_car(m,x,z,a,paint,suv=False):
 # Local nose along +Z. Contoured body, window pillars, trim, lamps and axle hubs.
 q=Mesh();glass='324856'
 def ring(w,tail,nose,y,r):
  return [(u,y,v) for u,v in [(-w+r,tail),(w-r,tail),(w,tail+r),(w,nose-r),(w-r,nose),(-w+r,nose),(-w,nose-r),(-w,tail+r)]]
 def shell(lo,hi,c):
  for i in range(8):q.face([lo[i-1],hi[i-1],hi[i],lo[i]],c)
 q.slab(0,0,1.93,4.55,.25,'67696a')
 bottom=ring(.88,-2.2,2.2,.51,.22)
 body=ring(.921,-2.25,2.25,.72,.22)
 sill=ring(.89,-2.14,2.14,1.087,.2)
 shell(bottom,body,'42464b');shell(body,sill,paint);q.face(sill[::-1],paint)
 roof=1.9 if suv else 1.69
 top=ring(.707,-1.57 if suv else -1.18,.68,roof,.134)
 shell(ring(.85,-1.91 if suv else -1.73,1.48,1.089,.16),top,glass)
 q.face(top[::-1],paint)
 for side in [-1,1]:
  q.face([(side*.862,1.084,-.47),(side*.862,1.084,-.365),(side*.716,roof,-.365),(side*.716,roof,-.47)],'1e282e')
  q.cube(side*.94,1.079,.245,.162,1.123,1.243,paint)
  for v in [-1.46,1.43]:
   def wheel(r,d):return [(side*d,.579+r*sin(j*pi/7),v+r*cos(j*pi/7)) for j in range(14)]
   outer=wheel(.331,.96);inner=wheel(.331,.74)
   for j in range(14):q.face([outer[j-1],inner[j-1],inner[j],outer[j]],'202427')
   q.face(outer,'262b30');q.face(wheel(.21,.968),'a6b1b7');q.face(wheel(.106,.976),'596773')
  for v in [-1.01,.43]:q.cube(side*.905,v,.04,.19,.956,.991,'b0bbbf')
  q.cube(side*.526,2.213,.352,.069,.801,.961,'fff4ca')
  q.cube(side*.526,-2.203,.346,.073,.82,.978,'ae3434')
 for d in [-1,1]:
  q.cube(0,d*2.24,.72,.06,.663,.874,'2e3438')
  q.cube(0,d*2.29,.414,.035,.693,.834,'37669a')
 project(m,q,x,z,a)
def hotel_court(m):
 # Open crossings through both planted strips, on the same axis as the doors.
 for x,w,road in [(155.5,22,148.75),(215.8,24,222.73)]:
  m.slab(x,life_crossing,w,5.64,.236,tex(55,'e2dbca'))
  for s in [-1,1]:m.slab(x,life_crossing+s*2.61,w,.16,.243,'8e8374')
  for i in range(8):m.slab(road+(i-3.5)*.785,life_crossing,.398,4.32,.257,'faf6e9')
 m.patch(hotel_apron-roads,.186,'b6b3ac')
 for dx in [393.6,398.3,401.56]:
  m.slab(dx,710,.096,11.7,.214,'e3bc54')
 for x in [395.9,399.94]:
  for j in range(3):m.slab(x,712.32+.49*j,3.09,.16,.224,'f5cd5b')
 # Two pairs of rows straddle the service lane, leaving a broad through aisle.
 for x,z,a,n,colors in [
  (383.2,719.97,-pi/2,5,['e8e6e2',None,'364253','a0abb5','f4f2ec']),
  (406.94,721.27,pi/2,4,['bcc4ca','323e49',None,'edeceb']),
  (381.6,739.6,pi,5,['415463','dedfda',None,'b45242','e5e6e4']),
  (409.1,739.6,pi,4,['909aa5','f0efea','3c4952',None])]:
  u,v=abs(cos(a)),abs(sin(a))
  for j in range(n+1):
   d=(j-.5)*2.8
   m.slab(x+u*d,z+v*d,.105,5.24,.221,'fff7dc',a)
   if j==n:continue
   cx=x+u*j*2.8;cz=z+v*j*2.8
   cell=block(cx,cz,2.7,5.2,a)
   assert hotel_apron.covers(cell) and roads.disjoint(cell),(cx,cz)
   m.cube(cx+sin(a)*2.01,cz-cos(a)*2.01,1.63,.15,.19,.316,'514f4b','f1bf3c',a)
   if colors[j]:parked_car(m,cx,cz,a,colors[j],(n+j)%3==0)
 # Planted divider with a low faceted boulder and striped curb.
 m.prism(buf(block(396,720,1.61,8.8),.64),.14,.45,'474744','788554')
 for i in range(13):
  for side in [-1,1]:
   m.cube(396+side*1.414,715.8+i*.7,.093,.69,.193,.477,'edb543' if i%2 else '383d40')
   m.shaft(396+side*.89,715.84+i*.69,.433,.45,.92 if i%3 else .78,'803b3d' if i%3 else '52723e',7,.197)
 m.shaft(396,719.14,1.02,.42,1.16,'82817d',7,.953)
 m.shaft(396,719.14,.953,1.16,1.8,'98978e',7,.55)
 for side in [-1,1]:
  u=396+side*1.92
  m.cube(u,715.64,.38,.42,.204,1.42,'e1a133','444741')
  m.cube(u,715.395,.236,.087,1.075,1.316,'293b43')
  m.shaft(u,715.64,.043,1.42,3.44,'495258',8)
  for j in range(6):m.shaft(u,715.64,.052,1.44+.32*j,1.6+.32*j,'fcf5ec',8)
 # Derive azimuth directly from the north frontage of the geography building.
 gx,gz,a=signPosition(get(GEO),signs[GEO]['target'])
 x=405.93;z=gz+(x-gx)*math.tan(a)
 monument=block(x,z,8.21,2.59,a)
 assert roads.disjoint(monument) and monument.disjoint(get(GEO))
 q=Mesh()
 q.cube(0,0,8.21,2.59,.086,.409,'77675a','73833b')
 q.cube(0,0,7.92,1.25,.402,.625,'48443e','918377')
 q.cube(0,0,7.73,.88,.623,2.38,'353132','514944')
 q.cube(0,0,7.81,.93,2.38,2.441,'504a48','82746a')
 q.cube(0,.444,7.19,.016,.878,.91,'937348')
 letters(q,'华师粤海酒店',0,.462,1.827,.782,'f3c878','simkai.ttf',1.345,.076)
 letters(q,'Huashi (GDH) Hotel',0,.466,1.218,.266,'e8bb72','arialbd.ttf',.889,.022)
 for j in range(16):
  q.shaft((j-7.5)*.493,.956,.354,.4,.76,'44652e',8,.289)
  q.shaft((j-7.5)*.493,.956,.286,.76,.841,'779849',8,.17)
 project(m,q,x,z,a)
