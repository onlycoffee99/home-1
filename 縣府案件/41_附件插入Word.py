# 文41 附件(委員名單及學經歷表)插入 Word:先跑 tools/qc_letter.py 產函稿,再跑本檔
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
t('附件　第4屆協調委員會推薦委員名單及學經歷表', 14, True)
rows = [
  ('一、自行推薦委員（2名，沿用續任）', None),
  ('黃建嘉', '第3屆協調委員會本公司推薦委員。\n經歷：黃騰國際行銷有限公司。\n學經歷前已於112年7月26日112北輕字第1120726號函提供在案。', ''),
  ('莊偉中', '第3屆協調委員會本公司推薦委員。\n學歷：美國波士頓大學企管碩士。\n經歷：丸莊食品工業股份有限公司副總經理；小蒼屋鰻魚飯董事。\n專長：企業經營管理、食品產業。', '02-25917306'),
  ('二、共同推薦委員（本次6名）', None),
  ('黃大緯', '學歷：政治大學經營管理碩士。\n經歷：盛貿開發工程有限公司負責人（1998年成立）；吉州實業有限公司負責人（1990年成立）；羅德聯網股份有限公司負責人（2017年成立）；江蘇綠陵百農可生物科技有限公司法人代表（2014年成立）。\n專長：企業經營管理、工程開發、科技農業。', '0933226540'),
  ('林伯倉', '學歷：加拿大皇家橡樹學院（Royal Oak College）居住空間建築設計系；國立政治大學企管系全球事業經營與科技管理研究班第23期。\n經歷：玉如意翡翠銀樓總經理；台北市珠寶產業工會副理事長。\n專長：企業經營、空間設計。', '0953530000'),
  ('紀欣萍', '學歷：法國巴黎第三大學語言與文化教育博士。\n經歷：天良製藥股份有限公司總經理。\n現任：輔仁大學法國語文學系助理教授。\n專長：企業經營管理、製藥產業、語言與文化教育。', '(02)2905-3715\n0918-592-988'),
  ('卓順風', '學歷：中正理工學院化工科（66年畢業）。\n經歷：軍中服務20年，87年自中山科學研究院退伍；包安科技股份有限公司服務15年，歷任工程管理、採購經理、業務經理、董事長特助及總經理。\n專長：工程管理、採購管理、企業經營。', '02-22301749'),
  ('陳光陸', '學歷：國立臺灣藝術大學廣播電視系學士、應用媒體研究所碩士。\n經歷：電視製作人（大學城、中視劇場、鄧麗君～君在前哨等）；76年電視金鐘獎最佳製作人；台北市青少年育樂中心執行長；台北市中正運動中心負責人；台北市志工中心執行長。\n現職：卓越互動行銷股份有限公司董事長；青春達康（武漢）商務有限公司；台灣青少年多元發展協會。\n專長：媒體傳播、行銷、場館營運管理、公益服務。', ''),
  ('楊秉軒', '學歷：淡水工商管理專科學校；國立政治大學科技班第23期；現就讀東吳大學哲學研究所碩士班。\n經歷：恆楊有限公司負責人（33年，點鈔機全球製造及進出口）。\n社團：淡專工管科學會會長；台北市新生國小導護志工、義交（23年）；桃園仁愛獅子會。\n專長：企業經營、國際貿易、公益服務。', '0928852690'),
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
