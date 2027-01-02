// réglage du bras armé : poignet, coude, roulis, tranchant, contacts. Le corps (buste, tête, jambes, bras gauche) est donné image par image.
#include <math.h>
#include <string.h>
#include <stdlib.h>
#define MK 24
typedef double D; typedef struct{D x,y,z;}V; typedef struct{D m[9];}M;
static V v3(D a,D b,D c){V r={a,b,c};return r;} static V add(V a,V b){return v3(a.x+b.x,a.y+b.y,a.z+b.z);} static V sub(V a,V b){return v3(a.x-b.x,a.y-b.y,a.z-b.z);} static V mul(V a,D k){return v3(a.x*k,a.y*k,a.z*k);}
static D dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;} static D len(V a){return sqrt(dot(a,a));} static V nor(V a){D l=len(a);return mul(a,1/(l>1e-9?l:1e-9));}
static V ap(const M*a,V v){return v3(a->m[0]*v.x+a->m[1]*v.y+a->m[2]*v.z,a->m[3]*v.x+a->m[4]*v.y+a->m[5]*v.z,a->m[6]*v.x+a->m[7]*v.y+a->m[8]*v.z);}
static V apt(const M*a,V v){return v3(a->m[0]*v.x+a->m[3]*v.y+a->m[6]*v.z,a->m[1]*v.x+a->m[4]*v.y+a->m[7]*v.z,a->m[2]*v.x+a->m[5]*v.y+a->m[8]*v.z);}
static M mm(const M*a,const M*b){M r;for(int i=0;i<3;i++)for(int j=0;j<3;j++)r.m[3*i+j]=a->m[3*i]*b->m[j]+a->m[3*i+1]*b->m[3+j]+a->m[3*i+2]*b->m[6+j];return r;}
static M mtm(const M*a,const M*b){M r;for(int i=0;i<3;i++)for(int j=0;j<3;j++)r.m[3*i+j]=a->m[i]*b->m[j]+a->m[3+i]*b->m[3+j]+a->m[6+i]*b->m[6+j];return r;}
static M rx(D a){D c=cos(a),s=sin(a);M r={{1,0,0,0,c,-s,0,s,c}};return r;} static M ry(D a){D c=cos(a),s=sin(a);M r={{c,0,s,0,1,0,-s,0,c}};return r;} static M rz(D a){D c=cos(a),s=sin(a);M r={{c,-s,0,s,c,0,0,0,1}};return r;}
static M orient(V v){V u=nor(v);D ax=-u.z,az=u.x,l=sqrt(ax*ax+az*az);M I={{1,0,0,0,1,0,0,0,1}};if(l<1e-6)return I;ax/=l;az/=l;D c=-u.y;if(c>1)c=1;if(c<-1)c=-1;D s=sqrt(1-c*c),t=1-c;M r={{t*ax*ax+c,-s*az,t*ax*az,s*az,c,-s*ax,t*ax*az,s*ax,t*az*az+c}};return r;}
static D angr(const M*a,const M*b){M r=mtm(a,b);D c=(r.m[0]+r.m[4]+r.m[8]-1)/2;if(c>1)c=1;if(c<-1)c=-1;return acos(c)*57.29577951;}
static void pchip(int n,const D*t,const D*y,int N,D dt,D*out){D h[MK],d[MK],s[MK];int i;for(i=0;i<n-1;i++){h[i]=t[i+1]-t[i];d[i]=(y[i+1]-y[i])/h[i];}
 for(i=1;i<n-1;i++){if(d[i-1]*d[i]<=0)s[i]=0;else{D w1=2*h[i]+h[i-1],w2=h[i]+2*h[i-1];s[i]=(w1+w2)/(w1/d[i-1]+w2/d[i]);}}
 for(int e=0;e<2;e++){int a=e?n-2:0,b=e?n-3:1;D x=((2*h[a]+h[b])*d[a]-h[a]*d[b])/(h[a]+h[b]);if(x*d[a]<=0)x=0;else if(d[a]*d[b]<=0&&fabs(x)>3*fabs(d[a]))x=3*d[a];s[e?n-1:0]=x;}
 i=0;for(int k=0;k<N;k++){D x=k*dt;if(x>t[n-1])x=t[n-1];while(i<n-2&&x>t[i+1])i++;D u=(x-t[i])/h[i],u2=u*u,u3=u2*u;out[k]=(2*u3-3*u2+1)*y[i]+(u3-2*u2+u)*h[i]*s[i]+(3*u2-2*u3)*y[i+1]+(u3-u2)*h[i]*s[i+1];}}
static D ev1(int n,const D*t,const D*y,D x){D o[1];/* valeur à x */ D h[MK],d[MK],s[MK];int i;for(i=0;i<n-1;i++){h[i]=t[i+1]-t[i];d[i]=(y[i+1]-y[i])/h[i];}
 for(i=1;i<n-1;i++){if(d[i-1]*d[i]<=0)s[i]=0;else{D w1=2*h[i]+h[i-1],w2=h[i]+2*h[i-1];s[i]=(w1+w2)/(w1/d[i-1]+w2/d[i]);}}
 for(int e=0;e<2;e++){int a=e?n-2:0,b=e?n-3:1;D z=((2*h[a]+h[b])*d[a]-h[a]*d[b])/(h[a]+h[b]);if(z*d[a]<=0)z=0;else if(d[a]*d[b]<=0&&fabs(z)>3*fabs(d[a]))z=3*d[a];s[e?n-1:0]=z;}
 for(i=0;i<n-2&&x>t[i+1];i++);D u=(x-t[i])/h[i],u2=u*u,u3=u2*u;o[0]=(2*u3-3*u2+1)*y[i]+(u3-2*u2+u)*h[i]*s[i]+(3*u2-2*u3)*y[i+1]+(u3-u2)*h[i]*s[i+1];return o[0];}
// variables : 4 pistes absolues (cr ce pr ro) avec bouts fixés + 5 écarts (px py pz psi th) nuls aux bouts, toutes aux temps T[0..nt-1] (0 et dur compris)
#define NV 9
typedef struct{int N,nt,nb;D dt;const D*T;int nk[5];const D*kt[5];const D*ky[5];const D*chest;const D*sh;const D*boxm;const D*boxh;D t0,t1,tc;D GI[9];const D*lim;D wbord;D cy,cx;D e0,e1,ey;D vm;}P;
static D cout(const P*p,const D*x,D*det){int N=p->N;static __thread D tr[NV][400];static __thread M RS[400],RE[400],RW[400],EP[400];static __thread V tipv[400],Q[400];D s=0,pmax=0,emax=0,cmax=0;
 for(int k=0;k<4;k++)pchip(p->nt,p->T,x+k*p->nt,N,p->dt,tr[k]);
 for(int k=0;k<5;k++){D y[MK];int n=p->nk[k];for(int i=0;i<n;i++){y[i]=p->ky[k][i]+ev1(p->nt,p->T,x+(4+k)*p->nt,p->kt[k][i]);}pchip(n,p->kt[k],y,N,p->dt,tr[4+k]);}
 M gi;memcpy(gi.m,p->GI,sizeof gi.m);D wprev=0;
 for(int i=0;i<N;i++){D t=i*p->dt,T_=(N-1)*p->dt,cr=tr[0][i],ce=tr[1][i],pr=tr[2][i]*M_PI/180,ro=tr[3][i]*M_PI/180;M ch;memcpy(ch.m,p->chest+9*i,sizeof ch.m);V sh=v3(p->sh[3*i],p->sh[3*i+1],p->sh[3*i+2]);
  V but=v3(tr[4][i],tr[5][i],tr[6][i]);V h=ap(&ch,v3(.74+.5*cr-.5*ce,-1+.9*cr+.4*ce,.45-.2*cr-1.4*ce));V vv=sub(but,sh);D d=len(vv);if(d<.2)d=.2;const D L=1.9375*.985;D trop=d>L?d-L:0;if(d>L){vv=mul(vv,L/d);d=L;}s+=6*trop;
  V u=nor(vv),pole=nor(sub(h,mul(u,dot(h,u))));D a=(.9375*.9375-1+d*d)/(2*d),q=.9375*.9375-a*a;V e=add(mul(u,a),mul(pole,sqrt(q>0?q:0))),f=sub(vv,e),fu=nor(f);
  M b1=ry(tr[7][i]*M_PI/180),b2=rx((tr[8][i]-90)*M_PI/180),b=mm(&b1,&b2),r=ry(ro),E=mm(&b,&r),z=rz(-pr),H0=mm(&E,&z),H=mm(&H0,&gi);M A=orient(e),F=orient(f);RS[i]=mtm(&ch,&A);RE[i]=mtm(&A,&F);RW[i]=mtm(&F,&H);EP[i]=E;
  V hy=v3(H.m[1],H.m[4],H.m[7]);D c=-dot(hy,fu);if(c>1)c=1;if(c<-1)c=-1;D w=acos(c)*57.29577951;D bo=t<T_-t?t:T_-t;bo=bo/.12;if(bo>1)bo=1;D lim=20+p->wbord*(1-bo),wt=(t>p->tc-.10&&t<p->tc+.10)?2.2:1;if(w>lim)s+=wt*pow(w-lim,1.5)*.03;if(w*bo>pmax)pmax=w*bo;
  V wr=add(sh,vv),el=add(sh,e),hc=add(wr,ap(&H,v3(0,-.1875,0)));V g0=add(hc,ap(&H,v3(0,-.06,.0864)));Q[i]=g0;V dl=v3(E.m[1],E.m[4],E.m[7]);tipv[i]=add(g0,mul(dl,2.0));
  if(t>p->e0&&t<p->e1){D ma=sh.y+p->ey-el.y;if(ma>0)s+=2.0*ma;D av=(el.z-wr.z)+.15;if(av>0)s+=1.2*av;} {V w2=add(sh,vv);D K=(t-p->e1)/.05;K=K<0?0:K>1?1:K;if(p->e1>1)K=0;D ly=.5*(sh.y+w2.y)+p->cy+K*(.10-p->cy);if(el.y>ly)s+=2.5*(el.y-ly);V X=v3(ch.m[0],ch.m[3],ch.m[6]);V md=mul(add(sh,w2),.5);D ox=dot(sub(el,md),X);D cX=p->cx+K*(.22-p->cx);if(ox>cX)s+=2.5*(ox-cX);}
  V pts[16];int np=0;D ys[6]={.45,.8,1.2,1.6,2.0,2.5};for(int j=0;j<6;j++)pts[np++]=add(g0,mul(dl,ys[j]));pts[np++]=add(wr,mul(fu,-.05));pts[np++]=add(wr,mul(fu,-.5));pts[np++]=add(wr,mul(fu,-.95));pts[np++]=hc;
  for(int k=0;k<p->nb;k++){const D*m=p->boxm+12*(p->nb*i+k),*hh=p->boxh+3*k;D best=-9;for(int j=(0);j<np;j++){if(j>=6&&k>2)break;V r_=v3(pts[j].x-m[9],pts[j].y-m[10],pts[j].z-m[11]);M mr;memcpy(mr.m,m,sizeof mr.m);V l=apt(&mr,r_);D marge=j>=6?.17:.03;D g=fmin(fmin(hh[0]+marge-fabs(l.x),hh[1]+marge-fabs(l.y)),hh[2]+marge-fabs(l.z));if(j>=8&&k==1&&j==8)g-=.03;if(g>best)best=g;}if(best>0){s+=14*best;if(best>cmax)cmax=best;}}
  s+=.003*(cr*cr+ce*ce)*.5;}
 D g[3]={0,0,0};D lv[3]={26,26,18};for(int i=1;i<N;i++){D e[3]={angr(&RS[i-1],&RS[i]),angr(&RE[i-1],&RE[i]),angr(&RW[i-1],&RW[i])};for(int j=0;j<3;j++){if(e[j]>lv[j])s+=.03*(e[j]-lv[j]);if(i>1){D k=fabs(e[j]-g[j]);if(k>6)s+=.05*(k-6);}g[j]=e[j];}}
 for(int i=1;i<N-1;i++){D t=i*p->dt;if(t<p->t0||t>p->t1)continue;V w=sub(tipv[i+1],tipv[i-1]);V dl=v3(EP[i].m[1],EP[i].m[4],EP[i].m[7]);w=sub(w,mul(dl,dot(w,dl)));V xx=v3(EP[i].m[0],EP[i].m[3],EP[i].m[6]);D c=fabs(dot(nor(w),xx));if(c>1)c=1;D a=acos(c)*57.29577951;if(a>10)s+=.05*(a-10);if(a>emax)emax=a;}
 for(int i=2;i<N;i++){D k=fabs(tr[3][i]-2*tr[3][i-1]+tr[3][i-2]);if(k>4)s+=.03*(k-4);}
 if(p->vm>0)for(int i=4;i<N-1;i++){D t=i*p->dt;if(t>.40)break;V w=sub(tipv[i+1],tipv[i-1]);D v=len(w)/(2*p->dt),m=t<.10?p->vm*.6:p->vm;if(v<m)s+=.09*(m-v);}
 for(int k=4;k<NV;k++)for(int i=0;i<p->nt;i++)s+=fabs(x[k*p->nt+i])*(k<7?.7:.012);
 if(det){det[0]=pmax;det[1]=emax;det[2]=cmax;}return s;}
static unsigned long long sd;static D rnd(void){sd^=sd<<13;sd^=sd>>7;sd^=sd<<17;return (sd>>11)*(1.0/9007199254740992.0);}static D gs(void){return sqrt(-2*log(rnd()+1e-300))*cos(6.283185307*rnd());}
D cherche(P*p,D*x,int it,unsigned long long seed,D*det){sd=seed*0x9E3779B97F4A7C15ULL+1;for(int i=0;i<20;i++)rnd();int n=NV*p->nt;D y[NV*MK],b[NV*MK];D c=cout(p,x,0),best=c;memcpy(b,x,n*sizeof(D));D sg[NV]={.7,.7,18,35,.08,.08,.10,8,8};
 for(int i=0;i<it;i++){D f=1-(D)i/it,s=.06+.94*f,Tm=1.2*f*f+1e-4;memcpy(y,x,n*sizeof(D));int m=1+(int)(rnd()*3);for(int q=0;q<m;q++){int k=(int)(rnd()*NV),j=1+(int)(rnd()*(p->nt-2));D d=gs()*sg[k]*s;int nn=rnd()<.6?1:(rnd()<.5?2:3);for(int z=0;z<nn&&j+z<p->nt-1;z++){D*w=y+k*p->nt+j+z;*w+=d;if(*w<p->lim[2*k])*w=p->lim[2*k];if(*w>p->lim[2*k+1])*w=p->lim[2*k+1];}}
  D cy=cout(p,y,0);if(cy<c||rnd()<exp((c-cy)/Tm)){c=cy;memcpy(x,y,n*sizeof(D));if(c<best){best=c;memcpy(b,x,n*sizeof(D));}}}
 memcpy(x,b,n*sizeof(D));cout(p,x,det);return best;}
D evalue(P*p,D*x,D*det){return cout(p,x,det);}

// ---- raccords : plusieurs passages partagent les mêmes détours x[9] (au plus tôt) et y[9] (tardif). base[9] par image, w0/w1 = poids des deux détours
typedef struct{int nc,nb,nx;const int*len;const D*base;const D*w;const D*chest;const D*sh;const D*boxm;const D*boxh;D GI[9];const D*ech;D limp;D cy;}R;
static D coutr(const R*p,const D*x,D*det){D s=0,pm=0,jm=0,cm=0;M gi;memcpy(gi.m,p->GI,sizeof gi.m);int f=0;
 for(int c=0;c<p->nc;c++){static __thread M RS[200],RE[200],RW[200];static __thread D ro[200];int N=p->len[c];
  for(int i=0;i<N;i++,f++){D v[9];for(int k=0;k<9;k++){v[k]=p->base[9*f+k]+x[k]*p->w[2*f]+(p->nx>9?x[9+k]*p->w[2*f+1]:0);}D cr=v[0],ce=v[1],pr=v[2]*M_PI/180,rr=v[3]*M_PI/180;ro[i]=v[3];M ch;memcpy(ch.m,p->chest+9*f,sizeof ch.m);V sh=v3(p->sh[3*f],p->sh[3*f+1],p->sh[3*f+2]);
   if(v[2]<-1)s+=.03*(-1-v[2]);if(v[2]>66)s+=.05*(v[2]-66);
   V but=v3(v[4],v[5],v[6]);V h=ap(&ch,v3(.74+.5*cr-.5*ce,-1+.9*cr+.4*ce,.45-.2*cr-1.4*ce));V vv=sub(but,sh);D d=len(vv);if(d<.2)d=.2;const D L=1.9375*.985;if(d>L){s+=4*(d-L);vv=mul(vv,L/d);d=L;}if(d<.75)s+=2*(.75-d);
   V u=nor(vv),pole=nor(sub(h,mul(u,dot(h,u))));D a=(.9375*.9375-1+d*d)/(2*d),q=.9375*.9375-a*a;V e=add(mul(u,a),mul(pole,sqrt(q>0?q:0))),fa=sub(vv,e),fu=nor(fa);
   M b1=ry(v[7]*M_PI/180),b2=rx((v[8]-90)*M_PI/180),b=mm(&b1,&b2),r=ry(rr),E=mm(&b,&r),z=rz(-pr),H0=mm(&E,&z),H=mm(&H0,&gi);M A=orient(e),F=orient(fa);RS[i]=mtm(&ch,&A);RE[i]=mtm(&A,&F);RW[i]=mtm(&F,&H);
   V hy=v3(H.m[1],H.m[4],H.m[7]);D cc=-dot(hy,fu);if(cc>1)cc=1;if(cc<-1)cc=-1;D w=acos(cc)*57.29577951;if(w>p->limp)s+=.03*pow(w-p->limp,1.4);if(w>pm)pm=w;
   V wr=add(sh,vv),el=add(sh,e),hc=add(wr,ap(&H,v3(0,-.1875,0))),g0=add(hc,ap(&H,v3(0,-.06,.0864))),dl=v3(E.m[1],E.m[4],E.m[7]);
   D ly=.5*(sh.y+wr.y)+p->cy;if(el.y>ly)s+=1.2*(el.y-ly);D bas=g0.y+2.5*dl.y+3;if(bas<.35)s+=6*(.35-bas);
   V pts[10];int np=0;D ys[6]={.45,.8,1.2,1.6,2.0,2.5};for(int j=0;j<6;j++)pts[np++]=add(g0,mul(dl,ys[j]));pts[np++]=add(wr,mul(fu,-.05));pts[np++]=add(wr,mul(fu,-.5));pts[np++]=add(wr,mul(fu,-.95));pts[np++]=hc;
   for(int k=0;k<p->nb;k++){const D*m=p->boxm+12*(p->nb*f+k),*hh=p->boxh+3*k;D best=-9;for(int j=0;j<np;j++){if(j>=6&&k>2)break;V r_=v3(pts[j].x-m[9],pts[j].y-m[10],pts[j].z-m[11]);M mr;memcpy(mr.m,m,sizeof mr.m);V l=apt(&mr,r_);D mg=j>=6?.15:.04;D g=fmin(fmin(hh[0]+mg-fabs(l.x),hh[1]+mg-fabs(l.y)),hh[2]+mg-fabs(l.z));if(j==8&&k==1)g-=.03;if(g>best)best=g;}if(best>0){s+=12*best;if(best-.04>cm)cm=best-.04;}}}
  D g[3]={0,0,0};for(int i=1;i<N;i++){D e[3]={angr(&RS[i-1],&RS[i]),angr(&RE[i-1],&RE[i]),angr(&RW[i-1],&RW[i])};D lv[3]={22,22,18};for(int j=0;j<3;j++){if(e[j]>lv[j])s+=.04*(e[j]-lv[j]);if(i>1){D k=fabs(e[j]-g[j]);if(k>5)s+=.06*(k-5);if(k>14)s+=.30*(k-14);if(k>jm)jm=k;}if(e[j]>32)s+=.2*(e[j]-32);g[j]=e[j];}}
 }
 for(int k=0;k<p->nx;k++)s+=.02*fabs(x[k]/p->ech[k%9])*p->nc*.3;if(det){det[0]=pm;det[1]=jm;det[2]=cm;}return s;}
D evr(R*p,D*x,D*det){return coutr(p,x,det);}
D cherr(R*p,D*x,int it,unsigned long long seed,D*det){sd=seed*0x9E3779B97F4A7C15ULL+1;for(int i=0;i<20;i++)rnd();int n=p->nx;D y[18],b[18];D c=coutr(p,x,0),best=c;memcpy(b,x,n*8);
 for(int i=0;i<it;i++){D f=1-(D)i/it,s=.05+.9*f,Tm=.6*f*f*(1+.05*best)+1e-4;memcpy(y,x,n*8);int m=1+(int)(rnd()*3);for(int q=0;q<m;q++){int k=(int)(rnd()*n);y[k]+=gs()*p->ech[k%9]*s;D l=4.5*p->ech[k%9];if(y[k]>l)y[k]=l;if(y[k]<-l)y[k]=-l;}D cy=coutr(p,y,0);if(cy<c||rnd()<exp((c-cy)/Tm)){c=cy;memcpy(x,y,n*8);if(c<best){best=c;memcpy(b,x,n*8);}}}
 memcpy(x,b,n*8);coutr(p,x,det);return best;}
