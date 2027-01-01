def ed(f,L):
    t=open(f).read()
    for a,b in L:
        if a not in t:print('MISSING',f,a[:70]);continue
        t=t.replace(a,b)
    open(f,'w').write(t)
