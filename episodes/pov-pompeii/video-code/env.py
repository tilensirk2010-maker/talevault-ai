# how loud each speaker is, 30 times a second : moves the mouth
import json,sys,numpy as np
from scipy.io import wavfile
d=json.load(open(f'{sys.argv[1]}/tl.json'));N=round(d['dur']*30)+2;o={}
for l in d['L']:
    sr,a=wavfile.read(l['f']);a=a.astype(float);a/=abs(a).max()+1e-9;h=sr//30;e=np.array([np.sqrt((a[i:i+h]**2).mean()) for i in range(0,len(a),h)]);e=np.clip(e/np.percentile(e,88),0,1)**.8;e=np.convolve(e,[.25,.5,.25],'same');q=o.setdefault(l['o'],[0.]*N);i0=round(l['s']*30)
    for i,x in enumerate(e):
        if i0+i<N:q[i0+i]=round(float(x),2)
json.dump(o,open(f'{sys.argv[1]}/env.json','w'))
