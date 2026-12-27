import os,sys,soundfile as sf,numpy as np
os.chdir('/tmp/claude-0/s/190609863419/scratchpad/tts')
from kokoro_onnx import Kokoro
k=Kokoro('k.onnx','voices.bin')
B="""The other kids gave this boy a nickname. Because he always cried when he lost.
He lives on a small island.
His mom cooks and cleans for other people.
His dad is a gardener, and he looks after the shirts of a small football team.
The boy has a ball. That is almost all he has.
At twelve, he leaves home, alone, to play for a big club.
The other boys laugh at the way he talks.
He misses his mom, and he cries.
But he stays.
At fifteen, his heart beats much too fast. Even when he sits.
His mom is afraid that he must stop playing football.
Doctors operate on him in the morning. He leaves in the evening.
A few days later, he is training again.
Now, it is twenty sixteen. It is the final.
His country has never won a big cup.
Somebody hits his knee! He tries to go on. He can't.
They carry him off, and the whole world sees him cry.
But then, he comes back!
With a bandage on his knee, he stands next to the coach. He jumps. He shouts!
He can't play, so he plays with his voice.
Minute one hundred and nine. Goal!
And Cristiano Ronaldo cries again. This time, because they won.
Crying never stopped him.
What would you do? Stop, or stay? Comment one word.""".split('\n')
if __name__=='__main__':
    v,sp,out=sys.argv[1],float(sys.argv[2]),sys.argv[3];os.makedirs(out,exist_ok=True);T=0
    for i,t in enumerate(B):
        if len(sys.argv)>4 and str(i) not in sys.argv[4:]:continue
        a,sr=k.create(t,voice=v,speed=sp*({21:.92,22:.86,8:.9}.get(i,1)),lang='en-gb' if v[0]=='b' else 'en-us');n=np.flatnonzero(abs(a)>.012*abs(a).max());a=a[max(0,n[0]-240):n[-1]+1500];sf.write(f'{out}/{i:02d}.wav',a,sr);T+=len(a)/sr
    print(v,round(T,1))
