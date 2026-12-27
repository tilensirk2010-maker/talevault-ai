import os,sys,numpy as np,soundfile as sf
os.chdir('/tmp/claude-0/s/190609863419/scratchpad/tts')
from kokoro_onnx import Kokoro
k=Kokoro('k.onnx','voices.bin')
B="""In this town, every leaf you catch before it touches the ground pays one dollar.
The last leaf of the year pays one million!
We only have one tree. It is a very big tree.
My mom catches with an umbrella. Upside down.
My teacher catches with her hair. We do not ask.
The mayor hired forty men to blow on it. That is called cheating, and also Tuesday.
I use a frying pan. I have made nine dollars.
Only Mister Olo never plays. He lives alone in the little house under the tree, and he just makes soup.
A thousand leaves left. Somebody brings a trampoline.
A hundred. Somebody brings a helicopter, and that was a mistake.
Ten. Nobody blinks.
Two! My teacher gets it. With her hair.
One.
And the last leaf, does not fall.
We wait one day. We wait one week. It snows, and we are still under the tree.
So people get hungry, and Mister Olo brings soup. Then somebody brings a table. Then somebody brings a guitar.
On night nine, everybody sleeps, and I climb up.
The leaf is not holding on. It is sewn on. With blue thread.
I look down. Mister Olo is looking up. There is blue thread on his sleeve.
He says:
O:It is the only week in the year, when somebody eats with me.
I had one million dollars, between two fingers.
I climbed down. Everybody woke up, and asked me: And? Is it ready?
I said: No. Maybe next week.
Would you take the leaf?""".split('\n')
v,sp,out,ol=sys.argv[1],float(sys.argv[2]),sys.argv[3],sys.argv[4];os.makedirs(out,exist_ok=True);T=0
for i,t in enumerate(B):
    o=t.startswith('O:');vv=ol if o else v;a,sr=k.create(t[2:] if o else t,voice=vv,speed=.88 if o else sp*(.92 if 16<=i<=23 else 1),lang='en-gb' if vv[0]=='b' else 'en-us');n=np.flatnonzero(abs(a)>.012*abs(a).max());a=a[max(0,n[0]-240):n[-1]+1500];sf.write(f'{out}/{i:02d}.wav',a,sr);T+=len(a)/sr;print(i,round(len(a)/sr,2),end=' ')
print(v,round(T,1))
