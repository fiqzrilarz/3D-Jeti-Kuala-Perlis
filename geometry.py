"""Parametric mesh tools. Right handed, Y up, metres."""
import numpy as np, math, random, struct, json, io, os
from math import pi,sin,cos,sqrt,hypot
from collections import defaultdict
from PIL import Image, ImageDraw, ImageFont
random.seed(29)
rng=np.random.default_rng(15)
textures={}
def encode(name,im,fmt='JPEG'):
 b=io.BytesIO();im.save(b,fmt,quality=92);textures[name]=(b.getvalue(),fmt.lower())
def texture(name,base,scale):
 n=512
 noise=sum(np.array(Image.fromarray(rng.normal(0,w,(s,s)).astype('f')).resize((n,n),Image.Resampling.BICUBIC)) for s,w in [(8,3),(32,2),(96,3),(512,scale)])
 a=np.clip(np.array(base)[None,None,:]+noise[:,:,None],0,255).astype('uint8')
 im=Image.fromarray(a);d=ImageDraw.Draw(im)
 if name=='Metal':
  for i in range(0,n,32):
   d.line((i,0,i,n),fill='#8e9ba1',width=3);d.line((i+2,0,i+2,n),fill='#f9fcf9',width=2)
  for i in [6,127,256,390]:
   for j in range(0,n,32):d.ellipse((j+1,i,j+3,i+2),fill='#78858a')
 if name=='Tiles':
  for i in range(0,n,128):
   d.line((i,0,i,n),'#999890',2);d.line((0,i,n,i),'#999890',2)
 if name=='Pavers':
  for j in range(0,n,32):
   d.line((0,j,n,j),'#575b60',2)
   for i in range((j//32%2)*32,n,64):
    d.line((i,j,i,j+32),'#585c5e',2);d.line((i+2,j+2,i+63,j+2),'#adaead',1)
 encode(name,im)
texture('Concrete',[209,205,193],9);texture('Metal',[226,231,229],3);texture('Tiles',[230,226,213],4);texture('Pavers',[142,144,144],9);texture('Road',[101,105,108],12)
atlas=Image.new('RGB',(2048,2048),'#133b70');draw=ImageDraw.Draw(atlas)
regions={}
def label(k,x,y,w,h,lines,bg='#134786',fg='white',serif=False):
 regions[k]=((x+2)/2048,(y+2)/2048,(x+w-2)/2048,(y+h-2)/2048)
 draw.rectangle((x,y,x+w-1,y+h-1),bg)
 draw.rectangle((x+6,y+6,x+w-7,y+h-7),outline=fg,width=3)
 for j,line in enumerate(lines):
  font='/usr/share/fonts/truetype/dejavu/DejaVu'+('Serif' if serif else 'SansCondensed')+'-Bold.ttf'
  f=ImageFont.truetype(font,100)
  f=ImageFont.truetype(font,int(min((w-36)*100/f.getlength(line),(h-28)/len(lines)*1.04)))
  draw.text((x+w/2,y+14+(h-28)/len(lines)*(j+.5)),line,font=f,fill=fg,anchor='mm')
label('name',0,0,1536,320,['TERMINAL  FERI','KUALA  PERLIS'],'#163e79','#fffbe7',True)
label('bus',1536,0,512,512,['RUANG MENURUN','DAN','MENGAMBIL PENUMPANG','━━━━━━','BAS SAHAJA'])
for i,t in enumerate(['PELEPASAN   ↑','KETIBAAN   ↓','KAUNTER TIKET','KUALA PERLIS','LANGKAWI','←   KELUAR','BALAI MENUNGGU','PINTU   01','PINTU   02','PINTU   03','SELAMAT DATANG','KUALA PERLIS   •   LANGKAWI']):
 label(i,i%2*768,320+i//2*160,768,160,[t],['#173b59','#097272','#1d4673'][i%3])
label('map',1536,512,512,768,[' '],'#71bfd1','#186277')
for j in range(8):
 draw.line([(1547,540+j*90),(2036,540+j*90)],'#94d3de',1)
draw.polygon([(1580,520),(2040,520),(2040,1270),(1910,1230),(1800,1060),(1790,854),(1660,750)],'#bfd38b')
for j in range(14):
 a,b=random.randint(1730,2020),random.randint(560,1180)
 draw.line([(1890,920),(a,b)],'#ffffd4',6);draw.ellipse((a-8,b-8,a+8,b+8),'#c54f32')
for j in range(11):
 a,b=random.randint(1830,1960),random.randint(570,1080)
 draw.ellipse((a-13,b-13,a+13,b+13),'#428067',outline='#ffffff',width=3)
 draw.line([(a+17,b-5),(a+60,b-5)],'#244b54',5)
 draw.line([(a+17,b+4),(a+44,b+4)],'#244b54',3)
draw.text((1670,1150),'PERLIS',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',58),fill='#21455c')
for i,t in enumerate(['01','02','03','04','05','06','07','08']):label('n'+str(i),i*256,1280,256,256,[t],'#0c5b69')
label('ship',0,1536,1536,256,['SELAT   EXPRESS'],'#f8f6ea','#123955')
label('roro',0,1792,768,192,['RO-RO   ↓'],'#ecad32','#192938')
encode('Signs',atlas,'PNG')
mats={'Paint':(.67,.05,0),'Glass':(.21,.34,0),'Steel':(.38,.42,0),'Metal':(.57,.20,5.6),'Tiles':(.5,0,2.4),'Pavers':(.95,0,2.4),'Road':(.93,0,5),'Concrete':(.94,0,5),'Signs':(.63,0,1),'Leaves':(.86,0,0),'Light':(.4,0,0)}
def rgb(col):
 if type(col)!=str:return col
 return tuple(round(((int(col[i:i+2],16)/255+.055)/1.055)**2.4*255) for i in (0,2,4))
# Linear vertex colours, four bytes per point
groups=defaultdict(lambda: [[],[],[],[],[]])
group='Base'
def setg(name):
 global group
 group=name
def sub(a,b):return (a[0]-b[0],a[1]-b[1],a[2]-b[2])
def add(a,b):return (a[0]+b[0],a[1]+b[1],a[2]+b[2])
def mul(a,k):return (a[0]*k,a[1]*k,a[2]*k)
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def dot(a,b):return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
def norm(a):return mul(a,1/max(sqrt(dot(a,a)),1e-10))
def face(pts,col,mat='Paint',uv=None,orient=None):
 p=pts[0];n=norm(cross(sub(pts[1],p),sub(pts[2],p)))
 if dot(n,n)<.9:return
 if orient and dot(n,orient)<0:
  pts=pts[::-1];n=mul(n,-1)
  if uv:uv=uv[::-1]
 pos,nor,colors,coords,idx=groups[group,mat];i=len(pos)
 pos.extend(pts);nor.extend([n]*len(pts));colors.extend([(*rgb(col),255)]*len(pts))
 scale=mats[mat][2]
 if scale:
  if uv is None:
   u=norm(cross(n,(0,1,0))) if abs(n[1])<.9999 else (1,0,0)
   v=cross(n,u)
   uv=[(dot(a,u)/scale,dot(a,v)/scale) for a in pts]
  coords.extend(uv)
 for j in range(1,len(pts)-1):idx.extend([i,i+j,i+j+1])
def block(c,u,v,w,col,mat='Paint'):
 # basis half-vectors
 a,b,d,e=[add(c,add(mul(u,i),mul(v,j))) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
 q=[sub(p,w) for p in (a,b,d,e)]+[add(p,w) for p in (a,b,d,e)]
 for ids in [(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]:face([q[k] for k in ids],col,mat)
def box(x,y,z,w,h,d,col,mat='Paint',angle=0):
 a,b=cos(angle),sin(angle)
 block((x,y,z),(w*a/2,0,w*b/2),(0,h/2,0),(-d*b/2,0,d*a/2),col,mat)
def basis(a,b):
 u=norm(sub(b,a));v=norm(cross((0,1,0) if abs(u[1])<.99 else (0,0,1),u));w=cross(u,v)
 return v,w
def beam(a,b,r,c,m='Paint',h=None):
 v,w=basis(a,b);block(mul(add(a,b),.5),mul(v,r/2),mul(w,(h or r)/2),mul(sub(b,a),.5),c,m)
def tube(a,b,r,c,m='Paint',n=8,r2=None,cap=True):
 v,w=basis(a,b)
 poly=[add(mul(v,cos(i*2*pi/n)),mul(w,sin(i*2*pi/n))) for i in range(n)]
 A=[add(a,mul(o,r)) for o in poly];B=[add(b,mul(o,r2 or r)) for o in poly]
 for i in range(n):face([A[i-1],A[i],B[i],B[i-1]],c,m)
 if cap:face(A[::-1],c,m);face(B,c,m)
def sign(k,x,y,z,w,h,s=1):
 u,v,U,V=regions[k];a=x-w*s/2;b=x+w*s/2
 face([(a,y-h/2,z),(b,y-h/2,z),(b,y+h/2,z),(a,y+h/2,z)],'ffffff','Signs',[(u,V),(U,V),(U,v),(u,v)])
def write(path,include):
 data=bytearray()
 doc=dict(asset={'version':'2.0','generator':'Kuala Perlis | procedural kit'},scene=0,scenes=[{'nodes':[]}],nodes=[],meshes=[],accessors=[],bufferViews=[],materials=[],textures=[],images=[])
 def raw(s):
  off=len(data);data.extend(s);data.extend(b'\0'*(-len(data)%4))
  doc['bufferViews'].append(dict(buffer=0,byteOffset=off,byteLength=len(s)));return len(doc['bufferViews'])-1
 def acc(a,kind,dt):
  t=np.asarray(a,dtype=dt)
  obj=dict(bufferView=raw(t.tobytes()),componentType={'f':5126,'B':5121,'I':5125,'H':5123}[dt],count=len(a),type=kind)
  doc['bufferViews'][-1]['target']=34963 if kind=='SCALAR' else 34962
  if dt=='B':obj['normalized']=True
  if kind=='VEC3':obj.update(min=t.min(axis=0).tolist(),max=t.max(axis=0).tolist())
  doc['accessors'].append(obj);return len(doc['accessors'])-1
 ids={};nodes={};tris=0
 for (g,m),(pos,nor,cols,uv,idx) in groups.items():
  if not include(g):continue
  if g not in nodes:
   nodes[g]=len(nodes);doc['nodes'].append(dict(name=g,mesh=nodes[g]));doc['meshes'].append(dict(name=g,primitives=[]));doc['scenes'][0]['nodes'].append(nodes[g])
  key=m+('_Floor' if g=='01_Podium' else '')
  if key not in ids:
   ids[key]=len(ids);rough,metal,s=mats[m];pbr=dict(roughnessFactor=rough,metallicFactor=metal)
   mat=dict(name=key,pbrMetallicRoughness=pbr,doubleSided=m in ['Metal','Leaves'])
   if m=='Light':mat.update(emissiveFactor=[.85,.75,.5])
   if s:
    binary,fmt=textures[m];ti=len(doc['textures'])
    doc['images'].append(dict(name=m,bufferView=raw(binary),mimeType='image/'+fmt));doc['textures'].append(dict(source=ti));pbr['baseColorTexture']=dict(index=ti)
   if g=='01_Podium':
    if 'aoindex' not in locals():
     binary,fmt=textures['AO'];aoindex=len(doc['textures'])
     doc['images'].append(dict(name='GroundAO',bufferView=raw(binary),mimeType='image/jpeg'));doc['textures'].append(dict(source=aoindex))
    mat['occlusionTexture']=dict(index=aoindex,texCoord=int(bool(s)))
   doc['materials'].append(mat)
  at=dict(POSITION=acc(pos,'VEC3','f'),NORMAL=acc(nor,'VEC3','f'),COLOR_0=acc(cols,'VEC4','B'))
  if g=='01_Podium':at['TEXCOORD_1' if uv else 'TEXCOORD_0']=acc([((x+152)/204.8,(z+83)/134) for x,y,z in pos],'VEC2','f')
  if uv:at['TEXCOORD_0']=acc(uv,'VEC2','f')
  doc['meshes'][nodes[g]]['primitives'].append(dict(attributes=at,indices=acc(idx,'SCALAR','H' if len(pos)<65535 else 'I'),material=ids[key]))
  tris+=len(idx)//3
 if not doc['images']:del doc['textures'],doc['images']
 doc['buffers']=[dict(byteLength=len(data))]
 js=json.dumps(doc,separators=(',',':')).encode();js+=b' '*(-len(js)%4)
 open(path,'wb').write(struct.pack('<4s4I',b'glTF',2,28+len(js)+len(data),len(js),0x4e4f534a)+js+struct.pack('<II',len(data),0x004e4942)+data)
 print(path,tris,'triangles',len(nodes),'nodes',len(data))
