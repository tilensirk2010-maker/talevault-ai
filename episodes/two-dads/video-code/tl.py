import json,glob
from scipy.io import wavfile
ST=[.40,4.70,6.75,7.95,10.55,12.75,15.75,20.7,22.65,25.4,31.3,41.0,41.0];T_=["Hey, buddy?|Wake up.|We have to go.","Do not|answer him.","Dad?","Quiet!|That is not me.","Who are you|talking to?","Turn off the light.|He can see you.","Buddy?|I have been at the car|for one hour.|Who is in there|with you?","Dad?|Look at me.","I can't.|Not while he is here.","Look for my boots.|Are my boots|in the tent?","There is no moon tonight.|So how can you see|his shadow?","Come here, buddy.","Come here, buddy."]
import numpy as np
L=[]
for i,f in enumerate(sorted(glob.glob('v/am_michael/*.wav'))):
    sr,a=wavfile.read(f);a=a.astype(float);a/=abs(a).max();d=len(a)/sr;h=int(sr*.02);e=np.array([np.sqrt((a[j:j+h]**2).mean()) for j in range(0,len(a)-h,h)])
    P=T_[i].split('|');W=np.cumsum([len(p) for p in P])/sum(len(p) for p in P)*d;s=[0.]
    # phrase borders : the quietest place near the expected time
    for x in W[:-1]:
        lo,hi=int(max(s[-1]+.2,x-.45)/.02),int(min(d-.15,x+.45)/.02);seg=np.convolve(e,np.ones(5)/5,'same')[lo:hi];s.append(round((lo+int(seg.argmin()))*.02,2) if len(seg) else round(x,2))
    L.append(dict(i=i,k=f.split('_')[-1][0],f=f,s=ST[i],e=round(ST[i]+d,2),p=[[t,round(ST[i]+x,2)] for t,x in zip(P,s)]))
json.dump(dict(dur=47.0,L=L),open('tl.json','w'),indent=0)
for l in L:print(l['k'],l['s'],l['e'],l['p'])
