import json
d=json.load(open('storm/tl.json'));K={l['k']:l for l in d['L']}
for k,(a,b) in {'c0':(0,.30),'c1':(.32,1.24),'c2':(1.50,4.22),'c3':(5.16,5.50)}.items():
    l=K[k];w=l['t'].split();n=[len(x)+1.5 for x in w];z=0;W=[]
    for x,m in zip(w,n):W.append([x,z]);z+=(b-a)*m/sum(n)
    l['a'],l['b'],l['w']=a,b,W;l['rel']=1
order=[f'a{i}' for i in range(11)]+[f'b{i}' for i in range(11)]+['c0','d0','d1','d2','d3','c1','c2']+[f'd{i}' for i in range(4,11)]+['c3']
gap={'a0':.2,'a1':.35,'a3':.25,'a6':.55,'a9':.25,'a10':.55,'b0':.3,'b1':.25,'b2':.3,'b3':.45,'b4':.25,'b5':.35,'b6':.6,'b7':.35,'b8':.25,'b9':.5,'b10':.35,'c0':.85,'d0':.35,'d1':.75,'d2':.25,'d3':.45,'c1':.3,'c2':.5,'d4':.2,'d5':.4,'d6':.5,'d7':.5,'d8':.4,'d9':.45,'d10':.75,'c3':1.7}
t=.05;L=[]
for k in order:
    l=K[k];s0=0 if l.pop('rel',0) else l['s'];l['w']=[[w,round(t+x-s0,3)] for w,x in l['w']];D=l['b']-l['a'];l['s']=round(t,3);l['e']=round(t+D,3);L.append(l);t+=D+gap.get(k,.2)
json.dump(dict(dur=round(t,2),L=L),open('storm/tl.json','w'));print(round(t,2),' '.join(f"{l['k']}:{l['s']:.1f}" for l in L))
