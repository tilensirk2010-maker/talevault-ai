import os,json,numpy as np,soundfile as sf
L=json.load(open('../ppl/v/lines.json'))
g=[0.6, 0.3, 1.5, 0.7, 3.7, 0.4, 0.5, 0.5, 0.6, 0.7, 0.5, 0.3, 0.8, 0.7, 0.7, 0.5, 0.6, 1.7, 0.5, 0.3, 0.8, 0.7, 0.8, 0.9, 1.9, 2.5, 1.0, 0.5, 0.6, 1.0, 1.4, 0.9, 2.0, 1.6, 1.0, 0.9, 1.0, 0.9, 0.5, 0.4, 0.6, 0.8, 0.5, 0.6, 0.6, 0.6, 0.8, 1.0, 1.0, 1.0, 1.2, 0.9, 0.5, 0.6, 0.7, 1.7, 0.9, 0.9, 0.8, 1.1, 0.5, 0.7, 0.8, 1.0, 1.0, 1.7, 0.6, 0.5, 0.6, 0.8, 0.9, 3.6, 1.0, 1.0, 0.8, 0.8, 0.7, 0.4, 0.9, 0.5, 0.9, 1.0, 1.4, 1.7, 0.8, 0.8, 0.9, 1.7, 0.8, 1.5, 0.5, 0.6, 0.9, 1.1, 1.0, 1.6, 1.5, 0.8, 0.8, 0.7, 0.6, 1.0, 1.4, 1.0, 0.9, 1.0, 0.9, 1.3, 3.2, 1.0, 1.1]
t=0;E=[]
for l,k in zip(L,g):
    f='../ppl/v/%02d.wav'%l['i'];a,sr=sf.read(f);
    if l['who']=='Timo':   # a child : higher and a little faster
        from scipy.signal import resample_poly;a=resample_poly(a,100,119);f='v/%02d.wav'%l['i'];os.makedirs('v',exist_ok=True);sf.write(f,a,sr)
    D=len(a)/sr;t+=k+.12;l.update(f=f,s=round(t,3),e=round(t+D,3));t+=D
    n=sr//24;x=np.array([np.sqrt((a[i:i+n]**2).mean()) for i in range(0,len(a),n)]);x=x/np.percentile(x,92);l['m']=[round(float(min(1,max(0,v-.12)*1.15)),2) for v in x]
json.dump({'dur':round(t+4.2,2),'L':L},open('tl.json','w'));print(t+4.2)
