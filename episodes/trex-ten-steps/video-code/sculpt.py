# T-Rex body from soft shapes (signed distance field) -> mesh with bone weights. x side, y up, z forward, metres
import numpy as np,json,sys
from multiprocessing import Pool
from skimage.measure import marching_cubes
rng=np.random.default_rng(5)
A=lambda *v:np.array(v,np.float32)
# joints of the resting pose
HD=A(0,4.62,3.42);PIT=np.radians(9);JO=np.radians(27)
def rx(a):c,s=np.cos(a),np.sin(a);return np.array([[1,0,0],[0,c,-s],[0,s,c]],np.float32)   # +a turns forward(z) down
RH=rx(PIT);JP=A(0,-.10,.22);RJ=RH@rx(JO)
KH=1.2
hw=lambda p:RH@A(*p)*KH+HD                       # head space -> world
jb=RH@JP*KH+HD
jw=lambda p:RJ@A(*p)*KH+jb
BN=['pelvis','chest','neck1','neck2','head','jaw','tail1','tail2','tail3','tail4']+[f'{n}{s}' for s in 'LR' for n in('thigh','shin','meta','toe','uarm','farm')]
J=dict(pelvis=(0,3.15,0),chest=(0,3.1,1.0),neck1=(0,3.45,2.25),neck2=(0,4.1,2.95),head=tuple(HD),jaw=tuple(jb),tail1=(0,3.25,-1.0),tail2=(0,3.3,-2.4),tail3=(0,3.35,-3.9),tail4=(0,3.45,-5.3))
for s,q in(('L',1),('R',-1)):J.update({'thigh'+s:(q*.55,3.12,0),'shin'+s:(q*.80,1.92,.72),'meta'+s:(q*.76,.98,-.22),'toe'+s:(q*.78,.22,.28),'uarm'+s:(q*.60,2.72,2.32),'farm'+s:(q*.80,2.28,2.10)})
P=[]  # kind cone: a,b,ra,rb,sx,k,bone
def cone(b,a,c,ra,rb,k=.18,sx=1.):P.append(('c',A(*a),A(*c),ra,rb,sx,k,BN.index(b)))
cone('pelvis',(0,3.18,-.55),(0,3.12,.5),.92,.98,.25,.80);cone('chest',(0,3.08,.5),(0,3.08,1.75),1.05,.98,.3,.80);cone('chest',(0,2.62,.6),(0,2.72,1.6),.72,.66,.3,.8)
cone('chest',(0,3.2,1.75),(0,3.42,2.3),.92,.74,.3,.80);cone('neck1',(0,3.42,2.25),(0,4.08,2.92),.74,.54,.3,.84);cone('neck2',(0,4.08,2.92),(0,4.62,3.30),.54,.47,.25,.86);cone('neck2',(0,3.75,3.02),(0,4.3,3.45),.30,.28,.2,.9)
cone('tail1',(0,3.22,-.6),(0,3.28,-2.4),.80,.50,.3,.82);cone('tail2',(0,3.28,-2.4),(0,3.35,-3.9),.50,.30,.2,.86);cone('tail3',(0,3.35,-3.9),(0,3.45,-5.3),.30,.16,.15,.9);cone('tail4',(0,3.45,-5.3),(0,3.62,-6.9),.16,.03,.1,1)
for s,q in(('L',1),('R',-1)):
    e=lambda v:(q*v[0],v[1],v[2]);k=J['shin'+s];m=J['meta'+s];t=J['toe'+s];th='thigh'+s
    cone(th,e((.46,3.2,-.05)),e((.70,2.45,.42)),.74,.54,.28,.72);cone(th,e((.70,2.45,.42)),k,.52,.34,.2,.85);cone(th,e((.56,2.9,-.5)),e((.74,2.0,.35)),.40,.26,.25,.8)
    cone('shin'+s,k,m,.33,.165,.12);cone('shin'+s,e((.82,1.72,.42)),e((.79,1.35,.10)),.27,.17,.2);cone('shin'+s,k,e((.81,1.90,.80)),.30,.27,.08)
    cone('meta'+s,m,t,.165,.175,.08);cone('meta'+s,m,e((.76,.9,-.30)),.15,.12,.08)
    for dx,dz,r in((-.30,.62,.115),(.02,.86,.13),(.34,.60,.115)):
        a=e((.78+dx*.25,.20,.36));mid=e((.78+dx*.72,.20,.30+dz*.55));b=e((.78+dx,.10,.28+dz));cone('toe'+s,a,mid,.16,r+.015,.07);cone('toe'+s,mid,b,r+.01,r*.72,.05)
        cone('toe'+s,mid,(mid[0],mid[1]-.04,mid[2]+.02),r+.03,r+.03,.04)
    cone('meta'+s,e((.68,.36,.14)),e((.60,.16,.0)),.07,.05,.05)
    a='uarm'+s;f='farm'+s;cone(a,e((.50,2.80,2.28)),e((.66,2.66,2.30)),.28,.19,.2);cone(a,J[a],J[f],.17,.12,.12);cone(f,J[f],e((.76,2.16,2.46)),.115,.075,.06)
    for dx in(-.05,.06):cone(f,e((.76,2.16,2.46)),e((.76+dx,2.05,2.63)),.055,.035,.03)
def box(p,z,w,top,bot,r):   # tapered rounded box along z in local space
    x,y,Z=np.abs(p[...,0]),p[...,1],p[...,2];W=np.interp(Z,z,w);t=np.interp(Z,z,top);b=np.interp(Z,z,bot);m=(t+b)/2;h=(t-b)/2
    q=np.stack([x-W+r,np.abs(y-m)-h+r,np.maximum(z[0]-Z,Z-z[-1])+r],-1);return np.sqrt((np.maximum(q,0)**2).sum(-1))+np.minimum(q.max(-1),0)-r
def sph(p,c,r,s=(1,1,1)):q=(p-A(*c))/A(*s);return (np.sqrt((q**2).sum(-1))-r)*min(s)
def seg(p,a,b,ra,rb):a,b=A(*a),A(*b);d=b-a;h=np.clip(((p-a)@d)/(d@d),0,1);return np.sqrt(((p-a-h[...,None]*d)**2).sum(-1))-(ra+(rb-ra)*h)
def smin(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b+(a-b)*h-k*h*(1-h)
smax=lambda a,b,k:-smin(-a,-b,k)
UW=([0,.35,.62,.95,1.25,1.52,1.66],[.34,.40,.33,.235,.215,.185,.10]);
def upper(p):
    q=p*1.;q[...,0]=np.abs(q[...,0])
    d=box(q,UW[0],UW[1],[.40,.47,.45,.41,.385,.30,.15],[-.20,-.17,-.12,-.09,-.075,-.05,.0],.085)
    d=smin(d,sph(q,(.33,.0,.26),.17,(.8,1.15,1.35)),.12)                # cheek
    d=smin(d,seg(q,(.245,.44,.50),(.21,.455,.72),.085,.05),.05)        # brow horn
    d=smin(d,seg(q,(.30,.10,.62),(.36,.06,.30),.05,.06),.06)
    for z,h,r in((.80,.425,.05),(.95,.415,.045),(1.08,.405,.05),(1.22,.39,.04)):d=smin(d,sph(q,(.03,h,z),r,(1.5,1,1.4)),.05)
    d=smin(d,seg(q,(.235,-.02,.8),(.17,.0,1.5),.045,.05),.05)          # lip line
    d=smax(d,-sph(q,(.315,.16,.93),.10,(.55,.9,1.5)),.09)              # hollow in front of the eye
    d=smax(d,-sph(q,(.372,.285,.565),.070),.04);d=smin(d,seg(q,(.330,.385,.46),(.338,.335,.68),.045,.034),.03);d=smin(d,seg(q,(.335,.20,.50),(.325,.21,.62),.026,.022),.03)
    d=smax(d,-sph(q,(.165,.215,1.54),.036,(.8,.8,1.5)),.02)            # nostril
    d=smax(d,-box(q,[.05,.4,.9,1.4,1.52],[.23,.26,.165,.13,.05],[.02,.04,.06,.05,.0],[-.5]*5,.05),.03) # roof of the mouth
    return d
def lower(p):
    q=p*1.;q[...,0]=np.abs(q[...,0]);d=box(q,[-.10,.25,.6,1.0,1.30,1.42],[.30,.30,.225,.175,.145,.08],[.03,.035,.03,.03,.045,.03],[-.27,-.29,-.235,-.205,-.21,-.10],.115)
    d=smin(d,sph(q,(.25,-.10,.12),.13,(.7,1.1,1.9)),.10);d=smin(d,seg(q,(.19,-.11,.5),(.12,-.09,1.25),.05,.04),.05)
    d=smax(d,-box(q,[-.2,.3,.8,1.2,1.32],[.19,.20,.14,.10,.03],[.4]*5,[-.09,-.09,-.06,-.03,.02],.04),.03)
    return d
tongue=lambda p:smin(seg(p,(0,-.05,.05),(0,-.02,.6),.115,.105),seg(p,(0,-.02,.6),(0,.03,1.06),.105,.05),.05)
def field(p,full=False):
    out=[];d=None;g=np.full(p.shape[:-1]+(len(BN),),9.,np.float32) if full else None
    for _,a,b,ra,rb,sx,k,bn in P:
        q=p*A(1/sx,1,1);aa=a*A(1/sx,1,1);bb=b*A(1/sx,1,1);v=bb-aa;h=np.clip(((q-aa)@v)/(v@v),0,1);e=(np.sqrt(((q-aa-h[...,None]*v)**2).sum(-1))-(ra+(rb-ra)*h))*sx
        d=e if d is None else smin(d,e,k)
        if full:g[...,bn]=np.minimum(g[...,bn],e)
    h=(p-HD)@RH/KH;j=(p-jb)@RJ/KH;u=upper(h)*KH;l=lower(j)*KH;to=tongue(j)*KH
    near=h[...,2]>-.6
    d=np.where(near,smin(d,u,.20),d)
    thr=seg(h,(0,-.10,.55),(0,-.16,-.05),.17,.10)*KH                       # throat
    d=np.where(near,smax(d,-thr,.05),d)
    d=np.where(near,smin(d,l,.045),d);d=np.where(near,smin(d,to,.02),d)
    web=seg(np.stack([np.abs(h[...,0]),h[...,1],h[...,2]],-1),(.255,-.12,.40),(.24,-.32,.40),.035,.035)*KH;d=np.where(near,smin(d,web,.07),d)   # skin between the jaws
    if full:g[...,4]=np.minimum(g[...,4],u);g[...,5]=np.minimum(np.minimum(g[...,5],l),to);return d,g,h,j,to
    # wrinkles and soft folds
    x,y,z=p[...,0],p[...,1],p[...,2]
    nk=np.exp(-((z-2.75)/.75)**2)*np.exp(-((y-3.9)/.8)**2);s=(z*.72+y*.70);f=np.sin(s*17+2.1*np.sin(x*5+y*2)+1.3*np.sin(z*3.1));d=d+.016*nk*np.maximum(f,0)
    lg=np.exp(-((z-.35)/.6)**2)*np.exp(-((y-2.2)/.55)**2);d=d+.010*lg*np.maximum(np.sin((y*1.0-z*.5)*21+1.6*np.sin(x*9)),0)
    be=np.exp(-((y-2.45)/.45)**2)*(z>-.2)*(z<2.3);d=d+.012*be*np.maximum(np.sin(z*15+2*np.sin(y*4)),0)
    d=d+.010*np.sin(x*7.3+1)*np.sin(y*6.1)*np.sin(z*5.7)
    return d
def axis(pts):   # list of (position, step)
    o=[pts[0][0]]
    while o[-1]<pts[-1][0]:o.append(o[-1]+np.interp(o[-1],[a for a,_ in pts],[b for _,b in pts]))
    return np.array(o,np.float32)
F=float(sys.argv[1]) if len(sys.argv)>1 else 1.
X=axis([(-1.45,.04*F),(-.5,.026*F),(-.42,.014*F),(.42,.014*F),(.5,.026*F),(1.45,.04*F)]);Y=axis([(-.05,.026*F),(.5,.028*F),(1,.036*F),(3.3,.036*F),(3.75,.015*F),(5.5,.015*F)]);Z=axis([(-7.05,.07*F),(-3,.055*F),(-.8,.036*F),(2.9,.034*F),(3.3,.0145*F),(5.75,.0145*F)])
def slab(i):
    zz=Z[i];g=np.stack(np.meshgrid(X,Y,zz,indexing='ij'),-1).astype(np.float32);return field(g)
if __name__=='__main__':
    print(len(X),len(Y),len(Z),len(X)*len(Y)*len(Z)/1e6,'M')
    with Pool(4) as pl:vol=np.concatenate(pl.map(slab,np.array_split(np.arange(len(Z)),max(8,len(Z)//10)),chunksize=1),2)
    v,f,_,_=marching_cubes(vol,0.);
    ip=lambda ax,c:np.interp(c,np.arange(len(ax)),ax);v=np.stack([ip(X,v[:,0]),ip(Y,v[:,1]),ip(Z,v[:,2])],1).astype(np.float32)
    # drop small loose pieces
    from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components
    n=len(v);e=np.concatenate([f[:,[0,1]],f[:,[1,2]]]);_,lab=connected_components(coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(n,n)),directed=False);big=np.bincount(lab).argmax();keep=lab==big;mp=np.cumsum(keep)-1;f=mp[f[keep[f].all(1)]];v=v[keep]
    fn=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]);N=np.zeros_like(v)
    for i in range(3):np.add.at(N,f[:,i],fn)
    N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
    c=v+N*.02;
    d0=field(c[:2000]).mean();
    if d0<0:f=f[:,::-1];N=-N
    D=[field(q,True) for q in np.array_split(v,40)];g,h,j,to=[np.concatenate([q[i] for q in D]) for i in(1,2,3,4)]
    tau=np.full(len(v),.10);tau[(h[:,2]>.0)]=.035;w=np.exp(-np.maximum(g-g.min(1,keepdims=True),0)/tau[:,None])
    o=np.argsort(-w,1)[:,:4];ww=np.take_along_axis(w,o,1);ww/=ww.sum(1,keepdims=True)
    # mouth inside
    hn=N@RH;jn=N@RJ;ax=np.abs(v[:,0]);UWi=np.interp(h[:,2],*UW);LWi=np.interp(j[:,2],[-.1,.25,.6,1.0,1.3,1.42],[.30,.30,.225,.175,.145,.08])
    mu=((ax<UWi*KH-.075)&(h[:,1]<.065)&(h[:,2]>-.05)&(h[:,2]<1.55)&(hn[:,1]<.35)&(j[:,1]>-.02)&(g[:,5]>g[:,4]))|((ax<LWi*KH-.075)&(j[:,1]>-.12)&(jn[:,1]>-.2)&(j[:,2]>-.05)&(j[:,2]<1.30)&(h[:,1]<.0))|((to<.012)&(h[:,1]<.05))
    m=mu.astype(np.float32);deep=np.clip((.75-h[:,2])/.8,0,1)*m
    for _ in range(2):   # soften the edge
        a=np.zeros(len(v));k=np.zeros(len(v))
        for x,y in((0,1),(1,2),(2,0)):np.add.at(a,f[:,x],m[f[:,y]]);np.add.at(k,f[:,x],1)
        m=(m+a/np.maximum(k,1))/2
    ton=(to<.012)&mu
    b=b''.join([v.astype('<f4').tobytes(),N.astype('<f4').tobytes(),np.stack([m,deep,ton],1).astype('<f4').tobytes(),o.astype('<u2').tobytes(),ww.astype('<f4').tobytes(),f.astype('<u4').tobytes()])
    open('rex.bin','wb').write(b)
    json.dump(dict(nv=len(v),nf=len(f),bones=BN,J={k:[float(x) for x in q] for k,q in J.items()},RH=RH.tolist(),RJ=RJ.tolist(),KH=KH),open('rex.json','w'));print(len(v),len(f),'flip',d0<0,'size',len(b)/1e6)
