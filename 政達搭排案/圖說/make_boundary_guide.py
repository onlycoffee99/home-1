#!/usr/bin/env python3
# 115/12/10 縣府水利資源處現場會勘:地界標示指引(以圖三地籍套繪圖為底,加註打樁位置)
# 用法(在 repo 根目錄): python3 政達搭排案/圖說/make_boundary_guide.py
#   → 政達搭排案/圖說/現勘地界標示指引_1151210.html,再 node tools/html2pdf.js 轉 PDF
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
svg = open(os.path.join(HERE, '圖三_地籍圖套繪圖.svg'), encoding='utf-8').read()

A, B, C, D = (447.96, 160.62), (537.59, 210.55), (344.08, 555.38), (254.41, 505.49)
F = "font-family=\"'Microsoft JhengHei','微軟正黑體',sans-serif\""
ov = []
# 349 四周界線(紅色粗虛線),正面 A-B 加粗
ov.append(f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]},{C[1]} {D[0]},{D[1]}" fill="none" stroke="#d50000" stroke-width="3" stroke-dasharray="10 6"/>')
ov.append(f'<line x1="{A[0]}" y1="{A[1]}" x2="{B[0]}" y2="{B[1]}" stroke="#d50000" stroke-width="7" stroke-opacity="0.85"/>')
for (x, y), n, dx, dy in [(A, '①', -34, -6), (B, '②', 14, 22), (C, '③', 14, 18), (D, '④', -36, 14)]:
    ov.append(f'<circle cx="{x}" cy="{y}" r="9" fill="#ffeb3b" stroke="#d50000" stroke-width="3"/>')
    ov.append(f'<text x="{x+dx}" y="{y+dy}" {F} font-size="22" font-weight="700" fill="#d50000">{n}</text>')
# 說明框
ov.append('<rect x="560" y="400" width="200" height="246" fill="#fffde7" stroke="#d50000" stroke-width="2" rx="6"/>')
lines = [('現勘前標示(115/12/10)', 15, 700), ('━ 紅粗線 A-B:349 與', 13, 400), ('　329 水利用地交界', 13, 400),
         ('　(正門口前,必標)', 13, 700), ('┅ 紅虛線:349 其餘界線', 13, 400),
         ('①②:必打樁+噴漆', 13, 700), ('③④:後側,有界樁', 13, 400), ('　找出即可', 13, 400),
         ('另噴:介入口位置(●紅)', 13, 400), ('　版橋兩端', 13, 400),
         ('A-B 長 26.0 m', 13, 700), ('A-D、B-C 長 100.2 m', 13, 700)]
y = 424
for t, s, w in lines:
    ov.append(f'<text x="570" y="{y}" {F} font-size="{s}" font-weight="{w}" fill="#111">{t}</text>')
    y += 19
svg = svg.replace('</svg>', '\n'.join(ov) + '\n</svg>')
svg = re.sub(r'<svg ([^>]*)width="1123" height="794"', r'<svg \1width="100%" height="100%"', svg, count=1)

html = f'''<!DOCTYPE html><html lang="zh-Hant"><head><meta charset="utf-8">
<title>政達二廠 現勘地界標示指引 1151210</title>
<style>
@page {{ size: A4 landscape; margin: 0; }}
body {{ margin:0; font-family:'標楷體','AR PL UKai TW','Microsoft JhengHei',sans-serif; }}
.pg {{ width:297mm; height:210mm; box-sizing:border-box; page-break-after:always; overflow:hidden; }}
.map {{ padding:4mm; }}
.txt {{ padding:12mm 16mm; font-size:13.5pt; line-height:1.55; }}
h1 {{ font-size:20pt; margin:0 0 4mm; text-align:center; }}
h2 {{ font-size:14.5pt; margin:4mm 0 1mm; border-left:6px solid #d50000; padding-left:3mm; }}
.cols {{ display:flex; gap:10mm; }} .cols>div {{ flex:1; }}
ul,ol {{ margin:0; padding-left:7mm; }} li {{ margin:0.5mm 0; }}
.warn {{ border:2px solid #d50000; background:#fff3f3; padding:2mm 4mm; margin-top:3mm; }}
td,th {{ border:1px solid #555; padding:1mm 3mm; font-size:12pt; }} table {{ border-collapse:collapse; }}
</style></head><body>
<div class="pg map">{svg}</div>
<div class="pg txt">
<h1>政達木業二廠　縣府水利資源處現場會勘　地界標示與當天攜帶指引</h1>
<div style="text-align:center">會勘日期:115年12月10日(星期四)　案號依據:115/11/18 政木字第1151118001號函</div>
<div class="cols"><div>
<h2>一、要標哪條線</h2>
<div class="warn" style="margin:0 0 2mm"><b>現場以沿圍牆的水管線為地界</b>(老闆115/12/4現場指認):沿水管割草約50cm,木樁直接打在水管線上,每5m一支、兩端與轉折必打,樁間拉紅白警示帶,兩端掛「地界線(梅山段349地號)」牌,對應圍牆柱噴紅色箭頭+「界」。</div>
<ol>
<li><b>必標:A–B 線(長 26.0 m)</b>=349 廠地與 329 水利用地(梅花排水)交界,在廠區正門口前。版橋與介入口都在這條線外側,縣府要看的就是「設施有沒有超出、壓到哪塊地」。</li>
<li>A、B 兩點打木樁(或鋼釘)+紅色噴漆,兩點間拉線或噴一條連續線。</li>
<li>另噴標記:介入口預定位置(放流管出口)、版橋兩端。</li>
<li>後側 C、D 點(距正面 100.2 m):有既有界樁找出即可,不必另打。</li>
</ol>
<h2>二、怎麼找到 A、B 點</h2>
<ol>
<li><b>先找舊界樁</b>:建廠時多半做過鑑界,正門口兩側圍牆角、水溝邊常有水泥樁或鋼釘,先問負責人陳文政。</li>
<li>找不到 → 以 349 地籍圖謄本(羅東電謄字第156269號)比對圍牆、鄰地建物,從一側找得到的點量 <b>26.0 m</b> 定另一點。</li>
<li>手機 GPS 誤差數公尺,只能輔助,不可當界址。</li>
</ol>
</div><div>
<h2>三、當天帶的東西</h2>
<table>
<tr><th>文件</th><th>份數</th></tr>
<tr><td>委託書(公司大章+負責人章、受任人簽章)</td><td>正本 1</td></tr>
<tr><td>受任人身分證(正本備查)+影本</td><td>影本 1</td></tr>
<tr><td>本指引(圖三加註版)</td><td>3</td></tr>
<tr><td>349 地籍圖謄本、土地登記謄本</td><td>影本 1</td></tr>
<tr><td>申請書件合訂本(縣府送件同版)</td><td>1</td></tr>
<tr><td>農田水利署 115/10/28 許可函影本</td><td>1</td></tr>
<tr><td>公司大小章(現場補件可能要用印)</td><td>帶著</td></tr>
</table>
<div>工具:割草機、木樁(每5m一支,依水管長度備足)、紅白警示帶、紅色噴漆、鐵鎚、捲尺、護貝牌2張、手機拍照。</div>
<div class="warn"><b>現場說法</b>:「界線依地籍圖謄本現況指認,非地政鑑界成果;如需正式鑑界,本公司依會勘意見向羅東地政事務所申請。」<br>
不要說「這就是正確地界」。會勘紀錄看清楚再簽,有補件事項請承辦寫明期限。</div>
</div></div>
<div style="font-size:10.5pt;color:#444;margin-top:3mm">坐標為圖資推估值(圖三註記),界址以地政複丈鑑界結果為準。</div>
</div>
</body></html>'''
out = os.path.join(HERE, '現勘地界標示指引_1151210.html')
open(out, 'w', encoding='utf-8').write(html)
print(out)
