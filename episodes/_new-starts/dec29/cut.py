import subprocess,sys,numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy import ndimage as nd
F='/home/user/talevault-ai/episodes/_thumbnails/..'
FT='/tmp/claude-0/s/190609863419/scratchpad/re/baloo.ttf'
def rd(f,a,n,W,H):
    r=subprocess.run(['ffmpeg','-nostdin','-v','error','-ss',f'{max(0,a/30-.001):.4f}','-i',f,'-frames:v',str(n),'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return np.frombuffer(r,np.uint8).reshape(-1,H,W,3)
def cap(fr,st):
    H,W,_=fr.shape;a,b=int(.69*H),int(.80*H);z=fr[a:b].astype(int);w=(z.min(2)>214)&(z.max(2)-z.min(2)<26)
    l,n=nd.label(w);keep=np.zeros_like(w)
    for i,s in enumerate(nd.find_objects(l)):
        h=s[0].stop-s[0].start;ww=s[1].stop-s[1].start;x=(s[1].start+s[1].stop)/2
        if h>.0085*H and ww<.14*W and .1*W<x<.9*W and s[0].start>2 and s[0].stop<b-a-2 and .010*H<(s[0].start+s[0].stop)/2:keep|=l==i+1
    if not keep.any():return None
    ys,xs=np.where(keep);big=nd.binary_dilation(keep,iterations=st)
    # dots of i and j close to the word
    m=nd.gaussian_filter(big.astype(float),.7);return a,b,m
def go(film,W,H,end,ins,out,box=None):
    O=rd(film,0,end,W,H);print(film,O.shape);N=O.copy();st=max(3,round(W*.0085))
    for a,b,src,(cx,y0,h) in ins:
        n=b-a;B=rd(film,src,n,W,H).copy()
        if film=='duck.mp4' and a==0:
            for q in B:
                c=cap(q,17)
                if c:
                    u,v,m=c;z=q[u:v];w=m>.02
                    for y in np.where(w.any(1))[0]:
                        g=np.where(~w[y])[0];xs=np.where(w[y])[0];i=np.clip(np.searchsorted(g,xs),1,len(g)-1);l,r=g[i-1],g[i];t=((xs-l)/np.maximum(r-l,1))[:,None];z[y,xs]=z[y,l]*(1-t)+z[y,r]*t
        for k in range(n):
            z=h*(1-.05*k/n);x=min(max(cx-z/2,0),1-z);y=y0+(h-z)*.5
            im=Image.fromarray(B[min(k,len(B)-1)]).resize((W,H),Image.LANCZOS,box=(x*W,y*H,(x+z)*W,(y+z)*H));q=np.asarray(im).astype(float)
            c=cap(O[a+k],st)
            if c:
                u,v,m=c;o=O[a+k][u:v].astype(float);wh=((o.min(2)-90)/120).clip(0,1)[...,None];tx=wh*o+(1-wh)*np.array([20,16,20.]);q[u:v]=q[u:v]*(1-m[...,None])+tx*m[...,None]
            N[a+k]=q.clip(0,255)
    if box:
        a,b,L,y=box;f=ImageFont.truetype(FT,int(W*.075))
        try:f.set_variation_by_name('Bold')
        except Exception:pass
        for k in range(a,b):
            im=Image.fromarray(N[k]);d=ImageDraw.Draw(im);wd=max(d.textlength(l,font=f) for l in L);p=W*.035;lh=W*.088;x0=(W-wd)/2-p;d.rounded_rectangle((x0,y*H,W-x0,y*H+lh*len(L)+p*1.2),W*.02,fill='#fff6e6',outline='#cc3340',width=max(3,W//240))
            for i,l in enumerate(L):d.text((W/2,y*H+p*.6+lh*(i+.5)),l,font=f,fill='#cc3340',anchor='mm')
            N[k]=np.asarray(im)
    p=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-qp','6','-preset','veryfast','-pix_fmt','yuv444p',out+'.a.mkv'],stdin=subprocess.PIPE) if 0 else subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-qp','6','-preset','veryfast','-pix_fmt','yuv444p',out+'.a.mkv'],stdin=subprocess.PIPE)
    p.stdin.write(N.tobytes());p.stdin.close();p.wait()
f=lambda t:round(t*30)
J={'duck':lambda:go('duck.mp4',720,1280,f(4),[(0,f(1.2),f(40.2)+8,(.57,.10,.74)),(54,78,f(24.0)+6,(.5,.22,.46))],'duck',(0,f(1.2),['WHY IS A DUCK','ON TRIAL?!'],.09)),
'stat':lambda:go('stat.mp4',1080,1920,f(9.9),[(f(1.9),f(2.7),f(19.5),(.5,.24,.44)),(f(5.2),f(6.2666),f(23.4),(.76,.22,.44)),(f(7.4),f(8.3),f(7.4),(.62,.34,.34)),(f(8.3),f(9.6),f(20.6),(.5,.26,.36))],'stat'),
'mara':lambda:go('mara.mp4',1080,1920,f(14.2),[(f(4.1),f(5.0),f(36.2),(.5,.10,.58)),(f(5.0),f(6.0),f(46.1),(.48,.17,.52)),(f(11.3),f(12.6),f(65.1),(.5,.14,.54)),(f(12.6),f(14.0),f(14.3),(.5,.20,.44))],'mara')}
J[sys.argv[1]]()
