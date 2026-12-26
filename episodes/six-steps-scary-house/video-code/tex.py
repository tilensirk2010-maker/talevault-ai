import numpy as np,subprocess,sys
from concurrent.futures import ProcessPoolExecutor
N=1024
def fb(rng,b=1.8,ax=1,ay=1,lo=0,n=N):
    f=np.fft.fft2(rng.normal(size=(n,n)));kx=np.fft.fftfreq(n)*n*ax;ky=(np.fft.fftfreq(n)*n*ay)[:,None];k=np.sqrt(kx**2+ky**2);k[0,0]=1
    m=k**(-b/1.0);m[k<max(lo,1e-9)]=0;m[0,0]=0;x=np.fft.ifft2(f*m).real;x-=x.mean();return x/x.std()
S=lambda x,a,b:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
def blur(x,s):
    k=np.fft.fftfreq(N);g=np.exp(-2*(np.pi*s)**2*(k**2+k[:,None]**2));return np.fft.ifft2(np.fft.fft2(x)*g).real
def out(name,c,h,ro,ns):
    ao=np.clip(1-np.clip(blur(h,10)-h,0,1)*.9/ (h.std()*3+1e-6)*.6,.35,1)
    c=np.clip(c*ao[...,None],0,1);dx=(np.roll(h,1,1)-np.roll(h,-1,1))*ns;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*ns
    n=np.stack([dx,dy,np.ones_like(h)],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True)
    for t,a in(('c',c),('n',n*.5+.5),('r',np.repeat(np.clip(ro,0.03,1)[...,None],3,-1))):
        subprocess.run(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{N}x{N}','-i','-',f'tex/{name}_{t}.png'],input=(a*255).astype(np.uint8).tobytes())
Y,X=np.mgrid[0:N,0:N]/N
rgb=lambda *a:np.array(a)[None,None]
mix=lambda a,b,m:a*(1-m[...,None])+b*m[...,None]
def siding():
    r=np.random.default_rng(1);P=8;y=Y*P;i=np.floor(y).astype(int);f=y-i
    grain=fb(r,1.1,1,.05);g2=fb(r,1.5,1,.12);big=fb(r,1.9);joint=r.random(P);h=(f)*.9 # lap boards
    gap=S(f,.0,.05);h=h*.6*gap;xj=np.abs((X-joint[i]+.5)%1-.5);jm=1-S(xj,.001,.003);tone=(r.random(P)[i]-.5)*.22
    peel=S(fb(r,1.35,1,.35)+big*.6+(.5-f)*.7,.1,.38)
    wood=mix(rgb(.30,.25,.20),rgb(.13,.105,.085),S(grain+g2*.5,-1.2,1.2))+tone[...,None]*.3
    paint=mix(rgb(.56,.56,.52),rgb(.40,.41,.38),S(big+grain*.3,-1,1.6))+tone[...,None]*.35
    c=mix(paint,wood,peel);stain=S(fb(r,1.5,.12,1)+big*.5,.3,1.8);c=c*(1-.5*stain[...,None])*mix(rgb(1,1,1),rgb(.75,.85,.62),S(fb(r,1.7),.8,2)*.7)
    c=c*(.25+.75*gap[...,None])*(1-.7*jm[...,None]);h=h+(1-peel)*.10+grain*.018-jm*.2
    for q in range(P):
        for xx in(joint[q]+.012,joint[q]-.012,(joint[q]+.5)%1):
            d=np.hypot((X-xx+.5)%1-.5,(Y*P-(q+.72))/P);m=1-S(d,.002,.004);run=(1-S(np.abs((X-xx+.5)%1-.5),.001,.006))*(f>.72)*S(1-f,0,.3)
            c=c*(1-.7*m[...,None])+rgb(.25,.10,.03)*run[...,None]*.25
    out('siding',c,h,.82-.2*(1-peel)+grain*.03,26)
def plank():
    r=np.random.default_rng(2);P=5;x=X*P;i=np.floor(x).astype(int);f=x-i;g=fb(r,1.1,.05,1);big=fb(r,1.8);tone=(r.random(P)[i]-.5)*.3;e=S(f,0,.03)*S(1-f,0,.03)
    c=mix(rgb(.27,.22,.17),rgb(.10,.08,.06),S(g+big*.4,-1.3,1.3))*(1+tone[...,None])*(.15+.85*e[...,None]);cr=S(fb(r,1.2,.03,1),1.5,2.2);c=c*(1-.7*cr[...,None]);out('plank',c,e*.4+g*.03-cr*.12,.85+g*.04,22)
def shingle():
    r=np.random.default_rng(3);R=10;C=12;y=Y*R;i=np.floor(y).astype(int);f=y-i;x=X*C+(i%2)*.5+(r.random(R)*.3)[i];j=np.floor(x).astype(int)%C;g=x-np.floor(x)
    rn=r.random((R,C));a=rn[i,j];b=r.random((R,C))[i,j];edge=.94-.12*b;miss=(a>.94);e=S(g,0,.05)*S(1-g,0,.05);low=S(edge-f,0,.03) if 0 else S(1-f,0,.06)
    n=fb(r,1.2,1,.3);big=fb(r,1.9);c=mix(rgb(.17,.16,.165),rgb(.075,.07,.075),S(n,-1.4,1.4))*(.65+.8*a[...,None])
    moss=S(big+n*.35-(e-.5)*.4,.7,1.6);c=mix(c,rgb(.12,.15,.06),moss*.8);sh=S(f,0,.18);c=c*(.2+.8*(e*sh)[...,None]);c[miss]*=.25
    h=f*.7*e+n*.03+(b-.5)*.18*e+moss*.1;h=np.where(miss,h*.2,h);out('shingle',c,h,.88-.1*a+moss*.1,24)
def ground():
    r=np.random.default_rng(4);b1=fb(r,1.7);n=fb(r,1.15);fine=fb(r,.7);c=mix(rgb(.17,.13,.095),rgb(.075,.058,.045),S(b1+n*.5,-1.4,1.4));h=b1*.12+n*.10+fine*.018
    for k,(cnt,sz) in enumerate(((900,.006),(260,.013),(60,.022))):
        for _ in range(cnt):
            cx,cy,s=r.integers(0,N),r.integers(0,N),sz*N*(.6+r.random()*.8);R=int(s*1.7)+2;yy,xx=np.mgrid[-R:R,-R:R];a=r.random()*3.14;u=xx*np.cos(a)+yy*np.sin(a);v=-xx*np.sin(a)+yy*np.cos(a)
            d=np.sqrt((u/s)**2+(v/(s*(.55+.35*r.random())))**2)+.12*np.sin(np.arctan2(v,u)*3+a);m=1-S(d,.8,1.);iy=(cy+yy)%N;ix=(cx+xx)%N;t=.12+.16*r.random();col=np.array([t*1.06,t,t*.92])
            c[iy,ix]=c[iy,ix]*(1-m[...,None])+col*m[...,None]*(.8+.12*n[iy,ix])[...,None];h[iy,ix]=h[iy,ix]*(1-m)+m*(h[iy,ix].mean()+.35*np.sqrt(np.clip(1-d*d,0,1))*(s/12))
    leaf=S(fb(r,1.1,1,.7),1.7,2.);c=mix(c,rgb(.22,.12,.05),leaf*.7);out('ground',c,h,.93-S(h,.2,.8)*.15,9)
def bark():
    r=np.random.default_rng(5);n=fb(r,1.25,.18,1);m=np.abs(n);cr=1-S(m,0,.35);d=fb(r,1.0);c=mix(rgb(.20,.175,.15),rgb(.05,.042,.036),cr)*(1+.12*d[...,None]);out('bark',c,-cr*.5+d*.05,.92+0*n,14)
def stone():
    r=np.random.default_rng(6);R=8;C=4;y=Y*R;i=np.floor(y).astype(int);f=y-i;x=X*C+(i%2)*.5;j=np.floor(x).astype(int)%C;g=x-np.floor(x);w=fb(r,1.5)*.012;e=S(np.minimum(f,1-f)+w*2,.05,.12)*S(np.minimum(g,1-g)*2+w*2,.05,.12)
    a=r.random((R,C))[i,j];n=fb(r,1.2);c=mix(rgb(.12,.115,.105),mix(rgb(.30,.17,.13),rgb(.17,.10,.085),a),e)*(1+.18*n[...,None]);ms=S(fb(r,1.8),.6,1.8);c=mix(c,rgb(.12,.15,.07),ms*.6);out('stone',c,e*.5+n*.05+a*.12*e,.9+0*n,18)
def rust():
    r=np.random.default_rng(7);n=fb(r,1.4);d=fb(r,1.);m=S(n+d*.4,-.3,.9);c=mix(rgb(.055,.055,.06),mix(rgb(.30,.13,.05),rgb(.16,.065,.03),S(d,-1,1)),m);out('rust',c,m*.25+d*.06,.45+.5*m,10)
def noise():
    r=np.random.default_rng(8);a=[S(fb(r,b),-2.4,2.4) for b in(1.6,1.6,1.9)];subprocess.run(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{N}x{N}','-i','-','tex/noise.png'],input=(np.stack(a,-1)*255).astype(np.uint8).tobytes())
def run(f):globals()[f]();return f
if __name__=='__main__':
    import os;os.makedirs('tex',exist_ok=True);fs=sys.argv[1:] or 'siding plank shingle ground bark stone rust noise'.split()
    with ProcessPoolExecutor(3) as p:print(list(p.map(run,fs)))
