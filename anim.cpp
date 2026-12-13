#include <cmath>
#include <algorithm>
#include <vector>
#include <cstdint>
using namespace std;
struct Point {float x,y,z,nx,ny,nz,u,v;};
struct Face {int a,b,c,m;};
struct Mat {int w,h; unsigned char* data;};
static vector<Mat> texture;
static vector<Point> P;
static vector<float> Z;
static vector<int> id;
extern "C" void mats(int m,int w,int h,unsigned char* data) {
 if(m>=texture.size())texture.resize(m+1);
 texture[m]={w,h,data};
}
inline unsigned char col(float x){return (unsigned char)min(255.f,max(0.f,x));}
extern "C" void draw(int w,int h,unsigned char *pix,int n,const Point* vs,const int* bn,const float* wt,const float* mt,int l,const Face* faces,float scale,float dx,float dy,float light,float blush){
 int area=w*h;Z.assign(area,1000.f);id.resize(area);P.resize(n);
 for(int i=0;i<n;i++){
  auto &p=vs[i];float x=0,y=0,z=0,nx=0,ny=0,nz=0;
  for(int k=4*i;k<4*i+4;k++){
   float a=wt[k];if(!a)continue;const float *u=mt+12*bn[k];
   x+=a*(u[0]*p.x+u[1]*p.y+u[2]*p.z+u[3]);y+=a*(u[4]*p.x+u[5]*p.y+u[6]*p.z+u[7]);z+=a*(u[8]*p.x+u[9]*p.y+u[10]*p.z+u[11]);
   nx+=a*(u[0]*p.nx+u[1]*p.ny+u[2]*p.nz);ny+=a*(u[4]*p.nx+u[5]*p.ny+u[6]*p.nz);nz+=a*(u[8]*p.nx+u[9]*p.ny+u[10]*p.nz);
  }
  float zoom=scale/(1.f+z*.018f);
  P[i]={x*zoom+dx,(16.7f-y)*zoom+dy,z,nx,ny,nz,p.u,p.v};
 }
 for(int fi=0;fi<l;fi++){
 auto &f=faces[fi];int m=f.m;if(m==39&&blush<.01f)continue;
 auto &a=P[f.a],&b=P[f.b],&c=P[f.c];
 float x0=min({a.x,b.x,c.x}),x1=max({a.x,b.x,c.x}),y0=min({a.y,b.y,c.y}),y1=max({a.y,b.y,c.y});
 if(x1<0||x0>=w||y1<0||y0>=h)continue;
 float ex=b.x-a.x,ey=b.y-a.y,fx=c.x-a.x,fy=c.y-a.y,det=ex*fy-ey*fx;
 if(fabs(det)<.008)continue;
 float d=1/det;ex*=d;ey*=d;fx*=d;fy*=d;
 auto &tex=texture[m];int tw=tex.w,th=tex.h;
 int xx=max(0,(int)ceilf(x0)),yy=max(0,(int)ceilf(y0)),xend=min(w-1,(int)x1),yend=min(h-1,(int)y1);
 for(int y=yy;y<=yend;y++){
 float j=(xx-a.x)*fy-(y-a.y)*fx,k=(y-a.y)*ex-(xx-a.x)*ey;
 for(int x=xx;x<=xend;x++,j+=fy,k-=ey){
  float i=1-j-k;if(min({i,j,k})<-.00015f)continue;
  int o=y*w+x;
  float z=i*a.z+j*b.z+k*c.z;
  if(z>Z[o]+.0001f)continue;
  float u=i*a.u+j*b.u+k*c.u,v=i*a.v+j*b.v+k*c.v;
  int tx=min(tw-1,int((u-floorf(u))*tw)),ty=min(th-1,int((v-floorf(v))*th));
  auto q=tex.data+(ty*tw+tx)*4;
  if(q[3]<46)continue;
  float nx=i*a.nx+j*b.nx+k*c.nx,ny=i*a.ny+j*b.ny+k*c.ny,nz=i*a.nz+j*b.nz+k*c.nz;
  float lam=-.37f*nx+.53f*ny-.71f*nz;
  float rim=1.f-min(fabs(nz),1.f);rim*=rim;
  float sh=(.95f+(.09f*max(lam,0.f))-(lam<-.08f?.115f:0.f));
  float R=q[0],G=q[1],B=q[2];
  if(m==0||m==8){sh=.98f+.044f*lam-(lam<-.15?.05f:0.f);R=R*1.035f;G=G*.981f;B=B*.998f;}
  if(m>0&&m<=7){sh=1;rim=0;}
  if(m==36||m==37||m==30||m==31||m==32||m==15||m==16||m==17||m==20||m==21||m==22){
    float hl=ny-.24f*nx-.09f;hl=max(0.f,1-3.8f*fabs(hl));
    float sp=hl*hl*(m==36||m==37?.46f:.24f)+.14f+rim*.24f;
    R+=(255-R)*sp;G+=(255-G)*sp;B+=(255-B)*sp;
  }
  if(m==36){G=G*1.04f;B=B*1.13f;}
  if(m==37){B=B*1.06f;}
  if(m==5){R=R*1.07f;B=B*1.05f;}
  if(m==7){R=255;G=251;B=255;}
  float a1=(m==39?blush:1.f)*q[3]/255.f;
  unsigned char* out=pix+o*4;if(Z[o]>900)a1=1;
  R=R*sh+rim*14+(1-sh)*70;G=G*sh+rim*6+(1-sh)*12;B=B*sh+rim*17+(1-sh)*110;
  out[0]=col((1-a1)*out[0]+a1*(R*light+3));out[1]=col((1-a1)*out[1]+a1*G*light);out[2]=col((1-a1)*out[2]+a1*(B*(.5f+.5f*light)+2));out[3]=255;
  Z[o]=z;id[o]=m;
 }
 }
 }
 for(int y=1;y<h-1;y++)for(int x=1;x<w-1;x++){
  int t=y*w+x;float z=Z[t];if(z>900.f)continue;
  float dz=max({Z[t-w],Z[t+w],Z[t+1],Z[t-1]})-z;
  if(dz>.107f){auto out=pix+4*t;float a=(dz>100?.70f:(id[t]==0?.26f:.39f));out[0]=out[0]*(1-a)+a*85;out[1]=out[1]*(1-a)+a*49;out[2]=out[2]*(1-a)+a*113;}
 }
}
