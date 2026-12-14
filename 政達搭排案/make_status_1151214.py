#!/usr/bin/env python3
# 24 現況說明書(115/12/10 會勘後補件:本案無新設施工,僅現況說明)
import docx
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
OUT = '24_現況說明書_政達二廠_1151214.docx'
d = docx.Document(); s = d.sections[0]
s.page_height, s.page_width = Cm(29.7), Cm(21.0)
s.top_margin = s.bottom_margin = Cm(2.0); s.left_margin = s.right_margin = Cm(2.3)
st = d.styles['Normal']; st.font.name = '標楷體'; st.font.size = Pt(13)
st.element.rPr.rFonts.set(qn('w:eastAsia'), '標楷體')
def P(t, size=13, bold=False, align=None, ind=0.0, hang=0.0, sp=4):
    p = d.add_paragraph(); pf = p.paragraph_format
    if align is not None: p.alignment = align
    pf.left_indent = Cm(ind); pf.first_line_indent = Cm(-hang); pf.space_after = Pt(sp); pf.line_spacing = 1.4
    r = p.add_run(t); r.font.size = Pt(size); r.bold = bold
    r.font.name = '標楷體'; r._r.rPr.rFonts.set(qn('w:eastAsia'), '標楷體'); return p
P('政達木業有限公司二廠', 16, True, WD_ALIGN_PARAGRAPH.CENTER, sp=0)
P('既設版橋及生活污水放流管搭排梅花排水　現況說明書', 16, True, WD_ALIGN_PARAGRAPH.CENTER, sp=12)
L1, L2 = 0.9, 1.8
P('一、案由:本公司115年11月18日政木字第1151118001號函申請水利事業(跨越水道)建造物許可,經　貴府115年12月10日現場會勘,依會勘意見補充現況說明、地界標示圖及放流管管徑。', ind=L1, hang=L1)
P('二、本案無新設施工:版橋及放流管均已施設完成,本申請係依現況補辦許可,核准後不另施工;原送件「施工計畫書」所載施工內容不再適用,以本現況說明書為準。如　貴府要求改善,本公司依審查意見另案函報辦理。', ind=L1, hang=L1)
P('三、既設設施現況:', ind=L1, hang=L1)
P('(一)既設版橋:位於廠區正門口,跨越梅花排水,鋼筋混凝土版,長4.9公尺(跨越渠道方向)、寬7.6公尺,面積約37.24平方公尺,渠內無橋墩,供廠區出入通行(現場照片一、二);版橋部分位於同段328地號(宜30線)範圍(依　貴府115年12月4日府水行字第1150216351號會勘通知單說明五)。', ind=L2, hang=L1)
P('(二)既設放流管:管徑30公分(現地實測,現場照片三),沿水利用地(梅山段329地號)與縣府道路(梅山段328地號,宜30線)之交界佈設,至梅花排水介入口排放;通過水利用地(梅山段329地號)長度約3.83公尺,占用面積約1.15平方公尺。', ind=L2, hang=L1)
P('(三)污水處理:二廠生活污水經廠內既有化糞池處理後,由上開放流管排放;日最大排放量2.25立方公尺,年排放量821.25立方公尺(年365日)。', ind=L2, hang=L1)
P('四、地界:水利用地(梅山段329地號)與縣府道路(梅山段328地號,宜30線)之地界,即上開既設放流管線位置,詳圖八地界標示圖及現場照片。地界係依現地水管線於會勘時指認,非地政鑑界成果;如　貴府需正式鑑界,本公司依意見向羅東地政事務所申請。', ind=L1, hang=L1)
P('五、維護管理:本公司負責定期清理化糞池及放流管口,不妨礙渠道通水;設施如有損壞或影響河防安全,由本公司負責修復;許可期間屆滿或經廢止時,依規定辦理拆除並回復原狀。', ind=L1, hang=L1)
P('附件:圖八　地界標示圖、現場照片三幀。', ind=L1, hang=L1, sp=14)
P('申請人:政達木業有限公司　負責人:陳文政', 13, align=WD_ALIGN_PARAGRAPH.RIGHT, sp=2)
P('中　華　民　國　115　年　12　月　　日', 13, align=WD_ALIGN_PARAGRAPH.DISTRIBUTE)
# 照片頁
photos = [('圖說/現勘照片/1151214_版橋與梅花排水_遠.jpg', '照片一　梅花排水與既設版橋(遠景)', 9.5),
          ('圖說/現勘照片/1151214_版橋與梅花排水_近.jpg', '照片二　既設版橋與渠道(近景)', 7.0),
          ('圖說/現勘照片/1151214_放流管口量測_管徑30cm.jpg', '照片三　既設放流管口量測(管徑30公分)', 7.0)]
d.paragraphs[-1].add_run().add_break(WD_BREAK.PAGE)
P('現場照片', 16, True, WD_ALIGN_PARAGRAPH.CENTER, sp=8)
for i, (f, cap, h) in enumerate(photos):
    if i == 1:
        d.paragraphs[-1].add_run().add_break(WD_BREAK.PAGE)
    p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(f, height=Cm(h if i else 17))
    P(cap, 12, True, WD_ALIGN_PARAGRAPH.CENTER, sp=10)
d.save(OUT); print(OUT)
