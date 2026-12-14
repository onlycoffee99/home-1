# 填 115 年 SBIR 附件B(Phase 1 簡報格式)— 鑫和洋行 咖啡風味指紋計畫
import copy, sys
from pptx import Presentation
from pptx.util import Pt, Emu
from pptx.dml.color import RGBColor
from pptx.oxml.ns import qn
from lxml import etree

SRC, OUT = sys.argv[1], sys.argv[2]
prs = Presentation(SRC)
S = list(prs.slides)
RED = RGBColor(0xC0, 0x00, 0x00)


def font(run, size, bold=False, color=None):
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.name = 'Times New Roman'
    rPr = run._r.get_or_add_rPr()
    for tag in ('a:ea',):
        e = rPr.find(qn(tag))
        if e is None:
            e = etree.SubElement(rPr, qn(tag))
        e.set('typeface', '標楷體')
    if color is not None:
        run.font.color.rgb = color


def set_tf(tf, items, size=12):
    """items: str 或 (text, level, bold);【】內文字標紅提醒待填"""
    tf.word_wrap = True
    for p in list(tf.paragraphs)[1:]:
        p._p.getparent().remove(p._p)
    first = True
    for it in items:
        if isinstance(it, str):
            it = (it, 0, False)
        text, lvl, bold = it
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        for r in list(p.runs):
            r._r.getparent().remove(r._r)
        p.level = lvl
        sz = size + 1 if bold and lvl == 0 else size - (1 if lvl else 0)
        # 待填【】標紅
        parts, buf, inside = [], '', False
        for ch in text:
            if ch == '【':
                if buf: parts.append((buf, False))
                buf, inside = ch, True
            elif ch == '】' and inside:
                parts.append((buf + ch, True)); buf, inside = '', False
            else:
                buf += ch
        if buf: parts.append((buf, False))
        for t, red in parts:
            r = p.add_run(); r.text = t
            font(r, sz, bold, RED if red else None)


def cell(c, text, size=9, bold=False, center=False):
    tf = c.text_frame
    for p in list(tf.paragraphs)[1:]:
        p._p.getparent().remove(p._p)
    lines = str(text).split('\n')
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        for r in list(p.runs):
            r._r.getparent().remove(r._r)
        from pptx.enum.text import PP_ALIGN
        p.alignment = PP_ALIGN.CENTER if center else PP_ALIGN.LEFT
        r = p.add_run(); r.text = line
        font(r, size, bold, RED if '【' in line else None)
    c.margin_left = c.margin_right = Emu(36000)
    c.margin_top = c.margin_bottom = Emu(18000)


def shrink(tb, size, h):
    for row in tb.rows:
        row.height = Emu(h)
        for c in row.cells:
            c.margin_top = c.margin_bottom = Emu(10000)
            for p in c.text_frame.paragraphs:
                for r in p.runs:
                    if r.font.size is None or r.font.size > Pt(size):
                        font(r, size, bool(r.font.bold))


def rm(shape):
    shape._element.getparent().remove(shape._element)


def find(slide, name):
    for sh in slide.shapes:
        if sh.name == name:
            return sh
    raise KeyError(name)


def remind(slide):  # 刪掉範本的「提醒」框
    for sh in list(slide.shapes):
        if sh.has_text_frame and sh.text_frame.text.strip().startswith('提醒'):
            rm(sh)


def add_rows(table, n, src_idx):
    tbl = table._tbl
    src = tbl.tr_lst[src_idx]
    for _ in range(n):
        src.addnext(copy.deepcopy(src))


def body(slide):
    for sh in slide.placeholders:
        if sh.placeholder_format.idx == 1:
            return sh
    for sh in slide.shapes:
        if sh.name.startswith('文字版面配置區'):
            return sh


def textbox(slide, x, y, w, h, items, size=11):
    tb = slide.shapes.add_textbox(Emu(x), Emu(y), Emu(w), Emu(h))
    set_tf(tb.text_frame, items, size)
    return tb


def new_slide_after(ref, title):
    """在 ref 後面加一頁(同版面),標題沿用章節名+(續)"""
    s = prs.slides.add_slide(ref.slide_layout)
    lst = prs.slides._sldIdLst
    ids = list(lst)
    new = ids[-1]
    lst.remove(new)
    ref_idx = [i for i, sl in enumerate(prs.slides) if sl == ref][0]
    lst.insert(ref_idx + 1, new)
    s.shapes.title.text = title
    for r in s.shapes.title.text_frame.paragraphs[0].runs:
        font(r, 40, True)
    # 頁碼框照抄
    pn = find(ref, '投影片編號版面配置區 3')
    s.shapes._spTree.append(copy.deepcopy(pn._element))
    return s


W = 12192000
CONT_X, CONT_W = 609603, 10972800

# ---------- 1 封面 ----------
sub = find(S[0], '副標題 2')
set_tf(sub.text_frame, [
    ('精品咖啡風味指紋建置與智能化烘焙製程參數優化技術開發計畫', 0, True),
    '',
    '【116】年【3】月1日至【116】年【8】月【31】日（計6個月）',
    '',
    '鑫和洋行',
    '',
    '報告人：鄭玉屏（計畫主持人）',
], 20)

remind(S[1])
# ---------- 3 公司概況 ----------
s = S[2]; remind(s)
b = body(s)
b.left, b.top, b.width, b.height = Emu(700000), Emu(1200000), Emu(10800000), Emu(1000000)
set_tf(b.text_frame, [
    ('公司簡述', 0, True),
    ('鑫和洋行（統編72941298，107年成立，獨資商業登記，台中市中區）以咖啡豆選品、烘焙及咖啡館經營為本業；經營「時間到咖啡館」礁溪溫泉公園店（觀光客，112年起）與台中館（社區，115年9月開幕），自有咖啡品牌「舞荳」（商標註冊02507640）。以自有600 g熱風式全自動烘豆機自烘，供應兩店、30公斤級批發與少量客製代工；投保員工4人。', 1, False),
], 12)
t = find(s, '表格 5'); t.top = Emu(2150000); tb = t.table
cell(tb.cell(0, 1), '民國 112 年', 9, True, True); cell(tb.cell(0, 4), '民國 113 年', 9, True, True); cell(tb.cell(0, 7), '民國 114 年', 9, True, True)
rows = [
    ['咖啡飲品及餐點(門市)', '—', '【】', '<0.1%', '—', '【】', '<0.1%', '—', '【】', '<0.1%'],
]
cell(tb.cell(2, 0), '門市飲品、餐點及咖啡豆零售\n(公園一館)\n咖啡豆批發、掛耳包及代工\n(總機構)', 8)
for j, v in enumerate(['—', '664\n\n1,661', '免填', '—', '1,579\n\n2,034', '免填', '—', '2,279\n\n1,279', '免填'], 1):
    cell(tb.cell(2, j), v, 8, center=True)
for j, v in ((2, '2,325'), (5, '3,612'), (8, '3,559')):
    cell(tb.cell(3, j), v, 8, center=True)
cell(tb.cell(4, 1), '2,325', 8, center=True); cell(tb.cell(4, 4), '3,612', 8, center=True); cell(tb.cell(4, 7), '3,559', 8, center=True)
for j in (1, 4, 7):
    cell(tb.cell(5, j), '0', 8, center=True); cell(tb.cell(6, j), '0%', 8, center=True)
cell(tb.cell(7, 1), '總機構(72941298)開立批發、掛耳包與代工發票，分支機構公園一館(92629289，112年5月開業)開立門市發票，依401彙總、待結算申報書核對；千元四捨五入；研發未單獨列帳，(B)為0', 8)
cell(tb.cell(8, 1), '500 千元', 9)
shrink(tb, 8, 200000)
textbox(s, 700000, 5950000, 10800000, 550000, [
    ('研發成果：「舞荳」商標註冊（第030類）；金屬工業研究發展中心客製樟芝掛耳咖啡包910包（115/7）；與佛光大學合作「玩咖系列」濾掛；委託金屬中心HPLC成分分析；自建POS「烘焙紀錄」115/12起逐鍋記錄。與本計畫相關之專利：無。', 0, False),
], 10)

# ---------- 4 創新性與競爭力 ----------
s = S[3]; remind(s)
set_tf(body(s).text_frame, [
    ('研發動機及競爭力分析', 0, True),
    ('產能卡在機台本身：自有600 g熱風式全自動烘豆機，一鍋入豆到冷卻約18分鐘、加換鍋約20分鐘，每小時最多3鍋（約1.8 kg生豆）；主理人週六、日常各烘6～7小時以上（約18～21鍋/天）。', 1, False),
    ('擴產必須換大型機，但最怕味道跑掉：現有配方建立在600 g熱風機上，大型機多為滾筒式、熱傳方式不同，同樣設定烘不出同樣風味；現有產品的風味只存在烘焙者經驗，換機沒有數據目標可對。', 1, False),
    ('客戶要「每次都一樣」：兩店、批發與代工客戶（如金屬中心掛耳910包、寒舍指定淺/中/深焙）指定風味，目前只能靠感官判斷，沒有數據可給客戶驗收。', 1, False),
    ('機台能設定的少、記錄的更少：只能設7點溫度曲線＋10段下豆溫度，到溫自動下豆；原廠軟體不能記錄烘焙過程，實際下豆多接近11分鐘，每鍋差多少、為什麼差無數據可查（115/12/8起自建「烘焙紀錄器」補上，測試中）。', 1, False),
    ('面臨的瓶頸：產能受限→必須換大台；但「好喝」不在數據裡→換機沒有驗收標準。本計畫第一階段先把現有產品變成可量測、可重現、可追溯的「風味指紋」。', 1, True),
], 15)

s4b = new_slide_after(s, '二、計畫創新性與競爭力分析（續）')
set_tf(body(s4b).text_frame, [('計畫目標與規格（執行前→執行後）', 0, True)], 13)
body(s4b).top = Emu(1250000); body(s4b).height = Emu(500000)
rowsT = [
    ['項目', '執行前', '執行後（計畫結束時驗收）'],
    ['風味規格', '無；靠烘焙者感官', '主力產品風味指紋目標檔【3～5】支（色度、失重率、成分、香氣、感官分數＋容許範圍）'],
    ['曲線重現', '無數據', '同設定檔10鍋：總時間差≤【±15】秒、失重率差≤【±0.5】百分點、Agtron差≤【±2】'],
    ['烘焙度檢查', '人眼看豆色', '手機拍照推估Agtron，與色度計差≤【±3】；淺/中/深分級正確率≥【90】%'],
    ['換機驗收', '靠人喝、反覆試', '大型機放大預試驗1支豆，以風味指紋量化差距'],
    ['用電', '無', '600 g機每公斤熟豆用電基準（kWh/kg）'],
    ['追溯', '包裝只有烘焙日期', '批號QR Code串連生豆→烘焙→包裝'],
]
gt = s4b.shapes.add_table(len(rowsT), 3, Emu(700000), Emu(1800000), Emu(10800000), Emu(3600000)).table
gt.columns[0].width = Emu(1700000); gt.columns[1].width = Emu(2600000); gt.columns[2].width = Emu(6500000)
for i, r in enumerate(rowsT):
    for j, v in enumerate(r):
        cell(gt.cell(i, j), v, 13, i == 0)
textbox(s4b, 700000, 5650000, 10800000, 600000, [('註：重現度門檻將以計畫第1個月既有每鍋紀錄算出之起點校正，由嘉義大學確認。', 0, False)], 10)

s4c = new_slide_after(s4b, '二、計畫創新性與競爭力分析（續）')
set_tf(body(s4c).text_frame, [
    ('創新性（與一般小型烘焙業者的差別）', 0, True),
    ('①小台定義風味、大台複製風味：一般業者換機靠老師傅重新摸索；本計畫先把現有產品做成「風味指紋規格」，日後換任何機台都照規格驗收。', 1, False),
    ('②手機拍照判讀烘焙度（AI智慧應用）：每鍋豆色照片配同鍋色度計Agtron當標準答案，訓練「手機影像→烘焙度」初版模型，接入POS烘焙紀錄，存檔即顯示是否在規格內。國外研究已證實手機影像可推估烘焙度（J Sci Food Agric, 2024），尚未見小型烘焙業者用於日常出貨品管。', 1, False),
    ('③熱風式機台參數配方化：以既有Sonofresco配方設定檔（7點溫度＋10段下豆溫度）＋外加量測（秤重、計時、溫度記錄、色度），不改機台即可建立配方庫；一般熱風機多照原廠預設。', 1, False),
    ('④數據系統已上線、有真實場域：POS「烘焙紀錄」115/12起逐鍋記錄（計時、重量、失重率、豆色照片；12/8起拍烘豆機螢幕AI自動讀一爆/下豆溫度）；自建「烘焙紀錄器」藍牙直連烘豆機（AI輔助開發，115/12/8起測試）：每秒溫度、升溫速度、一爆、下豆、發展時間、DTR、失重率自動記錄，並可改曲線回傳烘豆機、讀回驗證；礁溪觀光客、台中社區兩店客群不同可做盲測；代工客戶可做實際驗收。', 1, False),
    ('突破點：把「烘焙者的經驗」轉成可交給機器與客戶驗收的數據，作為第二階段大型機量產放大的基準。', 1, True),
], 15)

# ---------- 5 實施方式 ----------
s = S[4]; remind(s)
b = body(s); b.left, b.width = Emu(CONT_X), Emu(CONT_W)
set_tf(b.text_frame, [
    ('執行步驟及方法', 0, True),
    ('A 烘焙數據與生豆資料庫：【8～10】產區、15～20批生豆量測含水率、水活性、密度、粒徑、瑕疵率；既有配方設定檔建檔；每鍋記錄設定檔、下豆溫度、入出豆重、失重率、一爆與總時間、室溫、照片；加裝獨立溫度記錄器（不拆機），比對實際溫度與設定曲線；定義脫水/梅納/發展期與DTR，建立【3～5】支標準配方；加裝用電記錄插座算kWh/kg。', 1, False),
    ('B 風味指紋與產品驗證：儀器（Agtron、L*a*b*、失重率、TDS/萃取率）＋SCA杯測與CATA（3～5人評審團、統一盲測與沖煮條件）＋外包GC-MS/HPLC與電子鼻；整合為風味指紋目標檔；以精品豆、濾掛、客製代工各1款驗收；兩店盲測各≥【50】份；大型機代烘1支豆做放大預試驗。', 1, False),
    ('C 手機影像判讀烘焙度：訂拍照規格（固定光源、色卡、距離），每鍋1～3張照片配色度計Agtron，累積≥【150】組；嘉大建模後接入POS烘焙紀錄實地使用。', 1, False),
    ('D 委託研究（嘉義大學）：風味量化方法、PLS風味預測初版模型、影像判讀初版模型（交叉驗證）。', 1, False),
    ('E 委託檢測：代表樣品10～15件GC-MS/HPLC、電子鼻代測。　F 委託諮詢：計畫管考與報告。', 1, False),
], 14)

s5b = new_slide_after(s, '三、實施方式（續）')
set_tf(body(s5b).text_frame, [
    ('技術及智慧財產權來源與合作方式', 0, True),
    ('國立嘉義大學 簡涵如老師（委託研究）：風味量化方法、數據分析與預測模型、影像判讀模型；簽約時附委託研究合約與計畫書，明訂資料庫、配方與專利歸屬鑫和、學校可發表。【簡老師學經歷待補】', 1, False),
    ('檢測單位（委託勞務）：GC-MS/HPLC【單位待定】；電子鼻代測（例：Alpha M.O.S. Heracles NEO，台灣代理利泓科技）【報價待補】。', 1, False),
    ('法德利科技（委託諮詢，≤總經費5%）：管理顧問業登記＋產發署服務能量登錄【字號、效期待補】。', 1, False),
    ('智慧財產權檢索與管理', 0, True),
    ('檢索：以「咖啡 烘焙 影像/色度/烘焙度」「coffee roast degree image」等關鍵字查經濟部智慧局及Google Patents【檢索結果待補】；本計畫採公開文獻之色彩特徵迴歸方法，不涉及特定專利技術。', 1, False),
    ('管理：資料庫、配方、模型屬營業秘密，限計畫人員存取；委外合約明訂成果歸屬；成果具新穎性時評估申請專利。', 1, False),
    ('可行性驗證與風險對策', 0, True),
    ('人力少要顧店→分析與建模交嘉大，店內只做記錄與評審；照片受光線影響→固定光源＋色卡校正，色度計為標準答案；樣本少→定位初版模型、交叉驗證、聚焦少數豆種；感官因人而異→統一盲測流程，以儀器校正；機台不能匯出數據→加裝獨立溫度記錄。', 1, False),
], 13)

# ---------- 6 預定進度 ----------
s = S[5]; remind(s)
t = find(s, '表格 6'); tb = t.table
add_rows(t.table, 4, 9)  # 多 4 列給 E、F
plan = [
    ['A.烘焙數據與生豆資料庫', '20%', '2.5', 'B'],
    ['A1.生豆量測入庫與熱風式參數配方化', '', '', [3, 6], 'A'],
    ['B.風味指紋建立與產品驗證', '22%', '2.5', 'B'],
    ['B1.風味量化、指紋目標檔與兩店盲測', '', '', [3, 6], 'B'],
    ['C.手機影像判讀烘焙度', '11%', '1.0', 'B'],
    ['C1.照片－色度配對與POS串接', '', '', [3, 6], 'C'],
    ['D.委託研究(嘉義大學)', '30%', '-', 'B'],
    ['D1.風味預測與影像判讀模型', '', '-', [3, 6], 'D'],
    ['E.委託勞務(檢測單位)', '12%', '-', 'B'],
    ['E1.GC-MS/HPLC、電子鼻代測', '', '-', [3, 5], 'E'],
    ['F.委託諮詢(法德利科技)', '5%', '-', 'B'],
    ['F1.計畫管考與報告', '', '-', [3, 6], 'F'],
]
for i, r in enumerate(plan, start=2):
    cell(tb.cell(i, 0), r[0], 7, r[3] == 'B')
    cell(tb.cell(i, 1), r[1], 7, center=True)
    cell(tb.cell(i, 2), r[2], 7, center=True)
    for m in range(1, 13):
        txt = ''
        if r[3] != 'B' and m <= 6:
            k = r[3].index(m) + 1 if m in r[3] else None
            txt = f'*{r[4]}{k}' if k else '■'
        cell(tb.cell(i, 2 + m), txt, 7, center=True)
n = len(tb.rows)
cell(tb.cell(n - 3, 1), '100%', 7, center=True); cell(tb.cell(n - 3, 2), '6.0', 7, center=True)
cell(tb.cell(n - 3, 3), '3.0', 7, center=True); cell(tb.cell(n - 3, 6), '3.0', 7, center=True)
cell(tb.cell(n - 3, 9), '－', 7, center=True); cell(tb.cell(n - 3, 12), '－', 7, center=True)
for row, (a, bq) in ((n - 2, ('45%', '55%')), (n - 1, ('45%', '55%'))):
    cell(tb.cell(row, 3), a, 7, center=True); cell(tb.cell(row, 6), bq, 7, center=True)
    cell(tb.cell(row, 9), '－', 7, center=True); cell(tb.cell(row, 12), '－', 7, center=True)
t.left = Emu(700000); t.width = Emu(10800000); t.top = Emu(1850000)
tb.columns[0].width = Emu(3300000)
for j in (1, 2): tb.columns[j].width = Emu(700000)
for j in range(3, 15): tb.columns[j].width = Emu(508000)
b = find(s, '文字版面配置區 2')
set_tf(b.text_frame, [('預定進度表：計畫期程6個月（第1～6月）；第7～12月不適用。■＝執行月份，*＝查核點。D～F為委外項目，人力不計入計畫總人力。', 0, False)], 11)
b.top = Emu(1380000); b.height = Emu(450000)
t.top = Emu(1850000)
shrink(tb, 7, 230000)

# ---------- 7 查核點 ----------
s = S[6]; remind(s)
t = find(s, '表格 15'); tb = t.table
add_rows(t.table, 8, 3)
cps = [
    ['A.1', '【116/05】', '1.生豆資料庫≥10批量測入庫（含水率、水活性、密度、粒徑、瑕疵率；欄位標準化）\n2.既有配方設定檔建檔，以計畫前每鍋紀錄算出起點（總時間、失重率、Agtron分布）報告1份'],
    ['A.2', '【116/08】', '1.生豆資料庫累計15～20批　2.代表豆種標準配方【3～5】支\n3.同設定檔10鍋：總時間差≤【±15】秒、失重率差≤【±0.5】百分點、Agtron差≤【±2】　4.每公斤熟豆用電基準1份'],
    ['B.1', '【116/05】', '1.風味分析SOP初版1份（儀器＋SCA杯測＋CATA）　2.3～5人評審團完成訓練與首輪盲測'],
    ['B.2', '【116/08】', '1.風味指紋目標檔【3～5】支（含容許範圍）　2.精品豆、濾掛、客製代工各≥1款依指紋驗收\n3.兩店消費者盲測各≥【50】份　4.大型機放大預試驗1支豆，量化差距'],
    ['C.1', '【116/05】', '1.拍照規格1份（光源、色卡、距離）　2.照片－色度配對≥【80】組'],
    ['C.2', '【116/08】', '1.配對≥【150】組　2.手機推估Agtron與色度計差≤【±3】、淺/中/深分級正確率≥【90】%（交叉驗證）\n3.判讀功能接入POS烘焙紀錄並實地使用'],
    ['D.1', '【116/05】', '（嘉義大學）風味量化方法與資料分析架構報告1份；影像特徵擷取方法確立'],
    ['D.2', '【116/08】', '（嘉義大學）PLS風味預測初版模型（交叉驗證，預測失重率、色度、風味分數）、影像判讀初版模型、技術報告各1份'],
    ['E.1', '【116/05】', '（檢測單位）首批代表樣品≥5件GC-MS/HPLC報告'],
    ['E.2', '【116/07】', '（檢測單位）累計10～15件GC-MS/HPLC報告；電子鼻代測≥【10】件'],
    ['F.1', '【116/05】', '（法德利科技）期中工作報告與經費動支表1份'],
    ['F.2', '【116/08】', '結案：技術報告、風味分析SOP、標準配方範本彙整；第二階段計畫架構1份'],
]
for i, r in enumerate(cps, start=1):
    for j, v in enumerate(r):
        cell(tb.cell(i, j), v, 8, center=(j < 2))
t.left = Emu(609603); t.top = Emu(1500000); t.width = Emu(10972800)
tb.columns[0].width = Emu(900000); tb.columns[1].width = Emu(1100000); tb.columns[2].width = Emu(8972800)
b = find(s, '文字版面配置區 2')
set_tf(b.text_frame, [('預定查核點說明（完成時間以116/3/1開始推算，核定後依實際起日調整）', 0, False)], 11)
b.top = Emu(1380000); b.height = Emu(400000)
t.top = Emu(1800000)
shrink(tb, 9, 280000)

# ---------- 8 人力 ----------
s = S[7]
t = find(s, '表格 10'); tb = t.table
for j, v in enumerate(['0', '0', '【】', '【】', '1', '1', '0']):
    cell(tb.cell(3, j), v, 10, center=True)
t = find(s, '表格 6'); tb = t.table
ppl = [
    ['1', '鄭玉屏', '計畫主持人\n(營運長)', '臺北城市科技大學\n國際貿易科', '鑫和洋行營運長；時間到咖啡館礁溪、台中兩店開設與營運；舞荳品牌與產品開發；自建POS烘焙紀錄與「烘焙紀錄器」（115/12）', '舞荳商標註冊；金屬中心樟芝掛耳910包客製；佛光大學玩咖系列濾掛合作', '15年', '3.0', 'A、B、C\n計畫統籌、產品驗證、門市盲測'],
    ['2', '徐鈺清', '研究員\n(烘豆師)', '【】', '鑫和洋行舞荳咖啡豆烘焙執行（112年至今）；烘豆機連線測試（115/12起）', '舞荳咖啡豆兩店與批發供豆烘焙；金屬中心樟芝掛耳910包烘焙', '112年至今', '3.0', 'A1、B1、C1\n烘焙執行、數據記錄、杯測評審'],
    ['', '', '', '', '', '', '', '', ''],
]
for i, r in enumerate(ppl, start=2):
    for j, v in enumerate(r):
        cell(tb.cell(i, j), v, 8)
tb._tbl.remove(tb._tbl.tr_lst[4])
cell(find(s, '文字方塊 2').text_frame and tb.cell(0, 0), '研發人員（合計6.0人月）', 9, True)
rm(find(s, '文字方塊 2'))

# ---------- 9 顧問 ----------
s = S[8]
tb = find(s, '表格 6').table
cell(tb.cell(2, 1), '無', 9)
cell(tb.cell(2, 4), '嘉義大學以「委託研究」、法德利科技以「委託諮詢」列入，不另列個人顧問', 8)
tb._tbl.remove(tb._tbl.tr_lst[3])

# ---------- 10 經費 ----------
s = S[9]; remind(s)
tb = find(s, '表格 5').table
money = {1: (58, 59), 2: (0, 0), 3: (0, 0), 4: (58, 59), 5: (95, 95), 6: (15, 15), 7: (0, 0),
         8: (0, 0), 9: (150, 150), 10: (60, 60), 11: (0, 0), 12: (25, 25), 13: (235, 235), 14: (5, 5), 15: (0, 0), 16: (408, 409)}
for r, (g, c) in money.items():
    cell(tb.cell(r, 2), g, 9, r in (4, 13, 16), True); cell(tb.cell(r, 3), c, 9, r in (4, 13, 16), True); cell(tb.cell(r, 4), g + c, 9, r in (4, 13, 16), True)
cell(tb.cell(17, 2), '49.9%', 9, True, True); cell(tb.cell(17, 3), '50.1%', 9, True, True); cell(tb.cell(17, 4), '100%', 9, True, True)
find(s, '矩形 6').text_frame.text = '單位：新臺幣千元'
textbox(s, 7300000, 1280000, 4500000, 5300000, [
    ('編列說明', 0, True),
    ('【顧問分析中】目前合計817千；總經費規模（維持1,000或調整）、檢測件數、大型機試烘由法德利分析後定，差額183千待分配', 0, True),
    ('補助408≦自籌409≦實收資本額500（千元）', 0, False),
    ('人事費117：計畫主持人鄭玉屏，月薪39千×投入50%×6月；已有扣繳憑單並在鑫和勞保，依扣繳憑單核實。徐鈺清不列人事費（115/12/7定）', 0, False),
    ('消耗性器材190（19%）：生豆15～20批、比對樣品、色卡/白卡、杯測與TDS耗材、包裝及QR標籤', 0, False),
    ('設備使用費30：自有600 g烘豆機（發票BJ07284351，113/6取得148千元；113年帳務更正為固定資產後入財產目錄，財產編號【】）；新購色度計、校正用溫度探棒、用電記錄插座（計畫開始前購入入帳）【報價】', 0, False),
    ('委託研究300（30%）：嘉義大學【合作意向書】', 0, False),
    ('委託勞務120：GC-MS/HPLC 10～15件、電子鼻代測【報價】', 0, False),
    ('委託諮詢50（5%，上限5%）：法德利科技', 0, False),
    ('技術移轉及委託費合計470（以總經費1,000計47%≦60%）', 0, False),
    ('國內差旅費10：研發人員往返嘉義大學', 0, False),
], 10)

# ---------- 11 預期效益 ----------
s = S[10]; remind(s)
b = find(s, '文字版面配置區 2'); b.left, b.width, b.top = Emu(CONT_X), Emu(CONT_W), Emu(1250000)
set_tf(b.text_frame, [
    ('質化效益', 0, True),
    ('對公司：換大型機擴產時有風味目標、降低換機風險；釋放主理人每週末6～7小時以上烘豆工時；批發與代工有數據可給客戶驗收。', 1, False),
    ('對產業：小型烘焙業者做得起的風味數據化方法——手機拍照檢查烘焙度，不需昂貴線上光譜設備；風味指紋可延伸為替同業做換機驗收的服務。', 1, False),
    ('對消費者與淨零：掃QR看產地、批次與風味；建立每公斤熟豆用電基準，第二階段比較換機節能。', 1, False),
    ('結案三年內量化效益（估算基礎：114年營收3,559千元；115年11月月營收307千元；現況每小時最多3鍋）', 0, True),
    ('(1)增加產值【】千元：換大型機後批發與代工產能擴增【】倍×現行豆類營收【】千元', 1, False),
    ('(2)新產品或服務2項：風味指紋驗收服務、QR追溯精品豆　(3)衍生商品【2】項：濾掛、客製代工款', 1, False),
    ('(4)投入研發費用【】千元：第二階段大型機量產放大＋AI電子鼻香氣指紋', 1, False),
    ('(5)促成投資額約700千元：大型烘豆機（3～5 kg）購置　(6)降低成本：主理人烘豆工時減少【】%', 1, False),
    ('(7)增加就業【1～2】人　(8)新公司0　(9)發明專利【0～1】件　(10)新型/設計專利0', 1, False),
], 14)
rm_note = [sh for sh in s.shapes if sh.has_text_frame and sh.text_frame.text.startswith('請說明')]

# ---------- 12 審查意見回覆 ----------
s = S[11]; remind(s)
set_tf(body(s).text_frame, [('（收到書面審查意見後逐項回覆）', 0, False)], 16)

# ---------- 13 附件 ----------
s = S[12]; remind(s)
set_tf(body(s).text_frame, [
    '1.「舞荳」商標註冊證（註冊號02507640）',
    '2.客製代工佐證：金屬工業研究發展中心樟芝掛耳910包訂單/發票（115/7）',
    '3.POS「烘焙紀錄」畫面與逐鍋數據摘要（115/12起）',
    '4.Sonofresco配方設定檔範例（「[４號]184」，耶加雪菲水洗＋日曬）',
    '5.國立嘉義大學委託研究合作意向書【待簽】',
    '6.法德利科技管理顧問業登記與服務能量登錄證書【待補】',
    '7.烘豆機銷貨單與發票（凱芙國際，113/6/25，發票BJ07284351，148千元）訂金轉帳紀錄（113/6/21）',
], 14)

# 重編頁碼
for i, sl in enumerate(prs.slides, 1):
    for sh in sl.shapes:
        if sh.name == '投影片編號版面配置區 3':
            p = sh.text_frame.paragraphs[0]
            if p.runs:
                p.runs[0].text = str(i)
                for r in p.runs[1:]: r.text = ''
# 大綱頁的提醒保留(範本規定),其他頁提醒都已刪
prs.save(OUT)
print('ok', len(prs.slides._sldIdLst))
