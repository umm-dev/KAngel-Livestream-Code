#include <cmath>
#include <cstdio>
#include <cstdint>
#include <cstring>
#include <algorithm>
#include <vector>
#include <x264.h>
#include <immintrin.h>
using namespace std;
extern "C" {
void* sws_getContext(int,int,int,int,int,int,int,void*,void*,void*);
int sws_scale(void *,const uint8_t* const [], const int [],int,int,uint8_t* const [], const int []);
}
constexpr int W=1280,H=720;
static uint32_t im[H*W];
static FILE* out;
static x264_t *enc;
static x264_picture_t raw,encoded;
static void *sws;
static int cnt;
extern "C" int init(const char* dst,int fps,int threads,float crf,const char* preset){
 x264_param_t p;
 x264_param_default_preset(&p,preset,NULL);
 p.i_threads=threads;p.i_lookahead_threads=1;
 p.i_csp=X264_CSP_I420;p.i_width=W;p.i_height=H;
 p.i_keyint_max=fps*7;p.rc.i_rc_method=X264_RC_CRF;p.rc.f_rf_constant=crf;
 p.i_fps_num=fps;p.i_fps_den=1;p.i_timebase_num=1;p.i_timebase_den=fps;
 p.b_vfr_input=0;p.b_repeat_headers=1;p.b_annexb=1;p.i_log_level=X264_LOG_WARNING;
 x264_param_apply_profile(&p,"high");
 x264_picture_alloc(&raw,p.i_csp,W,H);
 enc=x264_encoder_open(&p);
 sws=sws_getContext(W,H,26,W,H,0,1,NULL,NULL,NULL);
 cnt=0;out=fopen(dst,"wb");
 return (sws&&enc&&out)?1:0;
}
static void sendframe(x264_picture_t *pic){
 x264_nal_t *nal;int n;int len=x264_encoder_encode(enc,&nal,&n,pic,&encoded);
 if(len>0)fwrite(nal->p_payload,1,len,out);
}
extern "C" void emit(){
 uint8_t *src[]={(uint8_t*)im,NULL,NULL,NULL};int stride[]={W*4,0,0,0};
 sws_scale(sws,src,stride,0,H,raw.img.plane,raw.img.i_stride);
 raw.i_pts=cnt++;sendframe(&raw);
}
extern "C" void done(){
 while(x264_encoder_delayed_frames(enc))sendframe(NULL);
 x264_encoder_close(enc);fclose(out);x264_picture_clean(&raw);
}
extern "C" void put(int x,int y,int w,int h,const uint32_t *src,int mode){
 int lo=max(0,-x),hi=min(w,W-x);
 if(hi<=lo)return;
 for(int k=max(0,-y);k<min(h,H-y);k++){
  const uint32_t *s=src+w*k;auto d=im+(k+y)*W+x;
  if(mode==0){memcpy(d+lo,s+lo,(hi-lo)*4);continue;}
  for(int j=lo;j<hi;j++){
   uint32_t a=s[j]>>24;if(!a)continue;
   if(a==255){d[j]=s[j];continue;}
   uint32_t b=256-a,q=0xff00ff;
   d[j]=0xff000000|((((s[j]&q)*a+(d[j]&q)*b)>>8)&q)|((((s[j]&65280)*a+(d[j]&65280)*b)>>8)&65280);
  }
 }
}
extern "C" void sprite(int x,int y,int shift,int dy,int z,int mouth,const int *src){
 int x0=src[0],y0=src[1];auto pic=(uint32_t*)(src+2+5*44*66);
 auto patch=(uint32_t*)(src+2+max(0,mouth-1)*44*66);
 int ww=896,hh=540;
 int xm[896];for(int j=0;j<ww;j++)xm[j]=z==1024 ? j-shift : 448+(int)floorf(((j-448-shift)*1024.f+512)/z);
 int l=0,hi=ww;while(l<ww&&xm[l]<0)l++;while(hi>0&&xm[hi-1]>=ww)hi--;
 for(int k=0;k<hh;k++){
  int Y=245+((k-245-dy)*1024+512)/z;
  if(Y<0||Y>=540)continue;
  auto d=im+(k+y)*W+x;auto p=pic+ww*Y;
  if(z==1024){
   int b=l;
   for(;b+8<=hi;b+=8){
    auto ss=_mm256_loadu_si256((__m256i*)(p+b-shift));auto dd=_mm256_loadu_si256((__m256i*)(d+b));
    _mm256_storeu_si256((__m256i*)(d+b),_mm256_blendv_epi8(dd,ss,_mm256_srai_epi32(ss,31)));
   }
   for(;b<hi;b++)if(p[b-shift]>>31)d[b]=p[b-shift];
  }else for(int j=l;j<hi;j++)if(p[xm[j]]>>31)d[j]=p[xm[j]];
  if(mouth>0&&Y>=y0&&Y<y0+44){
   for(int j=l;j<hi;j++)if(xm[j]>=x0&&xm[j]<x0+66)d[j]=patch[(Y-y0)*66+xm[j]-x0];
  }
 }
}
extern "C" void capture(void *p){memcpy(p,im,sizeof(im));}
