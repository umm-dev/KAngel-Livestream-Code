from rig import *
from PIL import ImageDraw
def align(f,t):
 x=np.cross(f,t);k=x/(np.linalg.norm(x)+1e-10);c=np.dot(f,t)/(np.linalg.norm(f)*np.linalg.norm(t));s=np.sqrt(max(0,1-c*c));u,v,w=k;K=np.array([[0,-w,v],[w,0,-u],[-v,u,0]])
 return ident+s*K+(1-c)*K@K
def axis(ang,d):
 u,v,w=d/np.linalg.norm(d);a=ang*pi/180;K=np.array([[0,-w,v],[w,0,-u],[-v,u,0]])
 return ident+sin(a)*K+(1-cos(a))*K@K
def gesture(side='R',amt=1.,wave=0,pose=1):
 si=-1 if side=='R' else 1;d=0 if si==-1 else 38
 a=12+d;b=17+d;c=24+d
 av=pt[b]-pt[a];bv=pt[c]-pt[b];cv=pt[39+d]-pt[c]
 m=amt
 tar=np.array([si*(.48+.55*m),-2.55+.45*m,-.34-1.4*m])
 if pose==2:tar+=np.array([si*-.5,.30,-.5])*m
 if pose==3:tar+=np.array([si*.64,.5,.08])*m
 if pose==4:tar+=np.array([-si*.59,.65,-.65])*m
 A=align(av,tar)
 ang=m*154*pi/180
 bvec=np.array([si*(.4-.44*m),-2.2*cos(ang),-.25-2.05*sin(ang)])
 hvec=np.array([si*(.45+.8*wave*m),-cos(m*3.05)*2,-.35-1.9*sin(m*3.05)])
 if pose==2:
  bvec[0]-=si*.72*m;hvec[0]-=si*1.10*m
 if pose==3:
  bvec[0]+=si*.86*m; bvec[1]-=.7*m;hvec[0]+=si*2*m;hvec[1]-=1.33*m
 if pose==4:
  bvec[0]-=si*.58*m; bvec[1]-=.17*m;hvec[0]-=si*1.22*m;hvec[2]+=m*.55
 R=align(A@bv,bvec)@A
 H=axis(si*(88 if pose!=4 else -65)*m,hvec)@align(R@cv,hvec)@R
 mods={a:A,b:A.T@R,c:R.T@H}
 for ii,k in enumerate([31,35,39,43]):
  bent=(pose==2 and ii<2) or (pose==4 and ii<3)
  for j in range(3):
   mods[k+j+d]=rot(0,0,si*(62 if bent else 7)*(m if bent else 1))@axis((ii-1.5)*(10 if pose==2 else 5)*m, np.array([-.6*si,.8,0])) if not j else rot(0,0,si*(66 if bent else 5))
 return mods
if __name__=='__main__':
 sheet=Image.new('RGB',(1290,3*284),'#584771')
 for i in range(9):
  m=[0,.4,.8,1,1,1,1,1,1][i];p=[1,1,1,1,1,2,3,4,2][i]
  ar=gesture('R',m,(-1)**i,p)
  if i>=6:ar.update(gesture('L',1,.4,p))
  ex=[{0:1},{1:1,24:.6},{2:1,33:1},{9:.9},{8:.8,18:.6},{6:1,29:1},{38:1},{42:.7,44:1},{37:1,14:.6}][i]
  x=render(430,284,48,arm=ar,expr=ex,head=(0,5,-6))
  sheet.paste(x,(430*(i%3),284*(i//3)),x)
 sheet.save('poses.png')
