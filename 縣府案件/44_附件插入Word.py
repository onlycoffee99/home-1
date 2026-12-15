# 文44 附件(補送共同推薦委員名單)插入 Word:先跑 tools/qc_letter.py 產函稿,再跑本檔
import sys
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_BREAK
from docx.oxml.ns import qn
p = sys.argv[1]
d = Document(p)
def kai(r, sz, b=False):
    r.font.size = Pt(sz); r.font.bold = b; r.font.name = '標楷體'
    r._element.get_or_add_rPr().get_or_add_rFonts().set(qn('w:eastAsia'), '標楷體')
def t(s, sz, b=False):
    kai(d.add_paragraph().add_run(s), sz, b)
d.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
t('附件　第4屆協調委員會共同推薦委員補送名單及學經歷表', 14, True)
rows = [
  ('共同推薦委員（本次補送2名）', None),
  ('周青麟', '學歷：國立政治大學企業家班第26屆；國立政治大學EMBA（99級）。\n現任：至寶光電股份有限公司創辦人；狼窩創業加速器董事長；狼窩網紅國際行銷董事長；國立宜蘭大學管理學院EMBA副教授；國立政治大學企家班校友會會長；MISA中華經營智慧分享協會共同創辦人院士。\n經歷：國家磐石獎、小巨人獎、青創楷模評審委員；經濟部國貿局補助業者開發國際市場計畫評審；經濟部中企署領袖班講師；經濟部中小企業處SBIR教練；全國創新創業總會創業投資委員會委員。\n專長：企業經營管理、創業投資、產業評審。', '0933-128-498'),
  ('顏志杰', '學歷：美國波士頓大學企業管理與資訊科學雙學士；國立臺灣大學、上海復旦大學EMBA國際金融組。\n現任：元家企業股份有限公司執行長（103年起）。\n經歷：主導公司組織轉型與治理升級，導入ERP強化食安與效期管理；歷任採購、業務、宅配、航務、總經理室特助、會計與行政等職務。\n專長：企業經營管理、食品通路、資訊管理。', '0928-808-970'),
]
tb = d.add_table(rows=1, cols=3); tb.style = 'Table Grid'
for c, h in zip(tb.rows[0].cells, ('姓名', '學經歷及專長', '聯絡電話')):
    kai(c.paragraphs[0].add_run(h), 12, True)
for r in rows:
    cells = tb.add_row().cells
    if r[1] is None:
        m = cells[0].merge(cells[1]).merge(cells[2]); kai(m.paragraphs[0].add_run(r[0]), 12, True); continue
    for c, v in zip(cells, r):
        lines = v.split('\n'); kai(c.paragraphs[0].add_run(lines[0]), 12)
        for ln in lines[1:]: kai(c.add_paragraph().add_run(ln), 12)
tb.autofit = False
for col, w in zip(tb.columns, (Cm(2.3), Cm(11.2), Cm(3))): col.width = w
for row in tb.rows:
    for c, w in zip(row.cells, (Cm(2.3), Cm(11.2), Cm(3))): c.width = w
d.save(p)
