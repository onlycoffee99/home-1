#!/usr/bin/env python3
# 繳費收據影本 PDF(A4 直式 300dpi):縣府會勘通知單說明四要求收據影本送水利行政科
from PIL import Image, ImageDraw, ImageFont
FT = '/usr/share/fonts/truetype/arphic/ukai.ttc'
f = lambda s: ImageFont.truetype(FT, s)
W, H = 2480, 3508
pg = Image.new('RGB', (W, H), 'white'); D = ImageDraw.Draw(pg)
D.text((W//2, 120), '政達木業有限公司二廠　繳費收據影本', font=f(80), fill='black', anchor='mm')
D.text((W//2, 230), '依　貴府115年12月4日府水行字第1150216351號會勘通知單說明三、四辦理', font=f(46), fill=(60,60,60), anchor='mm')
D.text((W//2, 300), '115年12月10日繳納:審查費4,000元＋保證金20,000元,合計24,000元', font=f(46), fill=(60,60,60), anchor='mm')
im = Image.open('收文/1151210_繳費收據_NOAQ0080388-0390.jpg').convert('RGB')
top, bot = 370, 3300
s = min((W-240)/im.width, (bot-top)/im.height)
im = im.resize((int(im.width*s), int(im.height*s)), Image.LANCZOS)
pg.paste(im, ((W-im.width)//2, top))
D.text((150, 3360), '宜統字第NOAQ0080388號(版橋保證金10,000)、0080389號(搭排保證金10,000)、0080390號(審查費4,000)', font=f(40), fill='black')
pg.save('25_繳費收據影本_政達二廠_1151210.pdf', resolution=300)
print('ok')
