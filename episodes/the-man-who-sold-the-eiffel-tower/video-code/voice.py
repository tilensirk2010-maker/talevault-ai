import os,sys,re,subprocess,numpy as np,soundfile as sf
from scipy.signal import resample
H=os.getcwd();os.chdir('../tts')
from kokoro_onnx import Kokoro
k=Kokoro('k.onnx','voices.bin');g=k.get_voice_style
TX=["This man just sold the Eiffel Tower.","It is not his.","So the story goes.","Paris, nineteen twenty-five.","Victor Lustig opens a newspaper."]
C=[('bm_daniel',1,1.02),('bm_lewis',1,1.0),('am_onyx',1,1.02),('am_fenrir',1,1.0),('am_eric',1,1.02),('bf_isabella',1,1.0),('am_adam',1,1.0),('am_echo',1,1.0)]
j=int(sys.argv[1])
for i,(v,p,s) in enumerate(C):
    if i%4!=j:continue
    d=f'{H}/try/{v}';os.makedirs(d,exist_ok=True)
    for n,t in enumerate(TX):
        a,sr=k.create(t,voice=g(v),speed=s/p,lang='en-gb' if v[0]=='b' else 'en-us')
        q=np.where(abs(a)>.012*abs(a).max())[0];a=a[max(0,q[0]-int(.03*sr)):q[-1]+int(.09*sr)];sf.write(f'{d}/{n:02d}.wav',a/abs(a).max()*.9,sr)
    al=np.concatenate([np.r_[sf.read(f'{d}/{n:02d}.wav')[0],np.zeros(int(.3*sr))] for n in range(5)]);sf.write(f'{d}/all.wav',al,sr)
    f0=[]
    for x in range(0,len(al)-1200,1200):
        w=al[x:x+1200];
        if abs(w).max()>.2:
            c=np.correlate(w,w,'full')[1199:];l=np.argmax(c[sr//300:sr//70])+sr//300;f0.append(sr/l)
    f0=np.array(f0);raw=subprocess.run(['ffmpeg','-v','error','-i',f'{d}/all.wav','-f','s16le','-ac','1','-ar','16000',f'{d}/a.raw','-y'])
    o=subprocess.run([sys.executable,'../trio/hear.py',f'{d}/a.raw'],capture_output=True,text=True).stdout
    print(v,round(len(al)/sr,1),'pitch',round(np.median(f0)),'spread',round(np.percentile(f0,80)-np.percentile(f0,20)),o.strip())
