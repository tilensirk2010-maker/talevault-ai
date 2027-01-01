import re,json,sys
n=sys.argv[1];f=float(sys.argv[2]) if len(sys.argv)>2 else .5
d=json.load(open(n+'/tl.json'))['L'];s=open(n+'.js').read();T=[]
norm=lambda w:re.sub(r"[^a-z0-9é']",'',w.lower())
for m in re.finditer(r"^(?:if\(.*?\))?sc\((\d+),('([^']*)'|[\d.]+),",s,re.M):
    i=int(m[1]);L=d[i]
    if m[3] is None: t=L['s']-.12 if float(m[2])==0 else L['s']+float(m[2])
    else:
        a,_,k=m[3].partition('#');c=[x for w,x in L['w'] if norm(w)==a]
        if len(c)<=int(k or 0): print('NO WORD',i,m[3],[norm(w) for w,_ in L['w']],file=sys.stderr);continue
        t=c[int(k or 0)]
    T.append((t,i,m[2]))
T.sort();e=[x[0] for x in T[1:]]+[d[len(d)-2]['s']-.1]
# a line gap can end a shot earlier (title, name)
o=[]
for (t,i,w),b in zip(T,e):
    if i==2 and b>d[3]['s']:b=d[3]['s']-.1
    if b-t>7:b=d[i]['e']
    o.append((round(t+(b-t)*f,2),f'{i}:{w}',round(b-t,2)))
if len(sys.argv)>3 and sys.argv[3]=='v':print(*[f'{x[1]} {x[2]}s' for x in o],sep=' | ',file=sys.stderr)
print(*[x[0] for x in o])
