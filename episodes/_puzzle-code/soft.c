// soft body star : small steps, springs between points, shape matching for stiffness, funnel + chest as walls
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define MX 4000
typedef double D;
static D X[MX][3],x[MX][3],v[MX][3],p[MX][3];static int n;static int (*cs)[2];static D*cl;static int nc;
static const D RH=.60,TOPR=2.35,TOPY=1.75,TB=-1.15,pr=.055;// hole radius, funnel
static int instar(D a,D b){D r=hypot(a,b),t=atan2(b,a)-M_PI/2;D k=2*M_PI/5;t=fmod(t+20*k+k/2,k)-k/2;t=fabs(t);/* edge from tip (R) to valley (r) */D R=1.12,q=.62;D ax=R,ay=0,bx=q*cos(k/2),by=q*sin(k/2);D px=r*cos(t),py=r*sin(t);return (bx-ax)*(py-ay)-(by-ay)*(px-ax)>0;}
static void polar(D A[9],D q[4]){for(int it=0;it<30;it++){D x=q[0],y=q[1],z=q[2],w=q[3];D R[9]={1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w),2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w),2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)};D o[3]={0,0,0},d=0;for(int c=0;c<3;c++){D r[3]={R[c],R[c+3],R[c+6]},a[3]={A[c],A[c+3],A[c+6]};o[0]+=r[1]*a[2]-r[2]*a[1];o[1]+=r[2]*a[0]-r[0]*a[2];o[2]+=r[0]*a[1]-r[1]*a[0];d+=r[0]*a[0]+r[1]*a[1]+r[2]*a[2];}d=1/(fabs(d)+1e-9);for(int i=0;i<3;i++)o[i]*=d;D w_=sqrt(o[0]*o[0]+o[1]*o[1]+o[2]*o[2]);if(w_<1e-8)break;D s=sin(w_/2)/w_,c=cos(w_/2);D a=o[0]*s,b=o[1]*s,e=o[2]*s;D Q[4]={c*x+a*w+b*z-e*y,c*y+b*w+e*x-a*z,c*z+e*w+a*y-b*x,c*w-a*x-b*y-e*z};D l=sqrt(Q[0]*Q[0]+Q[1]*Q[1]+Q[2]*Q[2]+Q[3]*Q[3]);for(int i=0;i<4;i++)q[i]=Q[i]/l;}}
int main(int c,char**a){D soft=atof(a[1]);int fr=atoi(a[2]);D rx=atof(a[4]),rz=atof(a[5]);D h=.125;
 for(D z=-.25;z<=.26;z+=h)for(int i=-12;i<=12;i++)for(int j=-12;j<=12;j++){D px=i*h,py=j*h;if(!instar(px,py))continue;if(fabs(z)>.2&&!instar(px*1.12,py*1.12))continue;X[n][0]=px;X[n][1]=py;X[n][2]=z;n++;}
 cs=malloc(sizeof(int[2])*n*40);cl=malloc(8*n*40);for(int i=0;i<n;i++)for(int j=0;j<i;j++){D d=sqrt(pow(X[i][0]-X[j][0],2)+pow(X[i][1]-X[j][1],2)+pow(X[i][2]-X[j][2],2));if(d<h*2.05){cs[nc][0]=i;cs[nc][1]=j;cl[nc++]=d;}}
 // softness -> spring compliance and how much shape matching
 D comp,beta,fr_mu=.10,damp;if(soft<=0){comp=0;beta=1;damp=.2;}else if(soft<=25){comp=2.0e-7*n;beta=.10;damp=.5;}else if(soft<=50){comp=atof(a[6]);beta=0;damp=.9;}else{comp=atof(a[6]);beta=0;damp=1.0;}comp=c>6&&soft>0?atof(a[6]):comp;if(c>7)beta=atof(a[7]);if(c>8)fr_mu=atof(a[8]);D vis=c>9?atof(a[9]):0;
 D q[4]={0,0,0,1};D ca=cos(rx),sa=sin(rx),cb=cos(rz),sb=sin(rz);for(int i=0;i<n;i++){D X0=X[i][0]*cb-X[i][1]*sb,Y0=X[i][0]*sb+X[i][1]*cb,Z0=X[i][2];x[i][0]=X0+.10;x[i][1]=Y0*ca-Z0*sa+6.6;x[i][2]=Y0*sa+Z0*ca;v[i][0]=v[i][2]=0;v[i][1]=-3;}
 FILE*f=fopen(a[3],"wb");int H[2]={n,fr};fwrite(H,4,2,f);float*o=malloc(12*n);for(int i=0;i<n;i++)for(int k=0;k<3;k++)o[i*3+k]=X[i][k];fwrite(o,4,n*3,f);
 int SB=40;D dt=1./30/SB;D ln=sqrt(pow(TOPR-RH,2)+TOPY*TOPY),nx=-TOPY/ln,ny=(TOPR-RH)/ln;D cr=.0;
 // hash for touching points
 static int hd[32768],nx_[MX];
 for(int F=0;F<fr;F++){for(int i=0;i<n;i++)for(int k=0;k<3;k++)o[i*3+k]=x[i][k];fwrite(o,4,n*3,f);
  for(int S=0;S<SB;S++){for(int i=0;i<n;i++){v[i][1]-=9.8*dt*1.25;for(int k=0;k<3;k++){p[i][k]=x[i][k];x[i][k]+=v[i][k]*dt;}}
   if(soft>0){D al=comp/(dt*dt);for(int it=0;it<1;it++)for(int m=0;m<nc;m++){int i=cs[m][0],j=cs[m][1];D d0=x[i][0]-x[j][0],d1=x[i][1]-x[j][1],d2=x[i][2]-x[j][2],l=sqrt(d0*d0+d1*d1+d2*d2)+1e-12;D C=l-cl[m];D al2=al;if(l<cl[m]*.72)al2=al*.05;D s=-C/(2+al2)/l;x[i][0]+=s*d0;x[i][1]+=s*d1;x[i][2]+=s*d2;x[j][0]-=s*d0;x[j][1]-=s*d1;x[j][2]-=s*d2;}
    if(S%2==0){memset(hd,-1,sizeof hd);D hh=h;for(int i=0;i<n;i++){int k=(((int)floor(x[i][0]/hh)*73856093)^((int)floor(x[i][1]/hh)*19349663)^((int)floor(x[i][2]/hh)*83492791))&32767;nx_[i]=hd[k];hd[k]=i;}
     D md=h*.80;for(int i=0;i<n;i++)for(int A=-1;A<2;A++)for(int B=-1;B<2;B++)for(int G=-1;G<2;G++){int k=((((int)floor(x[i][0]/hh)+A)*73856093)^(((int)floor(x[i][1]/hh)+B)*19349663)^(((int)floor(x[i][2]/hh)+G)*83492791))&32767;for(int j=hd[k];j>=0;j=nx_[j])if(j<i){D d0=x[i][0]-x[j][0],d1=x[i][1]-x[j][1],d2=x[i][2]-x[j][2],l=sqrt(d0*d0+d1*d1+d2*d2)+1e-12;if(l<md){D s=.35*(md-l)/l/2;x[i][0]+=s*d0;x[i][1]+=s*d1;x[i][2]+=s*d2;x[j][0]-=s*d0;x[j][1]-=s*d1;x[j][2]-=s*d2;}}}}}
   // walls
   for(int rep=0;rep<(beta>.5?4:1);rep++){for(int i=0;i<n;i++){D r=hypot(x[i][0],x[i][2])+1e-9,y=x[i][1],px=0,py=0,N=0;D nr=0,nyy=0;
     if(y>0&&y<TOPY+.6){D s=(r-RH)*nx+(y)*ny;if(s<pr&&s>-1.2){N=pr-s;nr=nx;nyy=ny;}}
     else if(y<=0&&y>TB){if(r>RH-pr&&r<RH+1.0){N=r-(RH-pr);nr=-1;nyy=0;}}
     else if(y<=TB){D fl=-3.05;if(y<fl+pr){N=fl+pr-y;nr=0;nyy=1;}}
     if(N>0){x[i][0]+=N*nr*x[i][0]/r;x[i][2]+=N*nr*x[i][2]/r;x[i][1]+=N*nyy;/* friction */D m=fr_mu*N;D d[3]={x[i][0]-p[i][0],x[i][1]-p[i][1],x[i][2]-p[i][2]};D nn[3]={nr*x[i][0]/r,nyy,nr*x[i][2]/r};D dn=d[0]*nn[0]+d[1]*nn[1]+d[2]*nn[2];D t[3];D tl=0;for(int k=0;k<3;k++){t[k]=d[k]-dn*nn[k];tl+=t[k]*t[k];}tl=sqrt(tl)+1e-12;D g=fmin(1,m*(y<TB?6:1)/tl);for(int k=0;k<3;k++)x[i][k]-=t[k]*g;}
     if(y<-2.0){D bx=1.22,bz=.78;if(fabs(x[i][0])>bx-pr)x[i][0]=copysign(bx-pr,x[i][0]);if(fabs(x[i][2])>bz-pr)x[i][2]=copysign(bz-pr,x[i][2]);}}
    if(beta>0){D cm[3]={0,0,0};for(int i=0;i<n;i++)for(int k=0;k<3;k++)cm[k]+=x[i][k]/n;static D xc[3];static int in=0;if(!in){in=1;for(int i=0;i<n;i++)for(int k=0;k<3;k++)xc[k]+=X[i][k]/n;}D A[9]={0};for(int i=0;i<n;i++)for(int r=0;r<3;r++)for(int k=0;k<3;k++)A[r*3+k]+=(x[i][r]-cm[r])*(X[i][k]-xc[k]);polar(A,q);D X_=q[0],y=q[1],z=q[2],w=q[3];D R[9]={1-2*(y*y+z*z),2*(X_*y-z*w),2*(X_*z+y*w),2*(X_*y+z*w),1-2*(X_*X_+z*z),2*(y*z-X_*w),2*(X_*z-y*w),2*(y*z+X_*w),1-2*(X_*X_+y*y)};
     for(int i=0;i<n;i++)for(int r=0;r<3;r++){D g=cm[r]+R[r*3]*(X[i][0]-xc[0])+R[r*3+1]*(X[i][1]-xc[1])+R[r*3+2]*(X[i][2]-xc[2]);x[i][r]+=beta*(g-x[i][r]);}}}
   for(int i=0;i<n;i++)for(int k=0;k<3;k++){v[i][k]=(x[i][k]-p[i][k])/dt;v[i][k]*=1-damp*dt;if(vis>0&&x[i][1]<TOPY*.6&&x[i][1]>TB-.3)v[i][k]*=exp(-vis*dt);if(v[i][k]>25)v[i][k]=25;if(v[i][k]<-25)v[i][k]=-25;}
  }}
 fclose(f);D m=0,hi=-9,lo=9;for(int i=0;i<n;i++){m+=x[i][1]/n;hi=fmax(hi,x[i][1]);lo=fmin(lo,x[i][1]);}printf("soft %g points %d springs %d end: middle %.2f top %.2f bottom %.2f\n",soft,n,nc,m,hi,lo);}
