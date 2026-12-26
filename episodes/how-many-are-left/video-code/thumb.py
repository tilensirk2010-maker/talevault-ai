import sys
from PIL import Image,ImageDraw,ImageFont,ImageOps,ImageEnhance,ImageFilter
import numpy as np
im=Image.open('th/03625.jpg').convert('RGB').resize((1408,792),3);im=im.crop((0,0,1408,720));S=235
W=Image.new('RGB',(1280,720));W.paste(ImageOps.mirror(im.crop((0,0,S,720))),(0,0));W.paste(im.crop((0,0,1280-S,720)),(S,0))
W=ImageEnhance.Brightness(ImageEnhance.Contrast(W).enhance(1.12)).enhance(1.12)
a=np.asarray(W).astype(float);x=np.linspace(0,1,1280)[None,:,None];a*=np.clip(.35+1.5*x,.0,1);W=Image.fromarray(a.clip(0,255).astype('uint8'))
def f(n):return ImageFont.truetype(sys.argv[1],n)
def txt(xy,t,n,c):
    s=Image.new('L',W.size,0);ImageDraw.Draw(s).text(xy,t,font=f(n),fill=255,stroke_width=14);W.paste((0,0,0),(0,0),s.filter(ImageFilter.GaussianBlur(9)));ImageDraw.Draw(W).text(xy,t,font=f(n),fill=c,stroke_width=5,stroke_fill=(0,0,0))
txt((38,150),"DON'T",150,(255,255,255));txt((38,300),"SMILE",150,(255,52,40));txt((38,450),"BACK",150,(255,255,255))
W.save(sys.argv[2],quality=93)
