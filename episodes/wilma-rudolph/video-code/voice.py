import os,sys,soundfile as sf,numpy as np
os.chdir('/tmp/claude-0/s/190609863419/scratchpad/tts')
from kokoro_onnx import Kokoro
k=Kokoro('k.onnx','voices.bin')
B="""The doctor said, this girl would never walk again. Remember that.
Her family has twenty-two children. She is number twenty.
She is born too early, and very small. Then she gets sick, and one leg stops working.
The doctor says: Never.
Her mother says: You will.
But Clarksville has almost no doctors for Black families. The hospital that will help them is fifty miles away.
So, every week, they take the bus. For years.
At home, everybody helps. Brothers and sisters rub her leg, again and again, every day.
She wears a metal brace on her leg.
And then, one day, she doesn't.
First, she walks. Then, she plays basketball. Then, she runs!
At sixteen, she goes to the Olympics, and comes home with bronze.
At twenty, she goes again. Rome, nineteen sixty.
One hundred meters. Gold!
Two hundred meters. Gold!
The last race is a relay. She almost drops the stick. She is behind.
She runs past everybody!
Gold. Three.
Her town wants to make a big parade. But Black people and white people are not allowed to celebrate together.
She says: Then I am not coming.
So, for the first time ever, the whole town walks together.
Her name is Wilma Rudolph. And she said:
My doctor told me I would never walk again.
My mother told me I would.
I believed my mother.
Who believes in you the most? Comment one word.""".split('\n')
if __name__=='__main__':
    v,sp,out=sys.argv[1],float(sys.argv[2]),sys.argv[3];os.makedirs(out,exist_ok=True);T=0
    for i,t in enumerate(B):
        if len(sys.argv)>4 and str(i) not in sys.argv[4:]:continue
        a,sr=k.create(t,voice=v,speed=sp*(.78 if i==24 else .9 if 21<=i<=23 else 1),lang='en-gb' if v[0]=='b' else 'en-us');n=np.flatnonzero(abs(a)>.012*abs(a).max());a=a[max(0,n[0]-240):n[-1]+1500];sf.write(f'{out}/{i:02d}.wav',a,sr);T+=len(a)/sr
    print(v,round(T,1))
