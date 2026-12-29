"""Ray-traced ambient occlusion for the static parts. Repeatable Fibonacci samples."""
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from geometry import groups,encode
from embreex.rtcore_scene import EmbreeScene
from embreex.mesh_construction import TriangleMesh
def bake():
 scene=EmbreeScene()
 mesh=[]
 for (g,m),(p,n,c,u,i) in groups.items():
  if g in ['Collision','Feri','Landskap','Kenderaan']:continue
  mesh.append(TriangleMesh(scene,np.array(p,'f')[np.array(i).reshape(-1,3)]))
 def shade(x,normal,rays,ground=False):
  ao=np.zeros(len(x),'f')
  for j in range(rays):
   a=2.39996323*j;r=np.sqrt((j+.5)/rays)
   d=np.array([np.cos(a)*r,np.sqrt(1-r*r),np.sin(a)*r],'f')
   if not ground:
    d[1]=2*(j+.5)/rays-1
    d[[0,2]]*=np.sqrt(1-d[1]**2)/r
    mask=np.where(normal@d>0)[0]
    if not len(mask):continue
    v=x[mask]
   else:v=x
   hit=scene.run(v,np.broadcast_to(d,v.shape).copy(),query='DISTANCE')
   if ground:ao+=1/(1+hit*.45)
   else:ao[mask]+=2/(1+hit*1.6)
  return np.clip(1-1.09*ao/rays,.32,1)
 # The apron uses a dedicated occlusion texture over its existing tiled surfaces.
 a=np.ones((1340,2048),'f')
 for k in range(0,1340,100):
  z,x=np.mgrid[k:min(k+100,1340),:2048];z=(z+.5)/10-83;x=(x+.5)/10-152
  use=((abs(x)<34.1)&(z<50.1)|(z<-33.9))&(z>-81.4)&(x<51.1)
  y=np.where((z<=-50)|((abs(x)<4.5)&(z<-33))|((abs(x)<25.51)&(z>=-33)&(z<31))|((abs(x)<8.51)&(z>=31)&(z<=41.25)),.03,-.08)
  pts=np.stack([x[use],y[use],z[use]],axis=1).astype('f')
  a[k:k+100][use]=shade(pts,None,32,True)
 im=Image.fromarray(np.uint8(gaussian_filter(a,.96)*255))
 encode('AO',im)
 # Weight at the corners of props and structural steel
 for (g,m),data in groups.items():
  if g in ['Collision','01_Podium','Feri','Kenderaan','Landskap'] or m in ['Metal','Signs','Light']:continue
  p,n,c,u,i=data
  n=np.asarray(n,'f');p=np.asarray(p,'f')
  factor=shade(p+n*.026,n,40)
  cols=np.array(c);cols[:,:3]=np.round(cols[:,:3]*(.12+.88*factor[:,None]))
  data[2]=cols.tolist()
