#!/usr/bin/env python3
# 政達二廠 縣府水利資源處現場會勘 委託書(115/12/10)
# 用法: python3 make_proxy_1151210.py  → 20_現勘委託書_政達二廠_1151210.docx
import docx
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

OUT = '20_現勘委託書_政達二廠_1151210.docx'
d = docx.Document()
sec = d.sections[0]
sec.page_height, sec.page_width = Cm(29.7), Cm(21.0)
sec.top_margin = sec.bottom_margin = Cm(1.8)
sec.left_margin = sec.right_margin = Cm(2.5)

st = d.styles['Normal']
st.font.name = '標楷體'; st.font.size = Pt(14)
st.element.rPr.rFonts.set(qn('w:eastAsia'), '標楷體')

def para(text='', size=14, bold=False, align=None, indent=None, space=6, first=None):
    p = d.add_paragraph()
    if align: p.alignment = align
    pf = p.paragraph_format
    pf.space_after = Pt(space); pf.line_spacing = 1.2
    if indent is not None: pf.left_indent = Cm(indent)
    if first is not None: pf.first_line_indent = Cm(first)
    r = p.add_run(text); r.font.size = Pt(size); r.bold = bold
    r.font.name = '標楷體'; r._r.rPr.rFonts.set(qn('w:eastAsia'), '標楷體')
    return p

para('委　託　書', 26, True, WD_ALIGN_PARAGRAPH.CENTER, space=10)

para('立委託書人(委任人)政達木業有限公司,茲委託受任人鄭玉屏,代表本公司辦理下列事項:', first=0)
items = [
    '一、出席宜蘭縣政府水利資源處於中華民國115年12月10日(星期四)辦理之「政達木業有限公司二廠既設版橋及生活污水搭排梅花排水申請案」現場會勘,現場指認地界與設施位置、說明案情,並於會勘紀錄簽名。',
    '二、依會勘意見辦理補正、補件、文件遞送及領取等相關事宜。',
]
for t in items:
    para(t, indent=0.99, first=-0.99)
para('案件依據:本公司115年11月18日政木字第1151118001號函申請水利事業(跨越水道)建造物許可。', indent=0.0)
para('委託期間:自中華民國115年12月10日起至本案核准或結案之日止。', space=12)
para('受任人於委託範圍內所為之行為,本公司均予承認並負其責任。', space=18)
para('此　致', space=4)
para('宜蘭縣政府', 16, space=12, indent=0.99)

rows = [
    ('委任人', '政達木業有限公司　　(用印公司大章)'),
    ('統一編號', '89497279'),
    ('負責人', '陳文政　　(用印負責人章)'),
    ('地　址', '宜蘭縣冬山鄉得安村梅林路571-1號'),
    ('電　話', '(03)958-5175'),
    ('受任人', '鄭玉屏　　(簽名或蓋章)'),
    ('身分證字號', '＿＿＿＿＿＿＿＿＿＿(親筆填寫)'),
    ('手　機', '0975-328-779'),
]
t = d.add_table(rows=len(rows), cols=2)
t.autofit = False
t.columns[0].width = Cm(4.2); t.columns[1].width = Cm(11.8)
for i, (k, v) in enumerate(rows):
    for j, txt in enumerate((k + ('：' if k else ''), v)):
        c = t.cell(i, j); c.text = ''
        r = c.paragraphs[0].add_run(txt); r.font.size = Pt(14)
        r.font.name = '標楷體'; r._r.rPr.rFonts.set(qn('w:eastAsia'), '標楷體')
for row in t.rows:
    for c in row.cells: c.paragraphs[0].paragraph_format.space_after = Pt(2)
    row.cells[0].width = Cm(4.2); row.cells[1].width = Cm(11.8)

para('附件:受任人國民身分證正反面影本1份。', 12)
para('中　華　民　國　115　年　12　月　10　日', 15, align=WD_ALIGN_PARAGRAPH.DISTRIBUTE, space=0)
d.save(OUT)
print(OUT)
