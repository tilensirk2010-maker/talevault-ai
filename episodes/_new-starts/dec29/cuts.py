import subprocess,numpy as np
from PIL import Image
for f,n in(('duck',130),('cried',210),('stat',310),('mara',435)):
    w,h=96,170;r=subprocess.run(['ffmpeg','-nostdin','-v','error','-i',f+'.new.mp4','-vf',f'scale={w}:{h}','-frames:v',str(n),'-pix_fmt','rgb24','-f','rawvideo','-'],capture_output=True).stdout
    a=np.frombuffer(r,np.uint8).reshape(-1,h,w,3);d=np.abs(np.diff(a[:,:110].astype(int),axis=0)).mean((1,2,3));c=[int(i)+1 for i in np.where(d>12)[0]];print(f,c,'shortest shot',min(np.diff([0]+c)))
    Image.fromarray(np.vstack([np.hstack([a[max(0,min(n-1,i+k))] for i in (c+[c[-1]]*14)[:14]]) for k in(-1,0,3)])).save(f'c_{f}.png')
