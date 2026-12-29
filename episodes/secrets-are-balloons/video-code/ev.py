import json
d=json.load(open('tl.json'));L={l['i']:l for l in d['L']}
def w(i,x,n=0):
    l=L[i];k=[j for j,q in enumerate(l['t'].lower().split()) if q.startswith(x)];return l['s']+l['ws'][k[n]]
e=lambda i:L[i]['e'];s=lambda i:L[i]['s'];o=[]
def f(t,n):o.append(dict(t=round(t,3),n=n))
f(e('a6')+.38,1);f(e('b2')+.18,2);f(e('c2')+.15,3);f(e('c4')+.15,4);f(e('c6')+.15,5);f(w('c7','did')+.1,6);f(s('c9')+.1,7);f(s('c9')+.4,8);f(w('c9','nine'),9);f(e('d5')+.25,10)
f(e('f2')+.06,9);f(e('f3')+.06,8);f(e('f4')+.06,7)
for i in range(6):f(e('f4')+.14+i*.07,6-i)
f(e('f7')+.08,0);f(e('i4')-.35,1)
x=dict(theo=o,mia_pop1=round(e('a6')+.12,3),dog=round(w('c8','balloon')-.1,3),mia_pop2=round(e('g7')+.15,3),plum=round(e('i2')+.12,3),lamp=round(w('c3','lamp')+.05,3),couch=round(s('g2')-.12,3))
json.dump(x,open('ev.json','w'));print(x)
