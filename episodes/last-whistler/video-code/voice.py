B="""In this town, only one person can still whistle.
And tomorrow, she turns ninety.
Long ago, everybody could do it. The mountains are big here, and there were no phones.
One whistle meant: good morning.
Two meant: food is ready.
Three meant: I need help!
Then the phones came. And one after another, people forgot.
Only Grandma Ada still goes up the hill, every evening, and whistles one time.
Nobody answers. Nobody has answered for eleven years.
Why do you still do it? I ask.
G:Because it is rude to stop first.
Then the winter comes. Big snow. No power. No phones.
And my little brother is not home.
Grandma Ada walks up the hill. She whistles three times.
Nothing. Only wind.
She whistles again.
And from far away, very quiet, and very bad,
somebody whistles back!
My brother! He listened to her every evening. And he practiced.
Now it is spring. Grandma Ada goes up the hill. One whistle.
And the whole town answers!
Can you whistle? Yes or no?""".split('\n')
if __name__=='__main__':
    import os,sys,numpy as np,soundfile as sf
    from scipy.signal import resample_poly
    H=os.path.dirname(os.path.abspath(__file__));os.chdir(H+'/../tts')
    from kokoro_onnx import Kokoro
    k=Kokoro('k.onnx','voices.bin');v,sp,out,p=sys.argv[1],float(sys.argv[2]),H+'/v/'+sys.argv[3],int(sys.argv[4]);os.makedirs(out,exist_ok=True);T=0
    for i,t in enumerate(B):
        o=t.startswith('G:');vv='bf_isabella' if o else v;slow=.93 if i in(8,12,14,16,18) else 1
        a,sr=k.create(t[2:] if o else t,voice=vv,speed=.84 if o else sp*slow,lang='en-gb' if vv[0]=='b' else 'en-us')
        q=104 if o else p;a=resample_poly(a,q,100) if o else resample_poly(a,100,q)
        n=np.flatnonzero(abs(a)>.012*abs(a).max());a=a[max(0,n[0]-240):n[-1]+1500];sf.write(f'{out}/{i:02d}.wav',a,sr);T+=len(a)/sr;print(i,round(len(a)/sr,2),end=' ')
    print(v,round(T,1))
