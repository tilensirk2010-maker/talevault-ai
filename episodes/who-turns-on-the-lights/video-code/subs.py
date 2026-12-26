# sentence times: split every line at its sentence ends, using the real pauses in the sound
import json,re,numpy as np,soundfile as sf
d=json.load(open('tl.json'));out=[]
for l in d['L']:
    if 'p' in l and ':' not in l['t']:continue
    a,sr=sf.read(l['f']);n=int(sr*.02);e=np.array([np.sqrt((a[i:i+n]**2).mean()) for i in range(0,len(a),n)]);q=e<.035*e.max()*2
    runs=[];i=0
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]:j+=1
            if j-i>=5 and i>3 and j<len(q)-2:runs.append((i*.02,j*.02))
            i=j
        else:i+=1
    S=re.split(r'(?<=[.!?:]) +',l['t']);D=len(a)/sr;N=[len(re.sub(r'\W','',x))+3 for x in S];c=np.cumsum(N)/sum(N)*D;cut=[]
    # choose the pauses in order, closest to the expected places
    import itertools
    K=len(S)-1
    if K and len(runs)>=K:
        cand=sorted(range(len(runs)),key=lambda r:-(runs[r][1]-runs[r][0]))[:max(K+3,K)];best=min(itertools.combinations(sorted(cand),K),key=lambda co:sum((((runs[r][0]+runs[r][1])/2-c[k])**2)-.8*(runs[r][1]-runs[r][0]) for k,r in enumerate(co))+sum(9 for a_,b_ in zip([(0,0)]+[runs[r] for r in co],[runs[r] for r in co]+[(D,D)]) if b_[0]-a_[1]<.28)+sum(6 for a_,b_,x_ in zip([(0,0)]+[runs[r] for r in co],[runs[r] for r in co]+[(D,D)],S) if b_[0]-a_[1]<.036*len(x_)));cut=[runs[r] for r in best]
    elif K:cut=[(c[k],c[k]) for k in range(K)]
    st=[0]+[x[1] for x in cut];en=[x[0] for x in cut]+[D]
    l['p']=[[round(l['s']+s,2),round(l['s']+f,2),x] for s,f,x in zip(st,en,S)]
json.dump(d,open('tl.json','w'),indent=0)
for i in(1,13,38,52,61,63,90):print([(p[0],p[1],p[2][:22]) for p in d['L'][i]['p']])
