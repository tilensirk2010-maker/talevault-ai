import numpy as np
from PIL import Image,ImageFilter
import sys
def go(src,dst,seed):
  im=Image.open(src).convert('RGB');a=np.asarray(im).astype(float)/255;h,w,_=a.shape
  g=a.mean(2);sat=a.max(2)-a.min(2);red=(a[...,0]-a[...,1]>.35)
  y,x=np.mgrid[:h,:w];t=np.pi/4;s=8.;u=(x*np.cos(t)+y*np.sin(t))/s;v=(-x*np.sin(t)+y*np.cos(t))/s
  d=(np.cos(2*np.pi*u)+np.cos(2*np.pi*v))/4+.5
  neutral=(sat<.06)
  ht=1/(1+np.exp(-(g-.06+ (d-.5)*.62-.42)*9))
  k=np.where(neutral&(g>.09)&(g<.93),.5*g+.5*ht,g)
  o=a*(k/np.maximum(g,.02))[...,None]
  rng=np.random.default_rng(seed);n=rng.normal(0,1,(h,w));n2=np.asarray(Image.fromarray((rng.random((h//6,w//6))*255).astype('uint8')).resize((w,h),3)).astype(float)/255-.5
  o=o*(1+.045*n+.07*n2)[...,None]*np.array([1.0,.985,.945])
  # folds
  for c,ax,l in((540,1,.10),(980,0,.09)):
      q=(x if ax==1 else y)-c-6*np.sin((y if ax==1 else x)/170);o*=(1-l*np.exp(-(q/5)**2)+l*.8*np.exp(-((q-12)/9)**2))[...,None]
  r=np.hypot((x-w/2)/w,(y-h/2)/h);o*=(1-.38*np.clip(r-.35,0,1))[...,None]
  Image.fromarray((np.clip(o,0,1)*255).astype('uint8')).save(dst,quality=93)
  
if __name__=='__main__':
  import glob,os
  n,w=sys.argv[1],int(sys.argv[2]);os.makedirs(n+'/fj',exist_ok=True)
  for i,f in enumerate(sorted(glob.glob(n+'/fr/*.png'))):
    if i%4==w and not os.path.exists(n+'/fj/'+os.path.basename(f)[:-3]+'jpg'):go(f,n+'/fj/'+os.path.basename(f)[:-3]+'jpg',3+i%3)
