import numpy as np,sys
for f in sys.argv[1:]:
    b=open(f,'rb').read();n,fr=np.frombuffer(b[:8],'i4');a=np.frombuffer(b[8:],'f4').reshape(-1,n,3)[1:];y=a[:,:,1].mean(1);k=np.flatnonzero(y<-1.6);print(f,'through at',round(k[0]/30,2) if len(k) else None,'lands',round(np.flatnonzero(y<2.2)[0]/30,2),'y:',[round(v,1) for v in y[::20]],'spread',a[-1].std(0).round(2))
