// Local checker for BOUND.md. All inequality tests use outward-rounded dyadic intervals.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
using namespace std;
using Z = int64_t;
using Wide = __int128;
constexpr int bits = 43;
constexpr Z U = Z(1) << bits, limit = Z(1) << 61;
#define require(p) do{if(!(p)){fprintf(stderr,"error at %d\n",__LINE__);exit(1);}}while(0)
struct I {
    Z l,h;
    I(Z x=0) : I(Wide(x)*U,Wide(x)*U) {}
    I(Wide a,Wide b) : l(Z(a)),h(Z(b)) {require(-limit<=a && a<=b && b<=limit);}
    Z mag() const {return max(-l,h);}
};
I hull(I a,I b){return {min(a.l,b.l),max(a.h,b.h)};}
I abs(I v){return {max(Z(0),max(v.l,-v.h)),v.mag()};}
I operator+(I a,I b){return {a.l+b.l,a.h+b.h};}
I operator-(I a,I b){return {a.l-b.h,a.h-b.l};}
I operator-(I a){return {-a.h,-a.l};}
I operator*(I a,I b){
    Wide x=Wide(a.l)*b.l, y=Wide(a.l)*b.h, z=Wide(a.h)*b.l, w=Wide(a.h)*b.h;
    return {min({x,y,z,w})>>bits,(max({x,y,z,w})+U-1)>>bits};
}
I operator/(I a,Z b){
    require(b>0);
    return {(a.l-(a.l<0 ? b-1 : 0))/b,(a.h+(a.h>0 ? b-1:0))/b};
}
I inv(I a){
    require(a.l>0);
    return {Wide(U)*U/a.h,(Wide(U)*U+a.l-1)/a.l};
}
Z root(Z x){
    require(x>=0);
    Wide t=Wide(x)*U;
    Z r=Z(sqrt((long double)t));
    if (Wide(r)*r>t) --r;
    if (Wide(r+1)*(r+1)<=t) ++r;
    require(Wide(r)*r<=t && Wide(r+1)*(r+1)>t);
    return r;
}
I sqr(I a){return abs(a)*abs(a);}
I rt(I a){return {root(a.l),root(a.h)+1};}
I rational(Z a,Z b){
    // The constants in this proof are small enough for a*U in 128 bits.
    require(b>0);
    Wide x=Wide(a)*U;
    return {(x-(a<0?b-1:0))/b,(x+(a>0?b-1:0))/b};
}
struct C { I x,y; };
C operator+(C a,C b){return {a.x+b.x,a.y+b.y};}
C operator*(C a,C b){return {a.x*b.x-a.y*b.y,a.y*b.x+a.x*b.y};}
C operator*(C a,I b){return {a.x*b,a.y*b};}
constexpr int N=10;
constexpr Z coeff[N][7]={
 {0,-267291,543404,-663989,685057,33386,625381},
 {0,180556,-111167,247615,606499,6676,-81808},
 {6352914,3842031,1678096,-656146,-534580,-1028839,262303},
 {4235276,-2049393,4240655,274889,648115,-515300,-456249},
 {0,285075,-854320,522429,-389077,292551,-730668},
 {370689,244913,-725037,9151,103510,-181601,21532},
 {303291,436903,1086724,-1586736,-713528,-499331,-41109},
 {0,-290833,643683,831,-10548,304720,105603},
 {599104,-3890,726667,1251976,-1241582,377300,-110655},
 {524216,-350292,1410858,-1391409,-504159,-1158604,84234}};
I poly[N][8];
const I factor=rational(1011,1000), sqrt3=rt(3);
void init(){
    Z total=0;
    for(int j=0;j<N;++j){
        int m=2*j+1;
        total+=coeff[j][0];
        if(m==1 || m%3==0)require(coeff[j][0]==0);
        if(m%6==5){
            Z a=coeff[j][0],b=coeff[j+1][0];
            require(5*(m+1)*(a-b)==6*(a+b));
        }
    }
    require(total==12385490);
    // In powers of X-2.5, with b=(X-2.5)*2/3 and (X-1)(X-3)=X'^2+X'-3/4.
    for(int j=0;j<N;++j) {
        auto c=[](Z n){return rational(n,100000000);};
        auto [a,b,d,e,f,g,h]=coeff[j];
        I t[6]={c(b-e+g),c(d-3*f+5*h)*2/3,c(2*e-8*g)*4/9,c(4*f-20*h)*8/27,c(8*g)*16/81,c(16*h)*32/243};
        int s=(j%6==2||j%6==3)?-1:1;
        poly[j][0]=c(a)+c(a*(s-1))*3/4;
        poly[j][1]=c(a*(s-1))/2;
        for(int k=0;k<6;++k) {
            poly[j][k]=poly[j][k]-t[k]*3/4;
            poly[j][k+1]=poly[j][k+1]+t[k];
            poly[j][k+2]=poly[j][k+2]+t[k];
        }
    }
}
using Harm=array<C,N>;
constexpr int steps=560;
Harm directions[2*steps];
void angles(){
    static_assert(steps%16==0);
    // tan(theta/2) = i/steps on the first quadrant. Add another quarter turn.
    for(Z i=0;i<steps;++i){
        Z den=steps*steps+i*i;
        C u={rational(steps*steps-i*i,den),rational(2*i*steps,den)};
        for(int k=0;k<2;++k){
            C z=u;
            for(C &q:directions[i+k*steps]) {q=z; z=z*(u*u);}
            u={-u.y,u.x};
        }
    }
}
using Triple=array<I,3>;
struct V{Triple X;Z margin;};
I heron(Triple p){auto [x,y,z]=p;return x*y*4-sqr(x+y-z);}
Z margin(Triple X){
    auto [x,y,z]=X;
    require(x.l==x.h && y.l==y.h && z.l==z.h);
    require(U<=x.l && x.l<=y.l && y.l<=z.l && z.l<=4*U && z.l<=x.l+y.l+U);
    if(y.l==U && (z.l==U||z.l==3*U))return 0; // Two exact identities in BOUND.md.
    I H=heron(X),h=rt(H),E=factor*(h-sqrt3)/4;
    C vs[3]={C{z+x-y,h}*(inv(rt(x*z))/2), C{z+y-x,-h}*(inv(rt(y*z))/2), C{-1,0}};
    Harm S{};
    for(int i=0;i<3;++i){
        I r=rt(X[i]),t=X[i]-rational(5,2);
        C u=vs[i],v=u;
        for(int j=0;j<N;++j){
            I p=poly[j][7];
            for(int k=6;k>=0;--k)p=p*t+poly[j][k];
            S[j]=S[j]+v*(r*p);
            v=v*(u*u);
        }
    }
    I slope;
    for(int j=0;j<N;++j)slope=slope+(abs(S[j].x)+abs(S[j].y))*((2*j+1)*(2*j+1));
    for(int q:{16,4,1}){
        Z worst=0;
        for(int i=0;i<2*steps;i+=q){
            I s;
            for(int j=0;j<N;++j)s=s+S[j].x*directions[i][j].x-S[j].y*directions[i][j].y;
            worst=max(worst,s.mag());
        }
        Z val=E.l-worst-(slope*(q*q)/(2*steps*steps)).h;
        if(val>E.h/5 || (q==4 && val>E.h/18) || q==1) {
            if(val<=0) {
                fprintf(stderr,"nonpositive margin %.12g for %.12g %.12g %.12g\n",double(val)/U,double(x.l)/U,double(y.l)/U,double(z.l)/U);
                exit(1);
            }
            return val;
        }
    }
    exit(2);
}
// Sum of bounds on m^2|A|, m|A|, 2m|A'| and |A''|, where A=sqrt(X)p(X).
struct Der {I u,v,w,t;};
Der derivatives(I x){
    I r=rt(x), h=inv(r), b=x-rational(5,2);
    Der result{};
    for(int j=0;j<N;++j){
        I p=poly[j][7],d,dd;
        for(int k=6;k>=0;--k){
            dd=dd*b+2*d;
            d=d*b+p;
            p=p*b+poly[j][k];
        }
        I a=abs(r*p),ap=abs(r*d+h*p/2),app=abs(r*dd+h*d-h*h*h*p/4);
        int m=2*j+1;
        result.u=result.u+a*(m*m);
        result.v=result.v+a*m;
        result.w=result.w+ap*(2*m);
        result.t=result.t+app;
    }
    return result;
}
using Tet=array<V,4>;
struct Bounds {
    Triple X;
    I H,hi,ri;
    Der D[3];
    Bounds(const Tet &T):X(T[0].X) {
        for(auto &v:T)for(int i=0;i<3;++i)X[i]=hull(X[i],v.X[i]);
        H=heron(X);H.l=max(H.l,Z(3*U));require(H.l<=H.h);hi=inv(H);ri=inv(rt(H));
        for(int i=0;i<3;++i)D[i]=derivatives(X[i]);
    }
    Z bound(Triple d)const{
        auto [x,y,z]=X;
        auto [dx,dy,dz]=d;
        I c=dx+dy-dz, dh=(dx*y+x*dy)*4-(x+y-z)*c*2, ddh=dx*dy*8-sqr(c)*2;
        I M=factor*ddh*ri/8;
        for(int i=0;i<3;++i)M=M+D[i].t*sqr(d[i]);
        for(int i=0;i<2;++i){
            I A=z+X[i]-X[1-i],da=dz+d[i]-d[1-i],ix=inv(X[i]),iz=inv(z);
            I invg=ri*ix*iz/4;
            I dt=abs(A*dh/2-H*da)*invg;
            I ddt=abs(A*ddh-da*dh)*invg/2+dt*(abs(dh)*hi/2+abs(d[i])*ix+abs(dz)*iz);
            M=M+D[i].u*sqr(dt)+D[i].v*ddt+D[i].w*abs(d[i])*dt;
        }
        return M.h;
    }
};
long long countT=0,leaves=0;
int depthMax=0;
void visit(Tet T,int depth=0){
    ++countT;
    require(depth<96);
    int l=0,r=0; Z worst=0;
    for(int i=0;i<4;++i)for(int j=0;j<i;++j)for(int k=0;k<3;++k){
        Z span=(T[i].X[k]-T[j].X[k]).mag();
        if (span>U && span>worst){l=i;r=j;worst=span;}
    }
    if(!worst){
        Bounds B(T);
        for(int i=0;i<4;++i)for(int j=0;j<i;++j){
            Triple d;
            for(int k=0;k<3;++k)d[k]=T[i].X[k]-T[j].X[k];
            Z deficit=B.bound(d)-2*(T[i].margin+T[j].margin);
            if(deficit>worst){l=i;r=j;worst=deficit;}
        }
    }
    if(!worst){++leaves; depthMax=max(depthMax,depth);return;}
    Triple m;
    for(int k=0;k<3;++k)m[k]=(T[l].X[k]+T[r].X[k])/2;
    V v{m,margin(m)};
    V prev=T[l]; T[l]=v; visit(T,depth+1);
    T[l]=prev; T[r]=v; visit(T,depth+1);
}
int main(){
    init();angles();
    auto pt=[](I x,I y,I z){Triple t={x,y,z};return V{t,margin(t)};};
    V a=pt(1,1,1),b=pt(1,1,3),c=pt(1,2,4),d=pt(1,4,4),e=pt(4,4,4),f=pt(rational(3,2),rational(3,2),4);
    for(Tet T:{Tet{a,b,c,f},Tet{a,c,d,f},Tet{a,d,e,f}}){
        visit(T);
        printf("checked %lld tetrahedra, %lld leaves, depth %d\n",countT,leaves,depthMax);fflush(stdout);
    }
}
