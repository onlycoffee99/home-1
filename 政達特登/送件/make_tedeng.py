#!/usr/bin/env python3
# 政達二廠 特定工廠登記送件書件(115/12/15 老闆要求先製作)
# 02 申請書(依經濟部「特定工廠登記申請書」1090320 版欄位)、03 應檢附文件檢核表、04 委託書、05 切結書
# 資料來源:縣府 113/11/22 府旅商字第1130980315號核定函說明二(四)工廠現況描述
# 用法:在本資料夾執行 python3 make_tedeng.py [受託人身分證字號]  (身分證字號不進 repo)
import sys, docx
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

PID = sys.argv[1] if len(sys.argv) > 1 else '＿＿＿＿＿＿＿＿＿＿'
KAI = '標楷體'


def new_doc(margin=2.0):
    d = docx.Document()
    s = d.sections[0]
    s.page_height, s.page_width = Cm(29.7), Cm(21.0)
    s.top_margin = s.bottom_margin = Cm(margin)
    s.left_margin = s.right_margin = Cm(margin)
    st = d.styles['Normal']
    st.font.name = KAI; st.font.size = Pt(12)
    st.element.rPr.rFonts.set(qn('w:eastAsia'), KAI)
    return d


def run(p, text, size=12, bold=False):
    r = p.add_run(text); r.font.size = Pt(size); r.bold = bold
    r.font.name = KAI; r._r.rPr.rFonts.set(qn('w:eastAsia'), KAI)
    return r


def para(d, text='', size=12, bold=False, align=None, space=4, first=None, ls=1.3):
    p = d.add_paragraph()
    if align is not None: p.alignment = align
    pf = p.paragraph_format; pf.space_after = Pt(space); pf.line_spacing = ls
    if first is not None: pf.first_line_indent = Cm(first)
    run(p, text, size, bold)
    return p


def cell(c, text, size=11, bold=False, align=WD_ALIGN_PARAGRAPH.LEFT):
    c.text = ''
    lines = text.split('\n')
    for i, t in enumerate(lines):
        p = c.paragraphs[0] if i == 0 else c.add_paragraph()
        p.alignment = align
        p.paragraph_format.space_after = Pt(0)
        run(p, t, size, bold)
    tcPr = c._tc.get_or_add_tcPr()
    v = OxmlElement('w:vAlign'); v.set(qn('w:val'), 'center'); tcPr.append(v)


def widths(t, ws):
    t.autofit = False
    tblPr = t._tbl.tblPr
    lay = OxmlElement('w:tblLayout'); lay.set(qn('w:type'), 'fixed'); tblPr.append(lay)
    for gc, w in zip(t._tbl.tblGrid.findall(qn('w:gridCol')), ws):
        gc.set(qn('w:w'), str(int(w * 567)))
    for row in t.rows:
        for i, w in enumerate(ws):
            if i < len(row.cells):
                row.cells[i].width = Cm(w)


C = WD_ALIGN_PARAGRAPH.CENTER

# ---------- 02 特定工廠登記申請書 ----------
d = new_doc(1.6)
para(d, '特　定　工　廠　登　記　申　請　書', 18, True, C, 6)
para(d, '受文者:宜蘭縣政府　　　　　　　　　　　　申請日期:115年12月16日', 12, space=4)
t = d.add_table(rows=0, cols=4); t.style = 'Table Grid'; t.alignment = WD_TABLE_ALIGNMENT.CENTER
rows = [
    ('廠　　名', '政達木業有限公司二廠', '電　　話\nE-mail', '(03)958-5175\nonlycoffee99@gmail.com(受託人)'),
    ('公司或商業\n統一編號', '89497279', '組織型態', '□獨資　□合夥　■公司\n□其他:'),
    ('工廠負責人\n姓名', '陳文政', '身分證\n統一編號', 'G120582948'),
    ('是否為有\n行為能力人', '■是　□否', '手　　機', '0932-164882'),
    ('負責人\n住所或居所', '宜蘭縣冬山鄉梅林路571之1號', None, None),
    ('設廠地點\n廠址', '宜蘭縣冬山鄉得安村梅林路571-1號', None, None),
    ('設廠地點\n地號', '宜蘭縣冬山鄉梅山段349地號', '使用分區\n編定用地別', '特定農業區\n農牧用地'),
    ('廠地面積', '2,602.16 ㎡', '廠房面積', '1,322.14 ㎡'),
    ('建築物面積', '643.73 ㎡', '廠房及建築物\n面積合計', '1,965.87 ㎡'),
    ('工廠用水量\n(含工業用水及\n民生用水)', '2.25 立方公尺/日', '自來水單號碼\n(註1)', '8B-11012934-9\n(用水地址梅林路571號;\n112/6/30過戶為陳文政)'),
    ('使用電力容量、\n熱能', '336 馬力\n0 瓩', '合　　計', '約 250.66 瓩\n(336馬力×0.746)'),
    ('產業類別', '2碼_中類:14 木竹製品製造業\n3碼_小類:140 木竹製品製造業\n4碼_細類:1403 建築用木製品製造業', '主要產品\n(註2)', '1403 建築用木製品(木門)'),
]
for a, b, c_, e in rows:
    r = t.add_row().cells
    cell(r[0], a, bold=True, align=C)
    if c_ is None:
        m = r[1].merge(r[3]); cell(m, b)
    else:
        cell(r[1], b); cell(r[2], c_, bold=True, align=C); cell(r[3], e)
widths(t, [3.2, 6.0, 3.0, 5.6])
para(d, '', space=2)
para(d, '申請人(工廠及負責人印章):', 13, True, space=2)
para(d, '　　工廠:政達木業有限公司二廠　　　　　　(蓋公司大章)', 13, space=2)
para(d, '　　負責人:陳文政　　　　　　　　　　　　(蓋負責人章)', 13, space=8)
para(d, '請依產品用途勾選(產業類別屬08、17、18、19者):本廠產業類別為14,免勾選。', 10.5, space=2)
para(d, '註:1.工廠用水中有使用自來水者,應填載自來水單號碼。2.產品屬「食品添加物」、「食品添加物上游化工原料」者,依應檢附書件說明欄所載方式填寫。', 10.5, space=2)
para(d, '※欄位依經濟部「特定工廠登記申請書」(1090320版);工廠現況依宜蘭縣政府113年11月22日府旅商字第1130980315號核定函說明二(四)。送件前請向縣府工商科確認最新版格式。', 10, space=0)
d.save('02_特定工廠登記申請書_政達二廠.docx')

# ---------- 03 應檢附文件檢核表 ----------
d = new_doc(1.8)
para(d, '政達木業有限公司二廠　特定工廠登記應檢附文件檢核表(附件目錄)', 15, True, C, 6)
para(d, '依據:特定工廠登記辦法第15條第1項第1款至第9款(115年5月18日修正);宜蘭縣政府113年11月22日府旅商字第1130980315號核定函說明三、五、七', 10.5, space=6)
t = d.add_table(rows=1, cols=5); t.style = 'Table Grid'
for i, h in enumerate(['附件', '文件名稱', '依據', '本廠情形', '檢附']):
    cell(t.rows[0].cells[i], h, 11, True, C)
items = [
    ('1', '特定工廠登記申請書', '辦法§15第1項本文', '如附(02)', '■'),
    ('2', '§15①環保主管機關核准或許可證明文件', '辦法§15第1項第1款', '核定函說明五(四)1~7:非固定污染源、非指定公告事業(免清理計畫)、非水污法事業;產製過程無須用水 → 非屬環保法令管制之事業,免附', '免'),
    ('3', '§15②消防主管機關審查查驗核准或證明文件', '辦法§15第1項第2款;核定函說明三(二)', '宜蘭縣政府消防局115/12/4宜消預字第1150018523號函(消防安全設備查驗符合規定)影本;另附非公共危險物品切結書(06)', '■'),
    ('4', '§15③合法水源相關證明文件', '辦法§15第1項第3款', '自來水水號8B-11012934-9:台水繳費憑證影本、台水112/6/30變更用水人名義(過戶)證明影本', '■'),
    ('5', '§15④廢污水排放許可或同意文件', '辦法§15第1項第4款;核定函說明三(三)', '(1)農田水利署115/10/28農水宜字第1158104356號許可函影本(329地號土地使用)■\n(2)縣府搭排許可:115/12/10會勘、已繳審查費及保證金,許可函取得後補送□\n(參考)既設版橋:縣府111/11/18府水行字第1110167187號、農水署111/12/6農水宜字第1116125458號許可', '□'),
    ('6', '§15⑤水土保持完工證明文件', '辦法§15第1項第5款', '非屬山坡地範圍(核定函未列水保改善事項) → 免附', '免'),
    ('7', '§15⑥建築物結構安全證明書或鑑定報告書', '辦法§15第1項第6款;核定函說明三(一)', '已達供公眾使用建築物標準;委託技師辦理中,取得後補送', '□'),
    ('8', '§15⑦設廠標準相關說明', '辦法§15第1項第7款', '木竹製品製造業(1403)非屬工廠管理輔導法第15條第5款有設廠標準之工廠 → 免附', '免'),
    ('9', '§15⑧特定產品許可文件', '辦法§15第1項第8款', '建築用木製品(木門)非屬同法第15條第6款產品 → 免附', '免'),
    ('10', '§15⑨核定工廠改善計畫函及展延函影本', '辦法§15第1項第9款', '113/11/22府旅商字第1130980315號、115/8/28府旅商字第1150152621號', '■'),
    ('11', '§15⑨納管輔導金繳款收據影本(歷年)', '辦法§15第1項第9款;核定函說明五(二)', '檢附歷年繳款收據影本', '■'),
    ('12', '§15⑨切結書(無105/5/20以後新增建物)', '辦法§15第1項第9款;核定函說明七', '如附(05)', '■'),
    ('13', '§15⑨公司登記證明文件、土地登記謄本及地籍圖謄本(梅山段349,115/11/14)', '辦法§15第1項第9款(主管機關指定)', '影本', '■'),
    ('14', '委託書(含受託人身分證影本)', '代理申請', '如附(04)', '■'),
]
for row in items:
    r = t.add_row().cells
    for i, v in enumerate(row):
        cell(r[i], v, 9.5, align=C if i in (0, 4) else WD_ALIGN_PARAGRAPH.LEFT)
widths(t, [0.9, 4.6, 3.4, 7.6, 1.0])
para(d, '', space=2)
para(d, '■已附　□待補(取得後補入)　免:經核定函或法規認定免附。審查及登記費、當年營運管理金依縣府審查完成通知繳納。', 10.5, space=0)
d.save('03_應檢附文件檢核表_政達二廠.docx')

# ---------- 04 委託書 ----------
d = new_doc(2.3)
d.styles['Normal'].font.size = Pt(14)
para(d, '委　託　書', 26, True, C, 16)
para(d, '委託人政達木業有限公司二廠(宜蘭縣冬山鄉梅山段349地號)申請「特定工廠登記」,因 政達木業有限公司 無法親自辦理,特委託 鄭玉屏 全權代表委託人辦理本申請案,包括申請送件、補正補件、出席聯合審查及現場會勘並簽認紀錄、繳納審查及登記費與營運管理金、領取特定工廠登記核准文件及其他相關事宜,如有文件不實願負法律責任。', 14, first=0.99, ls=1.7, space=8)
para(d, '此致', 14, space=2)
para(d, '宜蘭縣政府', 16, space=18, first=0.99)
for s in ['委 託 人:政達木業有限公司　　　　　　　(簽章)', '營業人統一編號:89497279',
          '代表人/負責人:陳文政　　　　　　　　　(簽章)', '聯 絡 地 址:269宜蘭縣冬山鄉得安村梅林路571-1號',
          '聯 絡 電 話:(03)958-5175', '',
          '受 委 託 人:鄭玉屏　　　　　　　　　　(簽章)', f'國民身分證統一編號:{PID}',
          '聯 絡 地 址:宜蘭縣礁溪鄉公園路16-1號', '聯 絡 電 話:0975-328-779']:
    para(d, s, 14, space=2, ls=1.3)
para(d, '', space=10)
para(d, '中　華　民　國　一一五　年　十二　月　十六　日', 15, align=WD_ALIGN_PARAGRAPH.DISTRIBUTE, space=14)
para(d, '請黏貼(或檢附)國民身分證影本,並加蓋受委託人印章及「與正本相符」字樣。', 12)
d.save('04_委託書_特定工廠登記_政達二廠.docx')

# ---------- 05 切結書 ----------
d = new_doc(2.3)
para(d, '切　結　書', 26, True, C, 16)
para(d, '立切結書人政達木業有限公司(負責人陳文政),為申請政達木業有限公司二廠(宜蘭縣冬山鄉得安村梅林路571-1號,梅山段349地號)特定工廠登記,依宜蘭縣政府113年11月22日府旅商字第1130980315號函說明七,切結如下:', 14, first=0.99, ls=1.7, space=6)
for s in ['一、本廠特定工廠登記廠地範圍內,無105年5月20日以後新增且超過105年5月19日以前建物投影面積之建物。',
          '二、本廠現況(廠地面積2,602.16平方公尺、廠房面積1,322.14平方公尺、建築物面積643.73平方公尺、使用電力容量336馬力、用水量每日2.25立方公尺、主要產品建築用木製品)與核定之工廠改善計畫相符。',
          '三、本廠產製過程無須用水,無事業廢水產生及排放,僅員工生活污水(核定函說明五(四)7)。',
          '如有不實,願負一切法律責任,並同意貴府依法撤銷或廢止特定工廠登記。']:
    para(d, s, 14, ls=1.6, space=4)
para(d, '此致', 14, space=2)
para(d, '宜蘭縣政府', 16, space=18, first=0.99)
for s in ['立切結書人:政達木業有限公司二廠　　　　(蓋公司大小章)', '負 責 人:陳文政　　　　　　　　　　　(簽章)',
          '統一編號:89497279', '地　　址:269宜蘭縣冬山鄉得安村梅林路571-1號']:
    para(d, s, 14, space=2, ls=1.3)
para(d, '', space=10)
para(d, '中　華　民　國　一一五　年　十二　月　十六　日', 15, align=WD_ALIGN_PARAGRAPH.DISTRIBUTE, space=0)
d.save('05_切結書_無新增建物_政達二廠.docx')

# ---------- 06 切結書(公共危險物品/地下水管制區) ----------
d = new_doc(2.3)
para(d, '切　結　書', 26, True, C, 16)
para(d, '本公司座落宜蘭縣冬山鄉得安村梅林路571-1號(梅山段349地號)工廠,廠名:政達木業有限公司二廠,因申請■新設□變更(特定工廠登記證)登記,切結下列事項:', 14, first=0.99, ls=1.7, space=6)
for s in ['一、本廠製造、加工或使用之產品:',
          '　　□有屬消防法規定之公共危險物品或可燃性高壓氣體如附表所列之任何項目。',
          '　　■非屬消防法規定之公共危險物品或可燃性高壓氣體如附表所列之任何項目。',
          '二、本廠',
          '　　□座落於經濟部公告地下水管制區第一級管制區。',
          '　　■非座落於經濟部公告地下水管制區第一級管制區。',
          '三、以上如有不實,願負一切法律責任。']:
    para(d, s, 14, ls=1.5, space=2)
para(d, '此致', 14, space=2)
para(d, '宜蘭縣政府', 16, space=18, first=0.99)
for s in ['申請工廠廠名:政達木業有限公司二廠', '公 司 名 稱:政達木業有限公司　　　　(蓋公司章)',
          '公司負責人:陳文政　　　　　　　　　(蓋負責人章)', '公 司 地 址:宜蘭縣冬山鄉得安村梅林路571號',
          '聯 絡 人:鄭玉屏(受託人)　聯絡電話:0975-328-779']:
    para(d, s, 14, space=2, ls=1.3)
para(d, '', space=10)
para(d, '中　華　民　國　一一五　年　十二　月　十六　日', 15, align=WD_ALIGN_PARAGRAPH.DISTRIBUTE, space=8)
para(d, '附註:依工廠設立許可或核准登記附加負擔辦法第5條、工廠管理輔導法第21條、第22條規定辦理。格式參照本公司111年3月10日原切結書。', 10.5, space=0)
d.save('06_切結書_公共危險物品及地下水_政達二廠.docx')
print('ok')
