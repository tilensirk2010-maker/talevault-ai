import os,sys,soundfile as sf,numpy as np
os.chdir('/tmp/claude-0/s/190609863419/scratchpad/tts')
from kokoro_onnx import Kokoro
k=Kokoro('k.onnx','voices.bin')
B="""This boy raced in Formula One before he was allowed to drive to the supermarket.
When he is four, he sees a kid in a go-kart. And that kid is even younger than him!
He calls his dad. Can I have one?
His dad is a racing driver. And his dad says no. Wait until you are six.
So he cries. For months. And his mom helps him.
At four and a half, he gets his kart.
And he wins a lot.
Then, at fourteen, the world championship. He starts first.
He wants to pass too early, and he crashes.
On the way home, his dad stops at a gas station. They fight.
And then his dad does not talk to him for one whole week.
The next year, he is fifteen. And he is world champion!
At seventeen, Formula One calls. People say: too young.
He races anyway. He is the youngest driver ever.
And on his eighteenth birthday, he finally passes his driving test.
The next year, he gets a faster car.
In his very first race with it, the two fastest cars crash into each other.
And the boy who was too young wins! Eighteen years old. The youngest winner ever.
Then comes twenty twenty-one. The last race. The last lap. He is second.
He passes! Max Verstappen is world champion.
People still argue about that race.
But then he wins the title again. And again. And again.
And his first record? Nobody can break it. Because after him, they made a new rule: you must be eighteen.
Can you be too young for a dream? Comment yes or no.""".split('\n')
if __name__=='__main__':
    v,sp,out=sys.argv[1],float(sys.argv[2]),sys.argv[3];os.makedirs(out,exist_ok=True);T=0
    for i,t in enumerate(B):
        if len(sys.argv)>4 and str(i) not in sys.argv[4:]:continue
        a,sr=k.create(t,voice=v,speed=sp*({10:.9,22:.95,23:.92}.get(i,1)),lang='en-gb' if v[0]=='b' else 'en-us');n=np.flatnonzero(abs(a)>.012*abs(a).max());a=a[max(0,n[0]-240):n[-1]+1500];sf.write(f'{out}/{i:02d}.wav',a,sr);T+=len(a)/sr
    print(v,round(T,1))
