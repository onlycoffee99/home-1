#!/usr/bin/env python3
# 在老闆 115/12/4 拍的現場照片上標示既設放流管位置(115/12/14 老闆更正:水管不是地界),出 A4 直式 PDF
# 用法: python3 mark_photos.py   (在本資料夾執行)
from PIL import Image, ImageDraw, ImageFont
FT = '/usr/share/fonts/truetype/arphic/ukai.ttc'
f = lambda s: ImageFont.truetype(FT, s)
RED = (230, 110, 0)   # 橘色=放流管(紅色保留給地界)
# (檔名, 可見水管點, 草叢內延伸點, 標籤位置, 說明)
P = [
 ('1151204_地界水管_遠.jpg',
  # 115/12/4 老闆在手機上手繪更正:水管過可見段後沿圍牆坡腳往左彎到畫面左緣
  [(639,418),(632,480),(620,540),(600,610),(566,665),(525,720),(478,768),(420,812),(361,849),(290,878),(214,900),(140,914),(67,922),(5,930)],
  [],
  (660,560), '照片一(遠景):既設放流管位置(管徑30cm)'),
 ('1151204_地界水管_近.jpg',
  [(452,200),(462,260),(462,360),(428,420),(415,500),(410,600),(404,700),(395,800),(386,900),(375,965)],
  [],
  (500,640), '照片二(近景):既設放流管位置(管徑30cm)'),
]
pages = []
for fn, solid, dash, lab, title in P:
    im = Image.open(fn).convert('RGB')
    im = im.crop((0, 0, im.width, 1310))          # 去掉手機浮水印列
    d = ImageDraw.Draw(im)
    d.line(solid, fill=RED, width=14, joint='curve')
    for a, b in zip(dash, dash[1:]):                # 虛線:草叢內推估延伸
        n = int(((b[0]-a[0])**2 + (b[1]-a[1])**2) ** .5 // 30)
        for i in range(0, n, 2):
            p = (a[0]+(b[0]-a[0])*i/n, a[1]+(b[1]-a[1])*i/n)
            q = (a[0]+(b[0]-a[0])*(i+1)/n, a[1]+(b[1]-a[1])*(i+1)/n)
            d.line([p, q], fill=RED, width=10)
    x, y = lab
    tx = '既設放流管(管徑30cm)'
    w = d.textlength(tx, font=f(46))
    d.rounded_rectangle((x-12, y-10, x+w+12, y+62), 10, fill=(255,255,255), outline=RED, width=5)
    d.text((x, y), tx, font=f(46), fill=RED)
    d.line([(x-12, y+26), (solid[len(solid)//2][0]+12, solid[len(solid)//2][1])], fill=RED, width=5)
    # A4 直式頁(150dpi:1240x1754)
    pg = Image.new('RGB', (1240, 1754), 'white'); D = ImageDraw.Draw(pg)
    D.text((70, 50), '政達木業有限公司二廠　既設放流管位置照片', font=f(48), fill='black')
    D.text((70, 118), title + '　(115年12月4日攝)', font=f(34), fill=(60,60,60))
    s = min(1100/im.width, 1380/im.height); im2 = im.resize((int(im.width*s), int(im.height*s)))
    pg.paste(im2, ((1240-im2.width)//2, 180))
    yb = 180 + im2.height + 20
    D.text((70, yb), '橘色實線:既設放流管位置(業主現場指認),管徑30公分。', font=f(28), fill='black')
    D.text((70, yb+40), '地界為梅花排水渠道靠道路側邊牆,詳圖八;放流管非地界。', font=f(28), fill='black')
    pages.append(pg)
    pg.save(fn.replace('.jpg', '_標示.png'))
pages[0].save('../../22_既設放流管位置照片_政達二廠_1151204.pdf', save_all=True, append_images=pages[1:], resolution=150)
print('ok')
