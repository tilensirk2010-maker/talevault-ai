import numpy as np,soundfile as sf,subprocess,re
a,sr=sf.read('raw.wav');b,_=sf.read('../bal/raw.wav');n=round(137/30*48000);a=a[:n];a=np.r_[a,np.zeros((n-len(a),2))];sf.write('all.wav',np.r_[a,b].astype(np.float32),sr,subtype='FLOAT')
o=subprocess.run(['ffmpeg','-hide_banner','-nostdin','-i','all.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;g=-14.2-float(re.findall(r'I:\s+(-[\d.]+) LUFS',o)[-1])
subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-i','all.wav','-af','volume=%.2fdB,aresample=192000,alimiter=limit=0.72:attack=3:release=90:level=0,aresample=48000'%g,'-c:a','pcm_s16le','mix.wav'],check=True);print('gain',g,(len(a)+len(b))/sr)
