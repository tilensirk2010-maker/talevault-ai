import json,re
S=json.load(open('voice/seg.json'));A=json.load(open('voice/al.json'))
seq=['hook0','hook1','hook2']+[f'a{i}' for i in range(6)]+[f'b{i}' for i in range(4)]+[f'c{i}' for i in range(9)]+['d0','d1','kid0','d2','d3']+[f'e{i}' for i in range(8)]+[f'x{i}' for i in range(5)]+[f'gr{i}' for i in range(10)]+[f'f{i}' for i in range(5)]+[f'g{i}' for i in range(9)]+[f'h{i}' for i in range(7)]+[f'i{i}' for i in range(4)]
gap={'hook0':.22,'hook1':.4,'hook2':.45,'a0':.25,'a1':.3,'a3':.35,'a5':.35,'b0':.3,'b2':.3,'b3':.75,'c0':.3,'c1':.35,'c2':.35,'c4':.45,'c6':.55,'c8':.6,'d1':.3,'kid0':.45,'d2':.4,'d3':.8,'e0':.35,'e2':.45,'e3':.3,'e6':.3,'e7':.45,'x0':.35,'x1':.5,'x2':.15,'x3':.4,'x4':.6,'gr0':.45,'gr1':.75,'gr4':.4,'gr5':0,'gr6':0,'gr7':.5,'gr8':.3,'gr9':.8,'f0':.5,'f1':.4,'f2':.5,'f3':.45,'f4':.8,'g1':.25,'g3':.25,'g5':.4,'g8':.35,'h0':.3,'h1':.35,'h2':.4,'h3':.35,'h4':.6,'h5':.3,'h6':1.15,'i0':1.0,'i1':.75,'i2':.7}
t=.05;L=[]
for k in seq:
    m=re.match(r'(hook|kid|gr|[a-i]|x)(\d+)$',k);c,i=m[1],int(m[2]);s=dict(S[c][i]);al=A.get(c)
    if c=='gr':s['a'],s['b']=al[i]['a'],al[i]['b']
    d=s['b']-s['a'];w=s['t'].split()
    if al:W=[[x,round(t+min(max(q-s['a'],0),d-.05),3)] for x,q,_ in al[i]['w']];W[0][1]=round(t,3)
    else:
        ln=[len(re.sub(r'\W','',x))+1.6 for x in w];z=t;W=[]
        if s['t'].endswith('...') and len(w)==2:W=[[w[0],round(t,3)],[w[1],round(t+d*.62,3)]]
        else:
            for x,l in zip(w,ln):W.append([x,round(z,3)]);z+=d*l/sum(ln)
    L.append(dict(k=k,clip=c,a=s['a'],b=s['b'],s=round(t,3),e=round(t+d,3),t=s['t'],w=W,j=k in('gr5','gr6')))
    t+=d+gap.get(k,.18)
json.dump(dict(dur=round(t+1.5,2),L=L),open('web/tl.json','w'));print('total',round(t+1.5,1),len(L))
