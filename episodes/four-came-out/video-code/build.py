b=open('main_base.js').read();a=open('part_a.js').read();m=open('main_mid.js').read();f=open('part_b.js').read();r=open('main_render.js').read()
# the house scene, plus a second scene for the dining room
def R(s,x,y):
    assert x in s,x[:60];return s.replace(x,y)
r=R(r,"if(L>=3){vc.fov","if(L>=3&&!IN){vc.fov");r=R(r,"r.render(s,cam)","r.render(SC,cam)")
i=b.index("const fig=new T.Mesh(");j=b.index("\n",i);b=b[:i]+b[j:]
f=R(f,"/*RENDER*/",r)
open('main.js','w').write(b+a+m+f)
