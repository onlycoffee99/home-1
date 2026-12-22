# 在附圖一標三座舞台概略位置(待主辦確認)
import os
from PIL import Image,ImageDraw,ImageFont
H=os.path.dirname(os.path.abspath(__file__));k=2479/1622
F=ImageFont.truetype('/usr/share/fonts/truetype/arphic/ukai.ttc',38,index=2)
def mark(im):
    d=ImageDraw.Draw(im)
    for n,x,y,tx,ty in(('蘭城舞台',560,1270,265,1255),('暴動舞台(概略)',640,1090,590,965),('龜山島舞台(概略)',508,1115,215,1040)):
        c=lambda a,b:(int((a-155)*k),int((b-300)*k))
        X,Y=c(x,y);A,B=c(tx,ty);L=d.textlength(n,font=F)
        d.line([(A+L/2,B+22),(X,Y)],fill=(0,70,200),width=5);d.ellipse([X-15,Y-15,X+15,Y+15],fill=(0,70,200))
        d.rectangle([A-8,B-6,A+L+8,B+46],fill='white',outline=(0,70,200),width=4);d.text((A,B),n,font=F,fill=(0,70,200))
    return im
mark(Image.open(H+'/圖/附圖一_園區.png').convert('RGB')).save(H+'/圖/附圖一_舞台.png')
