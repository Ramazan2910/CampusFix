#include <bits/stdc++.h>
using namespace std;
struct V{
 float x=0,y=0,z=0;
 V operator+(V b)const{return {x+b.x,y+b.y,z+b.z};}
 V operator-(V b)const{return {x-b.x,y-b.y,z-b.z};}
 V operator*(float a)const{return{x*a,y*a,z*a};}
 float dot(V b)const{return x*b.x+y*b.y+z*b.z;}
 V cross(V b)const{return {y*b.z-z*b.y,z*b.x-x*b.z,x*b.y-y*b.x};}
 V unit()const{return *this*(1/sqrtf(dot(*this)+1e-15));}
};
V mix(V a,V b,float x){return a*(1-x)+b*x;}
struct Tri{int floor,col;V v[3];};
const int W=1920,H=1080,N=2048;
float smooth(float a,float b,float v){v=clamp((v-a)/(b-a),0.f,1.f);return v*v*(3-2*v);}
vector<Tri> tris;
float depth[W*H],shade[N*N];
V rgb[W*H],sun=V{-23,36,24}.unit();
int ids[W*H];unsigned char pixels[W*H*4];
V project(V v,V eye,float s,float cx,float cy){
 V right=V{eye.z,0,-eye.x}.unit(),up=eye.cross(right);
 return {cx+s*v.dot(right),cy-s*v.dot(up),v.dot(eye)};
}
V light(V v){return project(v,sun,41,1024,1024);}
void frame(int mode,float t){
 bool intro=mode==0,outro=mode==1,floor=mode==2,still=mode>=3;
 float progress=intro?smooth(4.7,7.3,t):0,day=intro?smooth(2.95,5.25,t):outro?1-smooth(.6,4,t):1;
 float turn=intro?(-.18+.055*smooth(0,5,t)+.51*progress):outro?.37*(1-smooth(0,5,t)):floor?.38*(1-smooth(.4,4.5,t)):mode==4?0:.38;
 float tilt=intro?.155+.245*progress:outro?.39-.28*smooth(0,5,t):floor?.39+1.16*smooth(2.6,4.9,t):mode==4?.10:.39;
 float scale=intro?30+9*smooth(0,4.8,t)-18.25*progress:outro?39-8*smooth(0,5,t):floor?37+6*smooth(0,2,t):41;
 float cx=intro?960+450*progress:960,cy=intro?558-62*progress:outro?535+226*smooth(0,4,t):floor?551:545;
 float pick=floor?smooth(.7,1.6,t):mode==5?1:0;
 V eye={sinf(turn)*cosf(tilt),sinf(tilt),cosf(turn)*cosf(tilt)};
 fill(depth,depth+W*H,-999);fill(ids,ids+W*H,-1);
 if(t==0||floor||still)fill(shade,shade+N*N,-999);
 for(int pass=(t==0||floor||still)?0:1;pass<2;pass++){
 int w=pass?W:N,h=pass?H:N;
 auto *zbuf=pass?depth:shade;
 for(auto &tri:tris){
 int l=tri.floor;
 float lift=floor&&l>2?(l-2)*(2*smooth(1.25,2.4,t)+38*smooth(2.4,3.8,t)):0;
 if(lift>26)continue;
 V a[3],b[3],norm=(tri.v[1]-tri.v[0]).cross(tri.v[2]-tri.v[0]).unit();
 if(pass&&norm.dot(eye)<0)continue;
 for(int i=0;i<3;i++){
 V v=tri.v[i]+V{0,lift,0};b[i]=light(v);
 a[i]=pass?project(v-V{0,4.5,0},eye,scale,cx,cy):b[i];}
 V u=a[1]-a[0],v=a[2]-a[0],U=b[1]-b[0],B=b[2]-b[0];
 float det=u.x*v.y-v.x*u.y;if(abs(det)<.001)continue;
 int x0=max(0,(int)ceilf(min({a[0].x,a[1].x,a[2].x}))),x1=min(w-1,(int)max({a[0].x,a[1].x,a[2].x}));
 int y0=max(0,(int)ceilf(min({a[0].y,a[1].y,a[2].y}))),y1=min(h-1,(int)max({a[0].y,a[1].y,a[2].y}));
 int c=tri.col;V col={(float)(c>>16),(float)(c>>8&255),(float)(c&255)};
 float dot=max(0.f,norm.dot(sun));
 for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){
 float dx=x-a[0].x,dy=y-a[0].y,p=(dx*v.y-dy*v.x)/det,q=(dy*u.x-dx*u.y)/det;
 if(p<-.00001||q<-.00001||p+q>1.00001)continue;
 int k=y*w+x;float z=a[0].z+u.z*p+v.z*q;if(z<=zbuf[k])continue;
 zbuf[k]=z;if(!pass)continue;
 V s=b[0]+U*p+B*q;float lit=0;
 if(dot>0&&s.x>1&&s.y>1&&s.x<N-2&&s.y<N-2){
 int j=int(s.y)*N+int(s.x);
 for(int m=-1;m<=1;m++)for(int n=-1;n<=1;n++)lit+=(shade[j+m*N+n]<s.z+.065f)/9.f;}
 float f=.71+.116*norm.y+.43*dot*lit;
 V color=col*f+V{0,4,12}*(1-lit);
 if(l==2)color=mix(color,V{33,137,255}*f,pick*.84);
 rgb[k]=color;ids[k]=l*100000000+c;
 }
 }}
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){
 int k=y*W+x;float fx=(x-cx)/(scale*22),fy=(y-cy)/scale;
 V color;
 bool hit=ids[k]>=0;
 if(hit){
 float stroke=0;
 if(x&&x<W-1&&y&&y<H-1)for(int j:{-1,1,-W,W})if(ids[k+j]!=ids[k]||abs(depth[k]-depth[k+j])>.5)stroke=1;
 float reveal=intro?smooth(1.35,1.62,t-.00185*(y-255)-.00026*abs(x-960)):1;
 V night=V{6,21,42}+rgb[k]*.052+V{83,187,238}*(stroke*reveal*(outro?.34:1));
 color=mix(night,rgb[k],day);
 }else{
 float a=fy-6,shadow=expf(-fx*fx*2.3-a*a*.098);
 V sky=mix(V{249,252,255},V{213,232,254},clamp(.16f+.56f*x/W+.20f*y/H,0.f,1.f))-V{74,64,47}*shadow;
 V dark=V{4,13,29}+V{7,26,48}*expf(-fx*fx-fy*fy*.008);
 color=mix(dark,sky,day);
 }
 if(mode==6&&hit)color=V{23,54,96}+color*.21;
 for(int i=0;i<3;i++)pixels[k*4+i]=clamp(((float*)&color)[i],0.f,255.f);
 pixels[k*4+3]=still&&!hit?0:255;
 }
 fwrite(pixels,1,sizeof pixels,stdout);
}
int main(int argc,char**argv){
 ifstream f("Source/model.dat");Tri a;
 while(f>>a.floor>>a.col){for(auto&v:a.v)f>>v.x>>v.y>>v.z;tris.push_back(a);}
 int mode=atoi(argv[1]),count=atoi(argv[2]);for(int i=0;i<count;i++)frame(mode,i/30.f);
}
