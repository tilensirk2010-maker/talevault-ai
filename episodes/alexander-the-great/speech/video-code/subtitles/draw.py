import json,re,sys,os
from multiprocessing import Pool
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W=json.load(open('subs/w1.json'));w=[[a[0],a[1],a[2]] for a in W]
def fix(n,word,t):   # n-th line, word -> right time
    for a,b in zip(W,w):
        if a[3]==n and a[0]==word:b[1]=t;return
    raise SystemExit((n,word))
for n,a,t in[(1,'then',3.1),(2,'go.',4.55),(3,'Go',6.2),(17,'if',35.64),(17,'you',35.73),(17,'in',36.48),(17,'fear.',36.63),(20,'who',42.55),(22,'who',48.0),(23,'while',50.0),(24,'When',54.45),(26,'to',58.43),(26,'you',59.42),(28,'leaving',62.05),(29,'conquered.',64.76)]:fix(n,a,t)
assert all(b[1]>a[1] for a,b in zip(w,w[1:])),[ (a,b) for a,b in zip(w,w[1:]) if b[1]<=a[1]]
G=[];c=[];n=0
def fl():
    global c,n
    if c:G.append(c)
    c=[];n=0
for q in w:
    if n+len(q[0])>15 or len(c)>=3:fl()
    c.append(q);n+=len(q[0])+1
    if q[0][-1] in '.,':fl()
fl();E=[]
for i,g in enumerate(G):
    nx=G[i+1][0][1] if i+1<len(G) else 1e9;E.append((g[0][1]-.05,min(nx-.05,g[-1][1]+(1.0 if i+1<len(G) else 2.2)),g))
SS=2;F={}
def font(p):return F.setdefault(p,ImageFont.truetype('subs/li.ttf',p))
def eb(p):p=min(1,max(0,p));k=1.9;return 1+(k+1)*(p-1)**3+k*(p-1)**2
HI=[(21.35,24.95),(24.95,27.85),(33.25,35.1),(42.05,47.55),(56.0,61.55),(61.55,66.65)]
def UP(t):return 860 if 61.55<=t<66.65 else 1050 if any(a<=t<b for a,b in HI) else 1490
def frame(i):
    t=i/30;im=Image.open(f'alexs/fr/{i:05d}.jpg').convert('RGB');h=next((e for e in E if e[0]<=t<e[1]),None)
    if h:
        s,e,g=h;px=150 if g[-1][0]=='gone.' else 98;k=.86+.14*eb((t-s)/.12);ws=[x[0].rstrip(',') for x in g];f=font(px);sp=px*.28;wd=[f.getlength(x) for x in ws];tot=sum(wd)+sp*(len(ws)-1);k*=min(1,960/tot);p=int(px*k);f=font(p);sp=p*.28;wd=[f.getlength(x) for x in ws];tot=sum(wd)+sp*(len(ws)-1);x0=540-tot/2;y=UP(t);sw=max(6,int(p*.115))
        cur=max([j for j,x in enumerate(g) if t>=x[1]-.04] or [0]);sh=Image.new('L',(1080,300),0);d=ImageDraw.Draw(sh);x=x0
        for a,b in zip(ws,wd):d.text((x,158),a,font=f,fill=190,anchor='ls',stroke_width=sw+2,stroke_fill=190);x+=b+sp
        sh=sh.filter(ImageFilter.GaussianBlur(7));im.paste((16,6,16),(0,y-150+8),sh);d=ImageDraw.Draw(im);x=x0
        for a,b in zip(ws,wd):d.text((x,y),a,font=f,fill='#24101c',anchor='ls',stroke_width=sw,stroke_fill='#24101c');x+=b+sp
        x=x0
        for j,(a,b) in enumerate(zip(ws,wd)):d.text((x,y),a,font=f,fill='#ffd23e' if j==cur else '#ffffff',anchor='ls');x+=b+sp
    im.save(f'subs/fr/{i:05d}.jpg',quality=95,subsampling=0);return i
if __name__=='__main__':
    os.makedirs('subs/fr',exist_ok=True);R=[int(float(x)*30) for x in sys.argv[1:]] or range(2400)
    with Pool(4) as p:print(len(p.map(frame,R,chunksize=20)));print(' | '.join(' '.join(x[0] for x in g) for _,_,g in E))
