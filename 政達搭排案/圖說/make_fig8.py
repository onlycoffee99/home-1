#!/usr/bin/env python3
# 圖八 地界標示圖(現地平面示意)— 115/12/10 縣府會勘後補件:地界=渠道靠道路側邊牆(329/328交界);放流管管徑30 cm,路線依原圖說
# 版型沿用圖說(圖四)外框與標題欄;產 圖八_地界標示圖.svg,並可插入 圖說_列印版_1150912最終修正.html
# 用法: python3 make_fig8.py
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
FF = "font-family=\"'標楷體','DFKai-SB','AR PL UKai TW',serif\""

def T(x, y, s, size=13, fill='#111', anchor='start', bold=False, rot=None):
    b = ' font-weight="700"' if bold else ''
    r = f' transform="rotate({rot} {x} {y})"' if rot is not None else ''
    return f'<text x="{x}" y="{y}" {FF} font-size="{size}" fill="{fill}" text-anchor="{anchor}"{b}{r}>{s}</text>'

o = ['<svg xmlns="http://www.w3.org/2000/svg" width="1123" height="794" viewBox="0 0 1123 794"><defs>',
     '<marker id="a8" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,1 L9,5 L0,9 z" fill="#1565c0"/></marker>',
     '<pattern id="h8" width="8" height="8" patternTransform="rotate(45)" patternUnits="userSpaceOnUse"><line x1="0" y1="0" x2="0" y2="8" stroke="#e6a700" stroke-width="1.6"/></pattern>',
     '</defs>',
     '<rect x="0" y="0" width="1123" height="794" fill="#fff"/>',
     '<rect x="14" y="14" width="1095" height="766" fill="none" stroke="#222" stroke-width="1.6"/>',
     T(46, 44, '圖八　地界標示圖（現地平面示意）', 17, bold=True),
     '<rect x="46" y="62" width="700" height="600" fill="#fff" stroke="#666" stroke-width="1.2"/>']
# 縣府道路(交通用地)
o += ['<rect x="66" y="80" width="660" height="70" fill="#eeeeee" stroke="#999" stroke-width="1.4"/>',
      T(82, 112, '縣府道路（梅山段 328・宜30線）', 14, '#333', bold=True)]
# 329 梅花大排
o += ['<rect x="66" y="150" width="660" height="84" fill="#e3f2fd" stroke="#1565c0" stroke-width="1.6"/>',
      '<line x1="90" y1="210" x2="700" y2="210" stroke="#1565c0" stroke-width="6" marker-end="url(#a8)"/>',
      T(82, 190, '梅山段 329（水利用地）＝梅花大排　寬約 3.83 m　流向 →', 14, '#0d47a1', bold=True)]
# 349 廠區
o += ['<polygon points="150,234 600,234 600,640 150,640" fill="url(#h8)" fill-opacity="0.55" stroke="#b8860b" stroke-width="1.6"/>',
      T(375, 440, '梅山段 349', 20, '#7a5c00', 'middle', True),
      T(375, 466, '政達木業有限公司二廠', 15, '#7a5c00', 'middle'),
      T(375, 486, '（申請人使用之廠區土地，2,602.16 ㎡）', 12, '#8a7000', 'middle'),
      '<rect x="480" y="234" width="38" height="10" fill="#6d4c41"/>', T(499, 284, '廠區正門口', 13, '#4e342e', 'middle', True)]
# 版橋(正門口,跨越329至道路)
o += ['<rect x="460" y="118" width="78" height="122" fill="#bdbdbd" fill-opacity="0.85" stroke="#555" stroke-width="1.6"/>',
      '<rect x="460" y="118" width="78" height="32" fill="none" stroke="#6a1b9a" stroke-width="2.4" stroke-dasharray="5 3"/>',
      '<line x1="538" y1="128" x2="566" y2="104" stroke="#6a1b9a" stroke-width="1.6"/>',
      T(568, 102, '版橋部分位於328（宜30線）', 12, '#6a1b9a', bold=True),
      T(499, 256, '既設版橋', 12, '#333', 'middle', True), T(499, 270, '4.9 m×7.6 m', 11, '#555', 'middle')]
# 地界 = 329/328 交界 = 梅花排水渠道靠道路側邊牆(115/12/14 老闆更正:水管不是地界)
o += ['<line x1="66" y1="150" x2="726" y2="150" stroke="#d50000" stroke-width="5"/>',
      '<rect x="120" y="137" width="236" height="26" rx="4" fill="#d50000"/>',
      T(238, 155, '地界線（渠道靠道路側邊牆）', 13, '#fff', 'middle', True)]
# 既設放流管(管徑30 cm):依原送件圖說(圖二、圖四),由廠內放流池經正門口側穿入 329 至介入口
o += ['<rect x="550" y="330" width="50" height="34" fill="#fff" stroke="#6d4c41" stroke-width="1.6"/>',
      T(575, 352, '放流池', 11, '#4e342e', 'middle', True),
      '<line x1="575" y1="330" x2="575" y2="206" stroke="#9e9e9e" stroke-width="12"/>',
      '<circle cx="575" cy="200" r="8" fill="#c62828" stroke="#fff" stroke-width="2"/>',
      T(592, 226, '介入口', 13, '#c62828', 'start', True),
      T(560, 316, '既設放流管', 12, '#424242', 'end', True), T(560, 332, '管徑 30 cm', 12, '#424242', 'end')]
# 地界標籤
o += ['<rect x="170" y="268" width="196" height="118" rx="6" fill="#fff" stroke="#d50000" stroke-width="2.2"/>',
      T(268, 292, '地界線', 16, '#d50000', 'middle', True),
      T(268, 314, '水利用地（329）與', 13, '#d50000', 'middle', True),
      T(268, 332, '宜30線（328）之交界', 13, '#d50000', 'middle', True),
      T(268, 352, '＝梅花排水渠道靠道路側邊牆', 12, '#111', 'middle', True),
      T(268, 372, '（115.12.10 會勘現場指認）', 11, '#555', 'middle'),
      '<line x1="330" y1="268" x2="330" y2="153" stroke="#d50000" stroke-width="2" stroke-dasharray="4 3"/>',
      T(76, 654, '※ 示意圖，不按比例。地界為梅花排水渠道靠道路側邊牆（地籍329／328交界）；放流管路線依原送件圖說圖二、圖四，管徑現地實測。', 11, '#777')]
# 右側說明欄
o += ['<rect x="766" y="62" width="332" height="230" fill="#fcfcfc" stroke="#333" stroke-width="1.2" rx="4"/>',
      T(780, 86, '圖　例', 15, bold=True),
      '<line x1="784" y1="110" x2="830" y2="110" stroke="#d50000" stroke-width="4"/>', T(842, 114, '地界線（渠道邊牆＝329／328交界）', 12),
      '<line x1="784" y1="136" x2="830" y2="136" stroke="#9e9e9e" stroke-width="12"/>', T(842, 140, '既設水管（管徑 30 cm）', 12),
      '<rect x="784" y="154" width="46" height="18" fill="#eeeeee" stroke="#999"/>', T(842, 168, '縣府道路（梅山段328・宜30線）', 12),
      '<circle cx="807" cy="188" r="7" fill="#c62828"/>', T(842, 192, '介入口（放流口）', 12),
      '<rect x="784" y="206" width="46" height="18" fill="url(#h8)" stroke="#b8860b"/>', T(842, 220, '申請人廠區（梅山段349）', 12),
      '<rect x="784" y="232" width="46" height="18" fill="#e3f2fd" stroke="#1565c0"/>', T(842, 246, '水利用地（梅山段329・梅花大排）', 12),
      '<rect x="784" y="258" width="46" height="18" fill="#bdbdbd" stroke="#555"/>', T(842, 272, '既設版橋（正門口）', 12)]
o += ['<rect x="766" y="304" width="332" height="170" fill="#fff8f8" stroke="#c62828" stroke-width="1.2" rx="4"/>',
      T(780, 328, '水管規格（現地實測）', 14, '#c62828', bold=True),
      T(782, 352, '管　徑：30 cm（300 mm）', 13), T(782, 374, '路　線：廠內放流池經正門口側', 13),
      T(782, 396, '　　　　至梅花大排介入口（同圖二、圖四）', 13), T(782, 418, '占用寬度：以管徑計約 0.3 m', 13),
      T(782, 440, '量測日期：115年12月（業主現場量測）', 12, '#555'),
      T(782, 460, '現況照片：詳附現場照片', 12, '#555')]
o += ['<rect x="766" y="486" width="332" height="120" fill="#f4f9ff" stroke="#1565c0" stroke-width="1.2" rx="4"/>',
      T(780, 510, '土地標示', 14, '#0d47a1', bold=True),
      T(782, 534, '申請人土地：冬山鄉梅山段349地號', 12), T(782, 554, '水利用地　：冬山鄉梅山段329地號', 12),
      T(782, 574, '縣府道路　：冬山鄉梅山段328地號（宜30線）', 12), T(782, 594, '依地籍圖謄本及府水行字第1150216351號會勘通知單', 11, '#555')]
# 標題欄
o += ['<rect x="779" y="688" width="330" height="92" fill="#fafafa" stroke="#222" stroke-width="1.4"/>',
      T(791, 712, '圖八　地界標示圖', 17, bold=True), T(791, 732, '水利用地與宜30線交界（渠道靠道路側邊牆）', 13, '#444'),
      '<line x1="787" y1="740" x2="1101" y2="740" stroke="#bbb"/>',
      T(791, 756, '案名：政達木業有限公司二廠生活污水搭排', 12, '#333'),
      T(791, 771, '現況圖（既設，無新設施工）｜ 115.12 補件 ｜ 第 8 張', 12, '#333')]
o.append('</svg>')
svg = '\n'.join(o)
open(os.path.join(HERE, '圖八_地界標示圖.svg'), 'w', encoding='utf-8').write(svg)

# 插入(或更新)圖說列印版 html 的最後一頁
hp = os.path.join(HERE, '圖說_列印版_1150912最終修正.html')
h = open(hp, encoding='utf-8').read()
h = re.sub(r'<div class="pg" id="fig8">.*?</div>\n?', '', h, flags=re.S)
h = h.rstrip() + f'\n<div class="pg" id="fig8">{svg}</div>\n'
open(hp, 'w', encoding='utf-8').write(h)
print('ok')
