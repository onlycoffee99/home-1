#!/usr/bin/env python3
# 圖八 地界標示圖(現地平面示意)— 115/12/10 縣府會勘後補件:地界沿水管、水管管徑30 cm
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
# 328 農路
o += ['<rect x="66" y="80" width="660" height="56" fill="#eeeeee" stroke="#999" stroke-width="1.4"/>',
      T(82, 113, '梅山段 328（交通用地・農路）', 14, '#333', bold=True)]
# 329 梅花大排
o += ['<rect x="66" y="136" width="660" height="70" fill="#e3f2fd" stroke="#1565c0" stroke-width="1.6"/>',
      '<line x1="90" y1="186" x2="700" y2="186" stroke="#1565c0" stroke-width="6" marker-end="url(#a8)"/>',
      T(82, 162, '梅山段 329（水利用地）＝梅花大排　寬約 3.83 m　流向 →', 14, '#0d47a1', bold=True)]
# 版橋(正門口)
o += ['<rect x="460" y="130" width="78" height="82" fill="#bdbdbd" fill-opacity="0.85" stroke="#555" stroke-width="1.6"/>',
      T(499, 226, '既設版橋', 12, '#333', 'middle', True), T(499, 240, '4.9 m×7.6 m', 11, '#555', 'middle')]
# 349 廠區
o += ['<polygon points="150,206 600,206 600,640 150,640" fill="url(#h8)" fill-opacity="0.55" stroke="#b8860b" stroke-width="1.6"/>',
      T(375, 420, '梅山段 349', 20, '#7a5c00', 'middle', True),
      T(375, 446, '政達木業有限公司二廠', 15, '#7a5c00', 'middle'),
      T(375, 466, '（申請人使用之廠區土地，2,602.16 ㎡）', 12, '#8a7000', 'middle'),
      '<rect x="480" y="206" width="38" height="10" fill="#6d4c41"/>', T(499, 256, '廠區正門口', 13, '#4e342e', 'middle', True)]
# 既有圍牆(廠區右側)
o += ['<line x1="576" y1="222" x2="576" y2="632" stroke="#757575" stroke-width="4" stroke-dasharray="14 5"/>',
      T(566, 300, '既有圍牆', 12, '#555', 'end', True)]
# 水管(管徑30 cm)= 地界
o += ['<line x1="600" y1="640" x2="600" y2="212" stroke="#9e9e9e" stroke-width="12" stroke-linecap="round"/>',
      '<line x1="600" y1="212" x2="600" y2="190" stroke="#9e9e9e" stroke-width="12"/>',
      '<line x1="600" y1="640" x2="600" y2="206" stroke="#d50000" stroke-width="4"/>',
      '<circle cx="600" cy="196" r="8" fill="#c62828" stroke="#fff" stroke-width="2"/>',
      T(612, 228, '介入口（放流口）', 13, '#c62828', bold=True),
      '<rect x="544" y="580" width="40" height="28" rx="4" fill="#fff3e0" stroke="#e65100" stroke-width="1.4"/>',
      T(564, 599, '化糞池', 11, '#e65100', 'middle', True),
      '<line x1="584" y1="594" x2="600" y2="594" stroke="#e65100" stroke-width="3"/>']
# 地界標籤
o += ['<rect x="612" y="330" width="126" height="110" rx="6" fill="#fff" stroke="#d50000" stroke-width="2.2"/>',
      T(675, 354, '地界線', 16, '#d50000', 'middle', True),
      T(675, 376, '＝沿既設水管', 13, '#d50000', 'middle', True),
      T(675, 396, '管徑 30 cm', 13, '#111', 'middle', True),
      T(675, 416, '（業主現場指認）', 11, '#555', 'middle'),
      T(675, 432, '115.12.10 會勘', 11, '#555', 'middle'),
      '<line x1="612" y1="385" x2="604" y2="385" stroke="#d50000" stroke-width="2"/>',
      T(76, 654, '※ 示意圖，不按比例。地界依現地水管線經業主指認，非地政鑑界成果；介入口位置、管線長度依現地實測。', 11, '#777')]
# 右側說明欄
o += ['<rect x="766" y="62" width="332" height="230" fill="#fcfcfc" stroke="#333" stroke-width="1.2" rx="4"/>',
      T(780, 86, '圖　例', 15, bold=True),
      '<line x1="784" y1="110" x2="830" y2="110" stroke="#d50000" stroke-width="4"/>', T(842, 114, '地界線（沿水管）', 12),
      '<line x1="784" y1="136" x2="830" y2="136" stroke="#9e9e9e" stroke-width="12"/>', T(842, 140, '既設水管（管徑 30 cm）', 12),
      '<line x1="784" y1="162" x2="830" y2="162" stroke="#757575" stroke-width="4" stroke-dasharray="14 5"/>', T(842, 166, '既有圍牆', 12),
      '<circle cx="807" cy="188" r="7" fill="#c62828"/>', T(842, 192, '介入口（放流口）', 12),
      '<rect x="784" y="206" width="46" height="18" fill="url(#h8)" stroke="#b8860b"/>', T(842, 220, '申請人廠區（梅山段349）', 12),
      '<rect x="784" y="232" width="46" height="18" fill="#e3f2fd" stroke="#1565c0"/>', T(842, 246, '水利用地（梅山段329・梅花大排）', 12),
      '<rect x="784" y="258" width="46" height="18" fill="#bdbdbd" stroke="#555"/>', T(842, 272, '既設版橋（正門口）', 12)]
o += ['<rect x="766" y="304" width="332" height="170" fill="#fff8f8" stroke="#c62828" stroke-width="1.2" rx="4"/>',
      T(780, 328, '水管規格（現地實測）', 14, '#c62828', bold=True),
      T(782, 352, '管　徑：30 cm（300 mm）', 13), T(782, 374, '位　置：廠區側邊圍牆外側，沿地界', 13),
      T(782, 396, '　　　　至梅花大排護岸介入口', 13), T(782, 418, '占用寬度：以管徑計約 0.3 m', 13),
      T(782, 440, '量測日期：115年12月（業主現場量測）', 12, '#555'),
      T(782, 460, '現況照片：詳附現場照片', 12, '#555')]
o += ['<rect x="766" y="486" width="332" height="120" fill="#f4f9ff" stroke="#1565c0" stroke-width="1.2" rx="4"/>',
      T(780, 510, '土地標示', 14, '#0d47a1', bold=True),
      T(782, 534, '申請人土地：冬山鄉梅山段349地號', 12), T(782, 554, '水利用地　：冬山鄉梅山段329地號', 12),
      T(782, 574, '交通用地　：冬山鄉梅山段328地號', 12), T(782, 594, '地籍依羅東地政事務所地籍圖謄本', 12, '#555')]
# 標題欄
o += ['<rect x="779" y="688" width="330" height="92" fill="#fafafa" stroke="#222" stroke-width="1.4"/>',
      T(791, 712, '圖八　地界標示圖', 17, bold=True), T(791, 732, '現地平面示意（地界沿水管，管徑30 cm）', 13, '#444'),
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
