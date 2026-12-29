from fontTools.ttLib import TTFont
import os
from PIL import Image,ImageDraw,ImageFont,ImageEnhance
if not os.path.exists('bangers.ttf'):f=TTFont('fonts/bangers.woff2');f.flavor=None;f.save('bangers.ttf')
def text(im,s,cy,px,col,cx=540,w=990):
    d=ImageDraw.Draw(im);f=ImageFont.truetype('bangers.ttf',px)
    while d.textlength(s,font=f)>w:px-=4;f=ImageFont.truetype('bangers.ttf',px)
    d.text((cx+px*.03,cy+px*.05),s,font=f,fill='#05070c',anchor='mm',stroke_width=int(px*.10),stroke_fill='#05070c');d.text((cx,cy),s,font=f,fill=col,anchor='mm',stroke_width=int(px*.075),stroke_fill='#0a0d14')
T='/home/user/talevault-ai/episodes/_thumbnails/'
toy=Image.open('../rex/rex/fr/00190.jpg').convert('RGB');rex=Image.open('../rex/rex/fr/00022.jpg').convert('RGB');rex=ImageEnhance.Brightness(rex).enhance(1.35)
def tr(H):
    h=H//2;im=Image.new('RGB',(1080,H));y0=350 if H>1500 else 340
    im.paste(toy.crop((0,y0,1080,y0+h)),(0,0));r=rex.crop((270,252,1080,252+int(810*h/1080))).resize((1080,h),Image.LANCZOS);im.paste(r,(0,h));ImageDraw.Draw(im).rectangle((0,h-9,1080,h+9),fill='#ffd23a')
    text(im,'STEP 0',int(h*.86),190,'#ffffff',330,600);text(im,'STEP 10',h+int(h*.86),220,'#ff4a3a',360,680);return im
tr(1920).save(T+'trex.jpg',quality=92);tr(1440).save(T+'tiktok/trex.jpg',quality=92)
a=ImageEnhance.Brightness(Image.open('th/026.90.jpg').convert('RGB')).enhance(1.22)
def f1(H):
    y=0 if H>1500 else 300;im=a.crop((0,y,1080,y+H));o=0 if H>1500 else -240
    text(im,'17TH TO 1ST',210 if H>1500 else 130,250,'#ffd23a');text(im,'POV: BRAZIL',400 if H>1500 else 285,130,'#ffffff');return im
f1(1920).save(T+'f1.jpg',quality=92);f1(1440).save(T+'tiktok/f1.jpg',quality=92)
v=Image.new('RGB',(1640,600));x=0
for n in['trex.jpg','tiktok/trex.jpg','f1.jpg','tiktok/f1.jpg']:q=Image.open(T+n);q=q.resize((int(q.width*600/q.height),600));v.paste(q,(x,0));x+=q.width+15
v.save('v.jpg')
