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

def concrete():
    r=np.random.default_rng(11);b=fb(r,1.8);n=fb(r,1.15);f=fb(r,.7);st=fb(r,1.5,.09,1);pores=S(fb(r,.55),2.1,2.6);cr=1-S(np.abs(fb(r,1.45)),.0,.028);cr*=S(fb(r,1.8),.3,.9)
    c=mix(rgb(.40,.39,.365),rgb(.235,.235,.225),S(b+n*.4,-1.5,1.5))*(1+.05*f[...,None]);c=c*(1-.62*S(st+b*.4,.4,2.1)[...,None]);c=mix(c,rgb(.12,.145,.08),S(fb(r,1.7)+n*.3,1.1,2.1)*.75);c=mix(c,rgb(.27,.13,.06),S(fb(r,1.4,.06,1),1.7,2.4)*.55);c=c*(1-.75*cr[...,None])*(1-.6*pores[...,None])
    chip=S(fb(r,1.5),1.65,1.75);c=mix(c,rgb(.33,.27,.22),chip);out('concrete',c,b*.05+n*.05+f*.012-cr*.3-pores*.2-chip*.22,.86+n*.03,13)
def asphalt():
    r=np.random.default_rng(12);b=fb(r,1.8);n=fb(r,1.1);f=fb(r,.35);c1=np.abs(fb(r,1.5));c2=np.abs(fb(r,1.35));cr=np.maximum(1-S(c1,0,.022),(1-S(c2,0,.03))*S(b,.1,.8))
    c=mix(rgb(.115,.115,.118),rgb(.062,.062,.066),S(b+n*.5,-1.5,1.5))*(1+.20*f[...,None]);w=S(blur(cr,5),.05,.22)*S(n+b,.0,1.2);c=c*(1-.8*cr[...,None]);c=mix(c,rgb(.10,.125,.05),w*.85)
    leaf=S(fb(r,1.0,1,.7),2.0,2.25);c=mix(c,rgb(.23,.13,.05),leaf*.8);out('asphalt',c,f*.045+n*.03-cr*.4+w*.22+leaf*.1,.9-.08*S(b,0,2),11)
def wallp():
    r=np.random.default_rng(13);b=fb(r,1.8);n=fb(r,1.1);u=X*8;v=Y*8;i=np.floor(u);g=u-i;q=v-np.floor(v+0);stripe=S(np.abs(g-.5),.36,.40);
    a=((X*4+(np.floor(Y*4)%2)*.5)%1-.5);d=(Y*4)%1-.5;th=np.arctan2(d,a);rad=np.hypot(a,d);fl=1-S(rad-(.15+.07*np.cos(5*th)),0,.03);core=1-S(rad,.035,.055)
    c=mix(rgb(.36,.335,.25),rgb(.255,.265,.20),stripe);c=mix(c,rgb(.30,.13,.115),fl*.75);c=mix(c,rgb(.42,.33,.15),core*.8);c=c*(1-.45*S(b+n*.3,.1,1.9)[...,None]);c=c*(1-.5*S(fb(r,1.5,.1,1),.8,2.2)[...,None])
    p=S(fb(r,1.45)+b*.4,1.35,1.42);c=mix(c,rgb(.40,.385,.35),p);c=mix(c,rgb(.07,.08,.06),S(fb(r,1.6),1.4,2.3)*.8);out('wallp',c,n*.02-p*.2+fl*.02,.88+0*b,11)
def tiles():
    r=np.random.default_rng(14);P=6;i=np.floor(X*P);j=np.floor(Y*P);f=np.minimum(np.minimum(X*P-i,1-(X*P-i)),np.minimum(Y*P-j,1-(Y*P-j)));e=S(f,.012,.03);k=((i+j)%2);t=r.random((P,P))[j.astype(int),i.astype(int)];n=fb(r,1.3);b=fb(r,1.8)
    c=mix(rgb(.30,.285,.25),rgb(.10,.12,.115),k)*(.8+.35*t[...,None]);c=c*(1-.55*S(b+n*.5,-.2,2)[...,None])*(.3+.7*e[...,None]);out('tiles',c,e*.25+n*.03+t*.05,.55+.25*S(b,-1,1),10)
if __name__=='__main__':
    with ProcessPoolExecutor(4) as p:list(p.map(globals().get,[]));[x.result() for x in [p.submit(f) for f in(concrete,asphalt,wallp,tiles)]]
