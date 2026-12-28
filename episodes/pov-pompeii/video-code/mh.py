# my own people maker : reads the CC0 MakeHuman shapes and writes one file per person (shape, skeleton weights, expressions)
import json,struct,gzip,sys,os,numpy as np
A='../hum/ara3d-data/package/assets/'
def rd(f):
    r=gzip.decompress(open(A+f,'rb').read());n=struct.unpack('<I',r[4:8])[0];h=json.loads(r[8:8+n]);o=8+n
    ty={'Uint32Array':'<u4','Uint8Array':'u1','Float32Array':'<f4','Uint16Array':'<u2'}
    return h['meta'],{a['name']:np.frombuffer(r,ty[a['type']],a['length'],o+a['offset']) for a in h['arrays']}
BM,B=rd('base.pack');TM,TA=rd('targets.pack');CAT=json.load(open(A+'catalog.json'))
P0=B['positions'].reshape(-1,3).astype(float);NV=len(P0);NB=len(BM['bones'])
I=lambda lo,hi:((TA[lo].astype(np.int32)|(TA[hi].astype(np.int32)<<8))+32768)%65536-32768
TX=np.stack([I('xlo','xhi'),I('ylo','yhi'),I('zlo','zhi')],1)
def tgt(n):
    s,c,k=TM['targets'][n];return np.cumsum(TA['idx'][s:s+c].astype(int)),np.cumsum(TX[s:s+c],0)*k
W=np.zeros((NV,NB),np.float32)
for v in range(NV):
    a,b=B['wOff'][v],B['wOff'][v+1];np.add.at(W[v],B['wBone'][a:b],B['wVal'][a:b])
def tri3(x,a,b,c,names):   # x 0..1 between three anchors
    if x<=b:k=(b-x)/(b-a) if b>a else 0;k=min(1,max(0,k));return{names[0]:k,names[1]:1-k}
    k=min(1,(x-b)/(c-b));return{names[1]:1-k,names[2]:k}
def shape(c):
    p=P0.copy();miss=[]
    def add(n,w):
        if abs(w)<1e-4:return
        if n not in TM['targets']:miss.append(n);return
        i,d=tgt(n);p[i]+=d*w
    ge={'male':c['male'],'female':1-c['male']};ag=tri3(c['age'],.1875,.5,1,('child','young','old'));ra=c.get('race',{'caucasian':1})
    mu=tri3(c.get('muscle',.5),0,.5,1,('minmuscle','averagemuscle','maxmuscle'));we=tri3(c.get('weight',.5),0,.5,1,('minweight','averageweight','maxweight'));h=c.get('height',.5)
    for g,a in ge.items():
        for q,b in ag.items():
            for r,k in ra.items():add(f'macrodetails/{r}-{g}-{q}',a*b*k)
            for m,x in mu.items():
                for w,y in we.items():
                    t=a*b*x*y;add(f'macrodetails/universal-{g}-{q}-{m}-{w}',t)
                    if h!=.5:add(f"macrodetails/height/{g}-{q}-{m}-{w}-{'max' if h>.5 else 'min'}height",t*abs(h-.5)*2)
                    if c.get('ideal'):add(f'macrodetails/proportions/{g}-{q}-{m}-{w}-idealproportions',t*c['ideal'])
    for n,w in c.get('d',{}).items():
        if n[0]=='*':add(n.replace('*','',1).replace('/','/l-',1),w);add(n.replace('*','',1).replace('/','/r-',1),w)
        else:add(n,w)
    if miss:print('  missing',sorted(set(miss))[:6])
    return p
EX=['eye-left-closure','eye-right-closure','eye-left-opened-up','eye-right-opened-up','eye-left-slit','eye-right-slit','eyebrows-left-down','eyebrows-right-down','eyebrows-left-inner-up','eyebrows-right-inner-up','eyebrows-left-up','eyebrows-right-up','eyebrows-left-extern-up','eyebrows-right-extern-up','mouth-open','mouth-corner-puller','mouth-depression','mouth-retraction','mouth-elevation','mouth-pursing','mouth-protusion','mouth-parling','mouth-part-later','mouth-compression','mouth-upward-retraction','neck-platysma','nose-compression','nose-left-elevation','nose-right-elevation']
def strands(pos,tris,tuv,uv,ww,o,seed):
    # thousands of single hairs that follow the hair shape, go past its cut edge and end at different lengths
    from scipy.spatial import cKDTree
    R=np.random.default_rng(seed);a,b,c=[pos[tris[:,k]] for k in range(3)];ua,ub,uc=[uv[tuv[:,k]] for k in range(3)]
    e1,e2=b-a,c-a;d1,d2=ub-ua,uc-ua;det=d1[:,0]*d2[:,1]-d2[:,0]*d1[:,1];det=np.where(np.abs(det)<1e-9,1e-9,det)
    T=(e2*d1[:,:1]-e1*d2[:,:1])/det[:,None];T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9   # along the v of the picture = along the hair
    N=np.cross(e1,e2);ar=np.linalg.norm(N,axis=1);N/=ar[:,None]+1e-12
    cen=(a+b+c)/3;mid=np.array([0,np.percentile(cen[:,1],70),np.median(cen[:,2])]);out=((cen-mid)*N).sum(1);N*=np.where(out<0,-1,1)[:,None]
    low=cen[:,1]<np.percentile(cen[:,1],60);sg=np.sign((T[low,1]*ar[low]).sum());T*=-sg   # points down
    kd=cKDTree(cen);n=o.get('n',5200);st=o.get('step',.16);f0=R.choice(len(tris),n,p=ar/ar.sum());r=R.random((n,2));r=np.where(r.sum(1,keepdims=True)>1,1-r,r)
    P=a[f0]+e1[f0]*r[:,:1]+e2[f0]*r[:,1:];lift=R.gamma(1.4,.010,n)*o.get('lift',1);L=R.integers(10,26,n);ov=R.gamma(1.6,o.get('over',1.0)/st*.35,n)
    path=np.zeros((n,34,3));side=np.zeros((n,34,3));fac=np.zeros((n,34),int);D=T[f0].copy();alive=np.zeros(n);end=np.full(n,34);wob=R.normal(0,.10,(n,3));ph=R.random(n)*6.28
    for k in range(34):
        q,f=kd.query(P,k=4);w=1/(q+.05);w/=w.sum(1,keepdims=True);NN=(N[f]*w[:,:,None]).sum(1);NN/=np.linalg.norm(NN,axis=1,keepdims=True)+1e-9;TT=(T[f]*w[:,:,None]).sum(1)
        h=((P-cen[f[:,0]])*N[f[:,0]]).sum(1);flat=np.linalg.norm(P-cen[f[:,0]]-h[:,None]*N[f[:,0]],axis=1);off=flat>np.sqrt(ar[f[:,0]])*1.15+.06
        P=np.where(off[:,None],P,P+(lift-h)[:,None]*NN*.6);path[:,k]=P+0*P;s_=np.cross(D,NN);side[:,k]=s_/(np.linalg.norm(s_,axis=1,keepdims=True)+1e-9);fac[:,k]=f[:,0]
        alive+=off*np.where(P[:,1]>np.percentile(cen[:,1],22),9,1);end=np.where((end==34)&((alive>ov)|(k>=L)),k,end)
        G=np.where(off[:,None],D*np.array([.72,1,.72])*.8+np.array([0,-.3,0]),D*.45+TT*.55)+wob*(.25+.5*off[:,None]);D=G/(np.linalg.norm(G,axis=1,keepdims=True)+1e-9);P=P+D*st
    amp=o.get('wave',.06);cl=np.sin(a[f0]@np.array([[2.1,1.3,-1.7],[1.1,-2.3,.7]]).T*1.6);kk=np.arange(34)[None]/34;path+=side*(amp*kk*(np.sin(kk*o.get('freq',11)+cl[:,:1]*3)+.35*np.sin(kk*23+ph[:,None])))[:,:,None]
    V=[];I_=[];C=[];FI=[];UV=[]
    wd=o.get('w',.0075)*R.uniform(.6,1.5,n);shade=R.uniform(.62,1.35,n)
    for i in range(n):
        m=min(end[i],33)
        if m<3:continue
        s0=len(V)
        for k in range(0,m+1):
            t=k/m;w=wd[i]*(1-t**3)*(.35+.65*min(1,t*5));V.append(path[i,k]-side[i,k]*w);V.append(path[i,k]+side[i,k]*w);FI+=[fac[i,k]]*2;u=.0;UV+=[(shade[i],t)]*2
            if k<m:q=s0+k*2;I_+=[(q,q+2,q+1),(q+1,q+2,q+3)]
    V=np.array(V);FI=np.array(FI);bv=tris[FI,0]
    # colour of every hair : taken from the hair picture where the hair starts
    return V,np.array(I_),np.array(UV),ww[bv],uv[tuv[FI,0]],N[FI]
def build(name,c,out):
    p=shape(c);buf=bytearray();man={'name':name,'cap':c.get('cap',0),'pieces':[],'ex':EX,'bones':[]}
    def put(a):
        a=np.ascontiguousarray(a);o=len(buf);buf.extend(a.tobytes());buf.extend(b'\0'*(-len(buf)%4));return[o,int(a.size)]
    race=max(c.get('race',{'caucasian':1}).items(),key=lambda x:x[1])[0]
    low=p[:13380,1].min()
    exd=[]
    for e in EX:i,d=tgt(f'expression/units/{race}/{e}');D=np.zeros((NV,3));D[i]=d;exd.append(D)
    J={k:p[v].mean(0) for k,v in BM['joints'].items()};nm=[b['name'] for b in BM['bones']]
    for b in BM['bones']:man['bones'].append([b['name'],nm.index(b['parent']) if b['parent'] else -1,*[float(x) for x in (J[b['head']]-[0,low,0])*.1],*[float(x) for x in (J[b['tail']]-[0,low,0])*.1]])
    dele=np.zeros(NV,bool)
    def piece(kind,pos,tris,tuv,uv,w,ex,mat):
        # one vertex for each (position, uv) pair
        key=tris.reshape(-1).astype(np.int64)*1000003+tuv.reshape(-1);u,ix,inv=np.unique(key,return_index=True,return_inverse=True);vi=tris.reshape(-1)[ix];ti=tuv.reshape(-1)[ix]
        P=(pos-[0,low,0])*.1
        # smooth normals over the shared points
        a,b,cc=P[tris[:,0]],P[tris[:,1]],P[tris[:,2]];fn=np.cross(b-a,cc-a);N=np.zeros_like(P)
        for k in range(3):np.add.at(N,tris[:,k],fn)
        N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-12
        t4=np.argsort(-w,1)[:,:4];w4=np.take_along_axis(w,t4,1);w4=w4/(w4.sum(1,keepdims=True)+1e-9)
        d={'kind':kind,'mat':mat,'pos':put(P[vi].astype('<f4')),'nor':put(N[vi].astype('<f4')),'uv':put(uv[ti].astype('<f4')),'idx':put(inv.reshape(-1).astype('<u4')),'si':put(t4[vi].astype('<u2')),'sw':put(w4[vi].astype('<f4')),'src':put(vi.astype('<u4')),'ex':[]}
        if ex is not None:
            for D in ex:
                q=D[vi]*.1;m=np.abs(q).max(1)>2e-5;ii=np.where(m)[0];d['ex'].append([put(ii.astype('<u4')),put(q[ii].astype('<f4'))])
        man['pieces'].append(d)
    def proxy(kind,file,mat):
        M,a=rd(file);R=a['refs'].reshape(-1,3).astype(int);w=a['weights'].reshape(-1,3).astype(float);sc=np.array([abs(p[s[0]][k]-p[s[1]][k])/s[2] if s else 1. for k,s in enumerate(M['scale'] or [None]*3)]);off=a['offsets'].reshape(-1,3)*sc
        pos=(p[R]*w[:,:,None]).sum(1)+off
        if 'deleteVerts' in a and len(a['deleteVerts']) and kind in('outfit','shoes'):dele[a['deleteVerts']]=True
        fs=a['faceSizes'];tr=[];tu=[];o=0
        for n in map(int,fs):
            f=a['faceVerts'][o:o+n];u=a['faceUVs'][o:o+n];o+=n
            for k in range(1,n-1):tr.append((f[0],f[k],f[k+1]));tu.append((u[0],u[k],u[k+1]))
        ww=(W[R]*w[:,:,None]).sum(1);ww=np.maximum(ww,0)
        if kind=='outfit' and c.get('loose'):   # a wide cloth with folds instead of a tight one
            tt=np.array(tr);fn=np.cross(pos[tt[:,1]]-pos[tt[:,0]],pos[tt[:,2]]-pos[tt[:,0]]);NN=np.zeros_like(pos)
            for k in range(3):np.add.at(NN,tt[:,k],fn)
            key=np.round(pos,3);_,inv=np.unique(key,axis=0,return_inverse=True);S=np.zeros((inv.max()+1,3));np.add.at(S,inv.ravel(),NN);NN=S[inv.ravel()];NN/=np.linalg.norm(NN,axis=1,keepdims=True)+1e-9
            ys=pos[:,1];wy=J['spine04____head'][1] if 'spine04____head' in J else J['spine05____head'][1];hb=ys.min();dn=np.clip((wy-ys)/(wy-hb),0,1);up=np.clip((ys-wy)/2.2,0,1)*np.clip((J['clavicle.L____head'][1]-ys)/2.0,0,1);an=np.arctan2(pos[:,0],pos[:,2]);arm=np.abs(pos[:,0])>1.9;q=c['loose']
            fold=np.sin(an*13+np.sin(ys*.7)*.9)*.6+np.sin(an*23+1.3+ys*.25)*.4
            am=np.where(arm&(ys>wy),.10,(.10+(.55 if c.get("long",0)<1 else .95)*dn**.8+.50*up))*q+np.where(arm&(ys>wy),.05,.05+.34*dn**.7+.16*up)*fold*q
            pos=pos+NN*np.array([1,.25,1])*am[:,None];pos[:,1]-=dn*c.get('long',0)*(1+.05*fold)
        ex=[(D[R]*w[:,:,None]).sum(1) for D in exd] if kind in('eyebrows','eyelashes','beard') else None
        tr,tu,uu=np.array(tr),np.array(tu),a['uvs'].reshape(-1,2);piece(kind,pos,tr,tu,uu,ww,ex,mat)
        if kind=='hair' and c.get('strands'):
            from PIL import Image
            im=np.asarray(Image.open(A+'textures/'+mat['diffuse']).convert('RGB')).astype(float)/255;V,Ix,UV,sw,tuv_,sn=strands(pos,tr,tu,uu,ww,c['strands'],len(name));H,W_=im.shape[:2]
            col=im[((1-tuv_[:,1])%1*(H-1)).astype(int),(tuv_[:,0]%1*(W_-1)).astype(int)]**2.2;av=col.mean(0);col=(col*.5+av*.5)*UV[:,:1]*(1+.25*UV[:,1:]);piece('strands',V,Ix,Ix,UV,sw,None,mat);d=man['pieces'][-1]
            src=np.frombuffer(bytes(buf[d['src'][0]:d['src'][0]+d['src'][1]*4]),'<u4');d['col']=put(col[src].astype('<f4'));d['nor']=put(sn[src].astype('<f4'))
    cat=lambda k,i:next(x for x in CAT[k] if x['id']==i)
    for k,key in(('outfit','outfits'),('shoes','shoes'),('hat','hats'),('hair','hair'),('eyebrows','eyebrows'),('eyelashes','eyelashes'),('teeth','teeth')):
        if c.get(k):x=cat(key,c[k]);proxy(k,x['file'],{**x['material'],**({'diffuse':'outfit_wdg_mycenaean_tunic_solid.jpg'} if c.get('loose') and k=='outfit' else {}),**c.get('m',{}).get(k,{})})
    proxy('eyes','proxies/eyes_high-poly.pack',{'diffuse':f"eyes_{c.get('eye','brown')}.png"});proxy('tongue','proxies/tongue_tongue01.pack',{'diffuse':'tongue_tongue01.jpg'})
    F=B['faceVerts'].reshape(-1,4);U=B['faceUVs'].reshape(-1,4);ok=~dele[F].all(1)&(F.max(1)<13380);F=F[ok];U=U[ok]
    piece('body',p,np.concatenate([F[:,[0,1,2]],F[:,[0,2,3]]]),np.concatenate([U[:,[0,1,2]],U[:,[0,2,3]]]),B['uvs'].reshape(-1,2),W,exd,{'diffuse':c['skin'],**c.get('m',{}).get('body',{})})
    os.makedirs(out,exist_ok=True);open(f'{out}/{name}.bin','wb').write(buf);json.dump(man,open(f'{out}/{name}.json','w'));print(name,'height %.2f m'%((p[:13380,1].max()-low)*.1),len(buf)//1024,'KB')
if __name__=='__main__':
    C=json.load(open(os.environ.get('CAST','cast.json')))
    for n in(sys.argv[1:] or C):build(n,C[n],'p')
