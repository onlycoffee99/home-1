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
    # 紅字「活動範圍：礁溪劇場」改「礁溪劇場」(活動另含兩座舞台)
    import numpy as np
    a=np.array(im).astype(int);r=(a[...,0]>170)&(a[...,1]<80)&(a[...,2]<80);ys,xs=np.where(r)
    x0,y0=xs.min(),ys[xs<xs.min()+4].min();y1=ys[xs<xs.min()+4].max();row=np.where(r[y0+1])[0];x1=row[0]+int(np.argmax(np.diff(row)>1)) if (np.diff(row)>1).any() else row[-1]
    print('red label',x0,y0,x1,y1)
    d.rectangle([x0,y0,x1,y1],fill='white',outline=(200,0,0),width=4);t='礁溪劇場(紅框)';d.text((x0+(x1-x0-d.textlength(t,font=F))/2,y0+(y1-y0-40)/2),t,font=F,fill=(200,0,0))
    return im
mark(Image.open(H+'/圖/附圖一_園區.png').convert('RGB')).save(H+'/圖/附圖一_舞台.png')
