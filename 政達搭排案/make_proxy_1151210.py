#!/usr/bin/env python3
# 政達二廠 縣府水利事業建造物申請案 承辦委託書(全案代辦;115/12/10 會勘當天補件)
# 格式沿用農業部農田水利署「附件2、委託書範本」(1120801版,9/12 政達搭排已用過),受文改宜蘭縣政府
# 用法: python3 make_proxy_1151210.py [受託人身分證字號]  → 20_申請案委託書_政達二廠_1151210.docx
# 身分證字號不進 repo:不帶參數時留空格手寫;帶參數輸出到 scratchpad 給老闆印
import sys, docx
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

PID = sys.argv[1] if len(sys.argv) > 1 else '＿＿＿＿＿＿＿＿＿＿'
OUT = sys.argv[2] if len(sys.argv) > 2 else '20_申請案委託書_政達二廠_1151210.docx'
d = docx.Document()
sec = d.sections[0]
sec.page_height, sec.page_width = Cm(29.7), Cm(21.0)
sec.top_margin = sec.bottom_margin = Cm(2.0)
sec.left_margin = sec.right_margin = Cm(2.5)
st = d.styles['Normal']
st.font.name = '標楷體'; st.font.size = Pt(14)
st.element.rPr.rFonts.set(qn('w:eastAsia'), '標楷體')

def para(text='', size=14, bold=False, align=None, space=6, first=None, ls=1.5):
    p = d.add_paragraph()
    if align is not None: p.alignment = align
    pf = p.paragraph_format; pf.space_after = Pt(space); pf.line_spacing = ls
    if first is not None: pf.first_line_indent = Cm(first)
    r = p.add_run(text); r.font.size = Pt(size); r.bold = bold
    r.font.name = '標楷體'; r._r.rPr.rFonts.set(qn('w:eastAsia'), '標楷體')
    return p

para('委　託　書', 26, True, WD_ALIGN_PARAGRAPH.CENTER, space=16)
para('委託人政達木業有限公司申請「水利事業(跨越水道)建造物許可」(政達木業有限公司二廠既設版橋及生活污水搭排梅花排水申請案,本公司115年11月18日政木字第1151118001號函),因 政達木業有限公司 無法親自辦理,特委託 鄭玉屏 全權代表委託人辦理本申請案,包括申請送件、補正補件、出席現場會勘並簽認紀錄、繳納規費、領取許可文件及其他相關事宜,如有文件不實願負法律責任。', first=0.99, ls=1.7)
para('此致', space=2)
para('宜蘭縣政府', 16, space=20, first=0.99)
L = [
 '委 託 人:政達木業有限公司　　　　　　　(簽章)',
 '營業人統一編號:89497279',
 '代表人/負責人:陳文政　　　　　　　　　(簽章)',
 '聯 絡 地 址:269宜蘭縣冬山鄉得安村梅林路571-1號',
 '聯 絡 電 話:(03)958-5175',
 '',
 '受 委 託 人:鄭玉屏　　　　　　　　　　(簽章)',
 f'國民身分證統一編號:{PID}',
 '聯 絡 地 址:宜蘭縣礁溪鄉公園路16-1號',
 '聯 絡 電 話:0975-328-779',
]
for t in L: para(t, space=2, ls=1.3)
para('', space=10)
para('中　華　民　國　115　年　12　月　10　日', 15, align=WD_ALIGN_PARAGRAPH.DISTRIBUTE, space=14)
para('請黏貼(或檢附)國民身分證影本,並加蓋受委託人印章及「與正本相符」字樣。', 12)
d.save(OUT); print(OUT)
