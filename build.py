from geometry import *
W='f4f2e9';I='d7e0df';G='c3d1d2';S='8a9ca0';D='344757';N='123556';T='126576';A='e89832';Y='ffcd44';R='d84d30';K='232e34';B='216196'
def glass():return random.choice(['324d5d','36586a','38586a','406274','344d5d'])
def panel(points,col=W):
 face(points,col,'Metal',orient=(0,1,0))
 for a,b in zip(points,points[1:]+points[:1]):beam(a,b,.12,I,'Steel')
def gable(x,z,w,d,e,r,c=W,trim=I):
 l=x-w/2;t=x+w/2;a=z-d/2;b=z+d/2
 for i in [l,t]:
  panel([(i,e,a),(x,r,a),(x,r,b),(i,e,b)],c)
  box(i,e-.23,z,.18,.49,d,trim)
  for j in [a,b]:
   beam((i,e-.25,j),(x,r-.25,j),.18,trim,h=.55)
 beam((x,r+.08,a),(x,r+.08,b),.18,trim)
def hip(x,z,w,d,e,r,ridge,col):
 # Ridge parallel to X
 a=x-w/2;b=x+w/2;f=z+d/2;k=z-d/2
 L=(x-ridge/2,r,z);H=(x+ridge/2,r,z)
 for j in [k,f]:
  panel([(a,e,j),(b,e,j),H,L],col)
  box(x,e-.24,j,w,.5,.19,I);box(x,e-.48,j,w,.1,.22,T)
 for i,p in [(a,L),(b,H)]:
  panel([(i,e,k),(i,e,f),p],col);box(i,e-.24,z,.18,.48,d,I)
  for j in (k,f):beam((i,e+.05,j),add(p,(0,.05,0)),.19,G)
def post(x,z,h=4.8,w=.5):
 box(x,h*.5,z,w,h,w,W);box(x,.48,z,w+.12,.96,w+.12,'b4b8ae','Tiles')
 box(x,.08,z,w+.19,.16,w+.19,D);box(x,h-.26,z,w+.24,.38,w+.24,I)
def truss(a,b,y,z,h=1,n=10):
 for j in (y,y+h):box((a+b)/2,j,z,b-a,.09,.1,I)
 for j in range(n):
  beam((a+j*(b-a)/n,y+h*(j%2),z),(a+(j+1)*(b-a)/n,y+h*(1-j%2),z),.06,W)
def rail(x,z,X,Z,y=0,h=1.08,col=I):
 n=max(1,math.ceil(hypot(x-X,z-Z)/2.1))
 for j in range(n+1):
  a=x+(X-x)*j/n;b=z+(Z-z)*j/n
  box(a,y+h/2,b,.068,h,.068,col,'Steel')
 for r in [.27,.62,1]:beam((x,y+h*r,z),(X,y+h*r,Z),.061,col,'Steel')
def seatrow(x,z,n,side=1):
 box(x,.34,z,.63*n,.11,.13,D)
 for a in [-1,1]:
  box(x+a*(n*.315-.46),.18,z,.09,.36,.46,S,'Steel')
 for i in range(n):
  xx=x+(i-n*.5+.5)*.63
  c=B if i%5 else T
  box(xx,.45,z,.575,.08,.49,c)
  box(xx,.69,z-side*.24,.56,.46,.075,c)
  if i%2==0:box(xx+.293,.61,z,.045,.055,.44,S,'Steel')
def board(k,x,y,z,w=3.7,s=1):
 h=w*.21;box(x,y,z,w+.13,h+.14,.15,D);sign(k,x,y,z+s*.079,w,h,s)
 for dx in [-w*.37,w*.37]:box(x+dx,y+h*.5+.38,z,.04,.76,.04,S)
def ring(x,y,z,rad=.36):
 for j in range(16):
  a=j*pi/8;b=a+pi/8
  tube((x+rad*cos(a),y+rad*sin(a),z),(x+rad*cos(b),y+rad*sin(b),z),rad*.23,W if j%4==0 else 'fa5726',n=6,cap=False)
def bollard(x,z):
 box(x,.065,z,.84,.13,.58,K);tube((x,.1,z),(x,.58,z),.175,K)
 box(x,.57,z,.8,.18,.38,Y)
def lamp(x,z,side=1):
 tube((x,0,z),(x,6.9,z),.095,S,'Steel',r2=.055)
 beam((x,6.8,z),(x,7.35,z+1.52*side),.085,S)
 box(x,7.32,z+1.58*side,.42,.15,.88,D);box(x,7.23,z+1.58*side,.34,.05,.8,W,'Light')
setg('01_Podium')
box(0,-1.7,8,68,3.03,84,'b4b2a9','Concrete')
box(0,-.125,-1,51,.25,64,W,'Tiles')
box(0,-.13,36,17,.26,10.5,W,'Tiles')
box(0,-.15,45.6,68,.055,8.7,W,'Pavers')
for s in [-1,1]:
 box(s*29.74,-.15,3.7,8.48,.055,75,W,'Road')
 box(s*17,-.15,36.1,17,.055,10.18,W,'Pavers')
 for x in range(4):box(s*(10.5+x*4.4),-.108,35,.105,.025,6.6,W)
 for z in range(-30,36,5):box(29.6*s,-.11,z,.14,.025,2.4,W)
 for x in [12,18,24]:box(s*x,-.095,40.95,5.85,.12,.26,Y)
 for z in [-22,0,21,39]:lamp(s*26,z,s)
for x in range(-32,33,6):box(x,-.105,46.5,3,.024,.14,W)
for x in [-23,23]:
 for j in range(12):box(x,-.1,41.8+j*.67,3.3,.025,.33,W)
# covered crossing and quay
box(-50,-1.75,-57.5,202,3.12,47,'abaeaa','Concrete')
box(-50,-.148,-42,202,.08,16,W,'Road')
for x in range(-146,51,6):box(x,-.097,-42,3,.022,.13,W)
box(-50,-.22,-65.5,202,.44,31,W,'Concrete')
box(0,-.06,-41.5,9,.12,17,W,'Tiles')
for x in [-147,-119,-95,-66,-31,-11,12,34,49]:lamp(x,-50,1)
for x in [-148,-117,-91,-60,-30,-9,11,35,48]:lamp(x,-34,-1)
for x in range(-150,51,2):
 for z in [-49.8,-34.3]:
  if abs(x)>5:box(x,-.045,z,1.96,.16,.29,Y if x%4 else K)
# Main hall, fascia and mullions
setg('02_Dewan')
for s in [-1,1]:
 for i in range(11):
  z=-31+5.6*i
  post(s*24.4,z)
  if i==5:continue
  box(s*22.8,1.99,z+2.8,.26,4,5.6,W)
  box(s*22.8,2.2,z+2.8,.32,2.58,5.3,glass(),'Glass')
  for j in range(5):box(s*22.8,2.2,z+1.05+j*.88,.36,2.6,.055,I)
  for j in [1,2.92,3.52]:box(s*22.8,j,z+2.8,.38,.065,5.4,G)
 post(24.4*s,30.6)
 for i in [-18,-12,-6,6,12,18]:
  post(i,s*30-1,4.55)
  box(i,3.84,s*27-1,6,.9,.36,I)
  if abs(i)==6:
   for j in [-1,1]:box(i+j*1.6,1.63,s*27-1,.29,3.26,.4,W)
   truss(i-3,i+3,3.27,s*27-1+.22,.75,8)
  else:
   box(i,1.65,s*27-1,6,3.3,.22,W)
   box(i,2.02,s*27-1,5.55,2.62,.28,glass(),'Glass')
   for j in range(7):box(i+(j-3)*.91,2.02,s*27-1,.068,2.65,.34,I)
   for j in [.7,2.73,3.33]:box(i,j,s*27-1,5.56,.065,.32,G)
 for x in [-21.9,21.9]:box(x,2,s*27-1,1.8,4,.39,I)
 for x in [-9,9]:box(x,2,s*27-1,.75,4,.6,W)
 box(0,3.92,s*27-1,8,.9,.36,I)
 board(0 if s==1 else 1,0,3.49,s*27.45-1,4.85,s)
 for j in range(-3,4):post(s*10.8,j*7.6,6.3,.52)
 for j in range(-3,4):post(s*4.4,j*7.6,8,.42)
# gable facade and sky lights
setg('03_Bumbung_Dewan')
for s in [-1,1]:
 z=-1+s*31.8
 for j in range(-13,13):
  x=j*.84;X=x+.84
  def slope(t):return 10.76-abs(t)*.53
  face([(x,4.37,z),(X,4.37,z),(X,slope(X),z),(x,slope(x),z)],glass(),'Glass',orient=(0,0,s))
  box(x,(4.35+slope(x))*.5,z,.052,slope(x)-4.35,.13,G)
 for j in range(8):box(0,4.5+j*.78,z,min(21.9,(10.7-4.5-j*.78)*3.7),.055,.16,G)
 for x in [-7.95,0,7.95]:box(x,2.2+slope(x)/2,z,.26,slope(x)-4.4,.24,I)
 box(0,4.42,z,22,.34,.3,I)
 # side wings and hips
 a=s*11;b=s*26
 panel([(a,5.25,-33),(b,4.6,-33),(b,4.6,31),(a,5.25,31)],'f9faf4')
 box(b,4.21,-1,.22,.82,64,I)
 for k in [-33,31]:
  beam((a,4.86,k),(b,4.21,k),.21,I,h=.84)
  for h in range(4):beam((a,4.54+.2*h,k+.121),(b,3.89+.2*h,k+.121),.034,G)
 for j in [-30,-15,0,15,29]:tube((b-s*.3,0,j),(b-s*.3,4.4,j),.09,G)
gable(0,-1,22,64,5.1,10.99,W)
# transverse ridge with valleys
for s in [-1,1]:
 for t in [-1,1]:
  panel([(s*25.9,4.78,-1+10*t),(s*10.8,5.35,-1+10*t),(s*3.2,9.32,-1),(s*18,9.32,-1)],'f7fafa')
 panel([(s*25.9,4.78,-11),(s*25.9,4.78,9),(s*18,9.32,-1)],W)
 for j in [-33,31]:
  for h in range(5):beam((s*11,4.57+.135*h,j+.12),(0,10.46+.135*h,j+.12),.052,G)
# iconic projecting canopy 
setg('04_Serambi')
gable(0,36,16.6,10.5,4.57,8.95,W)
for s in [-1,1]:
 for h in range(6):
  beam((s*8.3,4.03+.122*h,41.36),(0,8.41+.122*h,41.36),.065,'c4d0d7')
 for j in [32,36,40.35]:
  post(6.36*s,j,4.99,.67)
  beam((6.36*s,4.8,j),(0,8.23,j),.2,I)
 for j in [33,37,40]:
  box(s*3.8,6.08,j,1.64,.13,.43,S);box(s*3.8,6,j,1.55,.05,.36,W,'Light')
truss(-6.1,6.1,3.61,40.52,1.26,18)
truss(-1.96,1.96,4.86,40.53,.48,10)
for s in [-1,1]:
 for j in range(3):box(s*(2.04+j*.16),5.239-.14*j,40.53,.22,.11,.1,I)
box(0,4.28,40.65,5.98,1.38,.2,I)
sign('name',0,4.28,40.76,5.75,1.19)
box(0,5.12,40.72,.39,.52,.15,G)
tube((0,10.8,30.5),(0,15.3,30.5),.044,D)
box(-1.28,1.34,40.9,.07,2.68,.08,S);box(-1.28,2.06,40.91,1.42,1.44,.08,I)
sign('bus',-1.28,2.06,40.96,1.38,1.4)
box(4.54,2.24,40.81,2.42,4,.15,D);sign('map',4.54,2.24,40.9,2.3,3.78)
for i in [-7.7,-5.53,-3.6,3.14,5.8,7.7]:
 tube((i,0,41),(i,.88,41),.092,D,'Steel');tube((i,.59,41),(i,.78,41),.094,Y)
# Ticket counters and passenger areas
setg('05_Dalaman')
for s in [-1,1]:
 for i in range(4):
  x=s*(7.5+i*3.65)
  box(x,1.92,15,3.65,3.84,4,I)
  box(x,2.24,17.02,3.35,1.96,.12,glass(),'Glass')
  box(x,.62,17.14,3.58,1.23,.39,T)
  box(x,1.2,17.31,3.62,.1,.75,W)
  box(x,3.49,17.14,3.65,.81,.24,N);sign('n'+str(i+(s==1)*4),x,3.49,17.28,.72,.72)
  for j in [-1,1]:box(x+j*1.19,2.24,17.14,.05,1.88,.1,I)
 board(2,s*13,4.06,19.3,5.3)
 for j in range(4):rail(s*(6+4*j),19,s*(6+4*j),23.3)
 for x in [7.5,14.1,19.3]:
  for j in range(9):seatrow(s*x,9-j*3.54,6,-1)
 for j in range(7):
  z=j*7.6-22.8
  truss(-10.8,10.8,4.62,z,1.12,18) if s==1 else None
  box(s*6,4.99,z+1,.48,.11,2.8,W,'Light')
  box(15.2*s,4.02,z+1,.48,.1,2.4,W,'Light')
 for x in range(1,5):
  box(s*x*1.44,.54,-20,.28,1.08,1.83,T);box(s*x*1.44,1.11,-20,.32,.09,1.86,S)
board(6,0,3.85,11,6);board(4,0,3.73,-20,4.6)
# connector over road
setg('06_Laluan')
gable(0,-41.7,9.6,17.8,4.24,6.37,'dce8e9')
for s in [-1,1]:
 for z in [-34,-49]:post(s*4,z,4.36)
 box(s*4,4,-41.5,.25,.5,15.4,I)
 for j in range(4):box(s*4.4,-.018,-35-4*j,.18,.035,3.7,Y)
 if s==1:
  for z in [-34,-49]:truss(-4,4,3.98,z,.73)
setg('07_Dermaga')
# retaining apron, concrete beams, piles, tide band
box(-50,-1.43,-81,202,2.8,.45,'c4c3b8','Concrete')
box(-50,-2.18,-81.26,202,1.1,.16,'68756a','Concrete')
for i in range(50):
 x=i*4-148
 box(x,-.31,-81.31,3.95,.59,.38,'cccfc9','Concrete')
 tube((x,-5.4,-81.43),(x,-.48,-81.43),.39,'929994','Concrete')
 if i%2==0:box(x,-1.14,-81.79,.7,2.5,.43,K)
 if i%3==0:bollard(x,-80.34)
 for j in range(4):box(x-1.5+j,.038,-81.08,.985,.086,.34,Y if j%2 else K)
for x in [-150.4,50.3]:rail(x,-51,x,-79.8)
for i in range(3):
 x=-76+i*49
 for a,b in [(-23,-4),(4,23)]:rail(x+a,-79,x+b,-79)
 for s in [-1,1]:
  xx=x+s*4
  box(xx,.9,-78.85,.105,1.8,.12,S)
  ring(xx,1.24,-78.97)
  box(x+16*s,-1.08,-81.97,.2,2.18,.12,A)
 for j in range(7):box(x+16,-j*.34,-82,.8,.068,.092,Y)
 for xx in [x+15.62,x+16.38]:box(xx,-1,-82,.064,2.58,.085,Y)
for x in [-129,-145]:
 box(x,-1.4,-83,1.48,4,1.4,S,'Concrete')
 box(x,.6,-83,1.5,.23,1.46,Y)
box(-137,.023,-78,11.7,.13,6.32,S,'Steel')
for j in range(27):box(-137,.1,-80.95+.225*j,11.5,.04,.064,D)
for x in [-143,-131]:box(x,.18,-77,.38,.41,8,Y)
for j in range(6):box(-137,.02,-55-j*3,.14,.05,1.6,W)
for j in [-1,1]:box(-137+j*5,.02,-63,.15,.045,23,Y)
setg('08_Balai_Jeti')
for i in range(24):
 x=-91+5.6*i
 for z in [-52,-74]:
  post(x,z,4.62)
  if i<23:
   box(x+2.8,4.11,z,5.6,.64,.35,T)
   truss(x,x+5.6,3.26,z,.73,6)
   if i in [0,1,5,6,10,11,15,16,19,20,21,22]:
    box(x+2.8,.5,z,5.6,1,.21,I)
    box(x+2.8,2.12,z,5.6,2.23,.12,glass(),'Glass')
    for k in range(5):box(x+.94+k*.93,2.14,z,.038,2.3,.18,G)
    box(x+2.8,2.85,z,5.6,.05,.18,G)
 if i%2==0:
  for z in [-58,-68]:post(x,z,6.22,.37)
  box(x,4.4,-63,.17,.26,22,I)
  for z in [-60,-66]:box(x,4.21,z,.37,.09,2.33,W,'Light')
for x in (-76,-27,22):
 for s in [-1,1]:
  rail(x+3.2*s,-66,x+3.2*s,-77)
  for j in range(3):seatrow(x+12*s,-58-j*4,8,-1)
 for z in [-72,-76]:board(7+int((x+76)/49),x,3.12,z,4.22,1 if z==-72 else -1)
 board(3,x,3.19,-79.7,5.44,-1)
 for xx in [x-3.4,x+3.4]:post(xx,-79.48,4.2,.29)
for x in [-109,-104,-98,-92]:
 for z in [-79,-73]:post(x,z,4.05,.31)
board('roro',-106,2.95,-73,3.75)
setg('09_Bumbung_Jeti')
hip(-76.3,-65.4,29.4,29.4,4.74,8.67,7.3,W)
hip(-9.1,-63,104.8,26.7,4.63,8.82,94,'dce6e6')
hip(-27.5,-63,24,30.2,4.74,9.69,2.2,'dae2e3')
for i in range(3):
 x=-76+49*i
 if i>0:hip(x,-77.5,43,5.1,4.14,5.32,40,'f0f3ec')
 gable(x,-77.3,8.4,5.68,4.12,5.82,'eaf4f4',G)
hip(-101,-76,19.8,8.4,4.1,5.5,17,I)
gable(-107.8,-63,5.3,18,3.92,4.79,I)
for z in [-69,-62,-55]:
 for x in [-110,-105.6]:post(x,z,3.9,.22)
# passenger ferry. Local offset makes it easy to move as a whole
def ferry():
 setg('Feri')
 stations=[(-20,.36),(-18,2.19),(-15,3.83),(-11,4.43),(16.8,4.43),(19,4.04)]
 for i in range(1,len(stations)):
  a,u=stations[i-1];b,v=stations[i]
  face([(a,.48,-u),(a,.48,u),(b,.48,v),(b,.48,-v)],I)
  for s in [-1,1]:
   for h,y,t,d,col in [(-3.5,-2.44,.6,.93,R),(-2.44,-1.24,.93,1,N),(-1.24,-1.06,1,1,A),(-1.06,.48,1,1,W)]:
    face([(a,h,s*u*t),(b,h,s*v*t),(b,y,s*v*d),(a,y,s*u*d)],col,orient=(0,0,s))
   for y in [-.77,.5]:beam((a,y,u*s),(b,y,v*s),.125,D if y<0 else W)
   if not (i==5 and s==1):rail(a,s*u,b,s*v,.48,.87,W)
 for x,w in stations[::5]:
  box(x,-1.45,0,.1,3.84,w*2,N)
  box(x,-.28,0,.13,1.52,w*2,W)
 for j in [-1,1]:
  box(1.7,1.75,3.55*j,28.6,2.54,.15,W)
  box(2,2.04,3.65*j,26.9,1.34,.06,N)
  for i in range(17):
   x=-10.72+1.56*i
   box(x,2.07,3.69*j,1.43,1.14,.067,'28506a','Glass')
   box(x,-.2,4.437*j,1.03,.54,.058,D,'Glass')
  box(1,1.1,3.65*j,27,.18,.08,R)
  sign('ship',-3,.77,j*3.70,5.48,.59,j)
  ring(16,1.27,j*3.99,.31)
  for x in [-6,-3,4,7,10]:
   tube((x-1.2,3.57,2.88*j),(x+1.2,3.57,2.88*j),.39,'f5f1de',n=12)
   for X in [x-.69,x+.69]:tube((X-.058,3.57,2.88*j),(X+.058,3.57,2.88*j),.404,D,n=12)
  for x in [-9,-6,10,13]:tube((x,-1.57,j*4.59),(x,-.48,j*4.59),.22,K)
  rail(-12,3.72*j,16,3.72*j,3.15,.72,W)
 box(1.7,3.09,0,30.8,.24,7.79,W)
 box(1.7,3.19,0,30.89,.12,7.88,R)
 box(-12.65,1.8,0,.13,2.55,7.2,W);box(-12.77,2.04,0,.19,1.21,6.8,D,'Glass')
 box(15.85,1.8,0,.2,2.54,7.2,W);box(16,1.89,0,.19,1.6,6.8,D,'Glass')
 box(-9.25,4.3,0,6.7,2.17,5.94,W)
 box(-9.86,4.71,0,5.87,1.04,6.05,'24455e','Glass')
 box(-9.44,5.44,0,7.26,.19,6.48,W)
 for i in range(7):box(-12.82,4.72,i-.0-3,.08,1.14,.078,W)
 for j in [-1,1]:
  for i in range(5):box(-12.55+i*1.35,4.7,j*3.04,.088,1.11,.098,W)
  box(12,4.34,1.39*j,2.45,2.2,1.1,R);box(12,5.23,1.39*j,2.52,.57,1.14,D)
  box(12,4.57,1.39*j,2.48,.24,1.13,W)
  tube((-10,5.58,1.9*j),(-10,5.97,1.9*j),.36,I,n=12)
 tube((-7,5.4,0),(-7,8.7,0),.076,W)
 box(-7,7.21,0,.18,.19,3.34,W);box(-7,6.33,0,.34,.25,2.15,S)
 for x in [-1,3,7]:
  box(x,3.52,0,3.12,.59,2.56,G)
  for i in range(6):box(x-1.12+i*.44,3.83,0,.17,.033,2.19,S)
ferry()
for (g,m),data in groups.items():
 if g=='Feri':data[0][:]=[add(p,(-76,0,-87.15)) for p in data[0]]
# street furniture and optional scenery
def palm(x,y,z,H):
 dx=random.uniform(-1.4,1.4);p=(x,y,z)
 for i in range(1,9):
  b=(x+dx*(i/8)**1.6,y+H*i/8,z);tube(p,b,.24-.013*i,random.choice(['8a7256','87735d','9f886a']),n=7,r2=.21-.013*i);p=b
 for j in range(14):
  t=j*2.4;u=(cos(t),0,sin(t));v=(-sin(t),0,cos(t));l=random.uniform(2.7,4.55);h=(j/14)*3-.35
  def leaf(f):return add(add(p,mul(u,f*l)),(0,(h+2)*f-3.2*f*f,0))
  c=random.choice(['43703d','648839','608534','2f694a','759b43','37603e'])
  for i in range(6):
   a=leaf(i/6);b=leaf((i+1)/6)
   for s in [-1,1]:
    edge=add(leaf((i+.66)/6),mul(v,s*(.19+.34*sin(pi*i/6))))
    face([a,b,add(edge,(0,-.29,0)),add(add(edge,mul(u,-.42)),(0,-.18,0))],c,'Leaves',orient=(0,1,0))
def car(x,z,c):
 box(x,.6,z,1.84,.76,4.35,c);box(x,1.057,z+.21,1.69,.71,2.63,D,'Glass')
 box(x,1.452,z+.21,1.73,.13,2.42,c)
 for s in [-1,1]:
  box(x,.43,z+s*2.15,1.8,.19,.13,D)
  box(x,.55,z+s*2.2,.47,.16,.05,K)
  for j in [-1,1]:
   box(x+j*.62,.77,z+s*2.18,.51,.2,.05,R if s==1 else W)
   tube((x+j*.77,.27,z+s*1.37),(x+j*.954,.27,z+s*1.37),.34,K)
   tube((x+j*.953,.27,z+s*1.37),(x+j*.96,.27,z+s*1.37),.18,G)
  for k in [-1.05,.21,1.49]:box(x+s*.83,1.14,z+k,.06,.58,.089,c)
setg('Landskap')
for x,z in [(-31,48),(-21,48),(-15,48),(20,48),(28,48),(-32,-24),(32,-24),(32,6),(-32,12),(-121,-52),(-114,-52),(47,-54),(-49,-51),(-40,-51)]:
 box(x,.12,z,2.8,.56,2.7,G,'Concrete');box(x,.42,z,2.52,.13,2.51,'627340')
 palm(x,.45,z,random.uniform(5.4,9.2))
setg('Kenderaan')
for i,x in enumerate([-21,-16.9,-12.6,12.6,21.5,-30,30]):
 car(x,35 if i<5 else i*4-18,[W,'b8422c',G,W,N,B,W][i])
box(0,1.28,46,11,2.24,2.72,W)
box(0,2.01,46,11.09,1.37,2.78,'233c4c','Glass')
box(0,2.78,46,11.18,.22,2.82,W);box(0,3,46,6,.3,2,I)
box(0,.74,46,11.07,.84,2.75,T)
box(0,1.23,46,11.09,.14,2.79,A)
for s in [-1,1]:
 for i in range(9):box(-5.38+1.34*i,2,46+s*1.4,.067,1.38,.05,D)
 for x in [-3.5,3.5]:
  tube((x,.42,46+s*1.18),(x,.42,46+s*1.46),.54,K,n=12)
  tube((x,.42,46+s*1.46),(x,.42,46+s*1.47),.32,S)
for (g,m),data in groups.items():
 if g=='Kenderaan':data[0][:]=[add(p,(-12.2,0,0)) if p[2]>43 else p for p in data[0]]
setg('05_Dalaman')
for z in [-22.8,-15.2,-7.6,0,7.6,15.2,22.8]:
 for x in [-4.4,4.4]:
  beam((x,7.8,z),(0,10.5,z),.21,G)
 for s in [-1,1]:
  beam((0,10.55,z),(10.82*s,4.79,z),.19,I)
  beam((10.82*s,4.8,z),(22.84*s,4.18,z),.19,I)
  beam((4.4*s,4.8,z),(0,10.55,z),.12,G)
  beam((4.4*s,4.8,z),(8*s,6.31,z),.12,G)
  for x,y in [(6,4.99),(15.2,4.02)]:
   for dz in [-.85,.85]:beam((s*x,y,z+1+dz),(s*x,7.8 if x==6 else 4.91,z+1+dz),.025,S)
 for x in [-17,17]:
  box(x,2.8,z,.14,.12,.46,S)
  tube((x,2.81,z),(x,4.54,z),.026,S)
  tube((x,2.76,z),(x,2.93,z),.17,G)
  for j in range(3):
   ang=j*pi*2/3
   box(x+.63*cos(ang),2.81,z+.63*sin(ang),1.13,.043,.17,D,angle=ang)
for z in [-12,-6,0,6,12,18,24]:
 for x in [-2,2]:box(x,.013,z,.054,.018,5.89,'daa752')
for x in [-4,4]:
 box(x,1.25,25.9,.32,2.5,.54,I)
 box(x,1.18,26.2,.68,.92,.19,R);box(x,1.18,26.31,.52,.69,.05,N)
 box(x,2.19,26.24,.31,.31,.09,R)
setg('02_Dewan')
for s in [-1,1]:
 for j in [-28,-19,-10,0,10,19,28]:
  box(s*22.48,3.78,j,.51,.56,1.59,I)
  for k in range(5):box(s*22.21,3.63+.048*k,j,.04,.021,1.48,D)
 for j in [-30,-23,-16,-9,-2,5,12,19,26]:
  box(s*24.36,4.03,j,.45,.16,2.5,W,'Light')
 for z in [-28,26]:
  truss(-3,3,2.97,z+.22,.61,9) if s==1 else None
  for x in [8,14,20]:box(s*x,3.54,z+.43,.42,.26,.56,G)
setg('07_Dermaga')
for x in [-76,-27,22]:
 for s in [-1,1]:
  for y in [1.98,2.31]:box(x+s*3.4,y,-79.48,.305,.15,.305,A)
 for i in range(12):box(x+(-1)**i*1.6,.014,-53-i*2,.11,.024,1.95,Y)
 for z in [-75,-53]:
  box(x,4.06,z,4,.07,.35,W,'Light')
for j in range(12):
 x=-146.8+j*1.75
 box(x,.017,-73.2,1.19,.03,.32,Y,angle=.54)
for i in range(3):
 x=-144+6*i
 for z in [-58,-67]:
  tube((x,.0,z),(x,.88,z),.19,R,r2=.044)
  tube((x,.38,z),(x,.55,z),.135,W,r2=.101)
  box(x,.048,z,.48,.09,.48,K)
# refined entrances, indicators and gangway
setg('04_Serambi')
for x in [3.54,5.5]:box(x,1.85,40.73,.094,3.7,.12,S)
for s in [-1,1]:
 for z in [33,37,40]:
  for x in [3.25,4.25]:beam((s*x,6.04,z),(s*x,8.87-.53*x,z),.025,S)
setg('05_Dalaman')
for s in [-1,1]:
 for x in [2.9,6.1]:
  box(s*x,1.45,26.14,1.6,2.88,.09,glass(),'Glass')
  for k in [-.78,.78]:box(s*x+k,1.47,26.23,.065,2.93,.08,S)
  for h in [.13,1.1,2.84]:box(s*x,h,26.25,1.62,.065,.08,I)
 for i in range(4):
  x=s*(7.5+i*3.65)
  box(x+.54,1.57,17.26,.62,.47,.12,K)
  box(x+.54,1.34,17.26,.06,.28,.07,D)
  box(x-.47,1.71,17.2,.06,.76,.055,S)
  box(x-.47,2.06,17.21,.72,.075,.09,I)
  box(x-.91,1.71,17.2,.06,.76,.055,S)
  box(x-.4,1.52,17.52,.34,.55,.065,I)
  sign('n'+str(i+(s==1)*4),x-.4,1.52,17.555,.31,.31)
 for x in [-6,6]:
  for z in [-19,10]:
   tube((x,0,z),(x,.9,z),.26,D,'Steel',n=10)
   tube((x,.9,z),(x,.97,z),.28,T,n=10)
   tube((x,.971,z),(x,.981,z),.19,K,n=10)
 for j in range(3):
  x=s*(8.2+j*4.45)
  box(x,2.88,25.8,2.56,.72,.14,D)
  sign(11,x,2.88,25.72,2.4,.6,-1)
for s in [-1,1]:
 x=s*4.4
 tube((x,3.34,7.8),(x,3.34,8.04),.47,D,n=24)
 tube((x,3.34,8.04),(x,3.34,8.08),.415,W,n=24)
 for i in range(12):
  a=i*pi/6
  box(x+.346*cos(a),3.34+.346*sin(a),8.09,.043,.043,.02,D)
 for a,l in [(pi/6,.3),(pi*.85,.23)]:
  beam((x,3.34,8.12),(x+l*cos(a),3.34+l*sin(a),8.12),.045,D)
setg('07_Dermaga')
for x in [-144,-116,-59,-8,36]:
 box(x,.77,-78.5,.62,1.53,.63,'ad3724')
 box(x,1.62,-78.5,.76,.25,.72,R)
 box(x,1.07,-78.17,.34,.45,.05,W)
for x in [-76,-27,22]:
 for j in range(5):
  box(x-2.5+j*1.25,.045,-78,1.19,.09,.4,'daa44e')
 for xx in [-1,1]:
  box(x+3*xx,.59,-74.5,.14,1.18,.14,S)
  box(x+3*xx,.97,-74.5,.24,.32,.24,T)
setg('Feri')
# short shore brow stowed on the ferry at its aft rail
beam((-58.5,.09,-80.6),(-58.5,.55,-83.3),1.64,I,'Steel',.12)
for s in [-1,1]:
 x=-58.5+s*.79
 for z,h in [(-80.65,.08),(-83.3,.53)]:box(x,h+.5,z,.062,1,.062,S)
 for h in [.5,1]:beam((x,h+.07,-80.65),(x,h+.54,-83.3),.062,Y)
setg('Collision')
for x,y,z,w,h,d in [(0,-.35,8,68,.41,84),(0,-.1,-1,51,.2,64),(0,-.1,36,17,.2,10),(0,-.1,-41.5,9,.2,17),(-50,-.4,-57.5,202,.55,47),(-50,-.22,-65.5,202,.44,31)]:box(x,y,z,w,h,d,W)
for s in [-1,1]:
 for z in [-28,26]:box(15*s,2,z,15.9,4,.42,W)
 for z in [-15.5,13]:box(22.8*s,2,z,.37,4,24,W)
 box(12.98*s,2,15,14.62,4,4,W)
 for x in [7.5,14.1,19.3]:
  for j in range(9):box(x*s,.46,9-j*3.54,3.8,.92,.56,W)
 for j in range(7):
  for x in [4.4,10.8]:box(s*x,2,(j-3)*7.6,.53,4,.53,W)
 for z in [32,36,40.35]:box(s*6.36,2,z,.74,4,.74,W)
 for i in range(24):
  if s<0:continue
  for z in [-52,-74]:box(-91+5.6*i,2,z,.54,4,.54,W)
  if i in [0,1,5,6,10,11,15,16,19,20,21,22]:
   for z in [-52,-74]:box(-88.2+5.6*i,1.64,z,5.6,3.28,.22,W)
for s in [-1,1]:
 for x in [2.9,6.1]:box(x*s,1.45,26.14,1.6,2.88,.24,W)
for x in [-76,-27,22]:
 for signSide in [-1,1]:
  box(x+13.5*signSide,.52,-79,19,1.04,.12,W)
  for z in [-58,-62,-66]:box(x+12*signSide,.46,z,5.04,.92,.56,W)
  box(x+3.2*signSide,.54,-71.5,.12,1.08,11,W)
for (g,m),data in groups.items():
 if g=='04_Serambi':data[0][:]=[(x,y-max(0,y-4.9)*.16 if y<10 else y,z) for x,y,z in data[0]]
from bake import bake
bake()
write('web/Kuala-Perlis.glb',lambda g:g!='Collision')
write('web/Terminal.glb',lambda g:g[0].isdigit())
write('web/Collision.glb',lambda g:g=='Collision')
for (g,m),data in groups.items():
 if g=='Feri':data[0][:]=[add(p,(76,2.05,87.15)) for p in data[0]]
write('web/Feri.glb',lambda g:g=='Feri')
