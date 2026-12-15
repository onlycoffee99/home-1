import copy,re,sys
from docx import Document
from docx.oxml.ns import qn
SRC='/tmp/claude-0/s/946297885322/scratchpad/orig/orig115.docx'
OUT=sys.argv[1]
d=Document(SRC)
body=d.element.body
E=list(body.iterchildren())          # original indices
W=lambda t:qn('w:'+t)
def ptext(p): return ''.join(x.text or '' for x in p.iter(W('t')))
def has_draw(p): return p.find('.//'+W('drawing')) is not None or p.find('.//'+W('pict')) is not None or p.find('.//{http://schemas.openxmlformats.org/markup-compatibility/2006}AlternateContent') is not None
def set_text(p,new):
    ts=[t for t in p.iter(W('t'))]
    if not ts:
        r=p.find('.//'+W('r'))
        if r is None:
            r=p.makeelement(W('r'),{}); p.append(r)
        t=r.makeelement(W('t'),{}); r.append(t); ts=[t]
    ts[0].text=new; ts[0].set('{http://www.w3.org/XML/1998/namespace}space','preserve')
    for t in ts[1:]:
        r=t.getparent(); r.remove(t)
def rep(p,old,new):
    if has_draw(p):
        for t in p.iter(W('t')):
            if t.text and old in t.text: t.text=t.text.replace(old,new)
        return
    s=ptext(p)
    if old in s: set_text(p,s.replace(old,new))
def rows(tbl): return tbl.findall(W('tr'))
def cells(tr): return tr.findall(W('tc'))
def cell(tbl,r,c=1): return cells(rows(tbl)[r])[c]
def cpars(tc): return tc.findall(W('p'))
def set_cell(tc,new):
    ps=cpars(tc); set_text(ps[0],new)
    for p in ps[1:]:
        if not has_draw(p): tc.remove(p)
def add_par_after(p,text):
    n=copy.deepcopy(p)
    for dr in list(n.iter(W('drawing'))): dr.getparent().getparent().remove(dr.getparent()) if dr.getparent().getparent() is not None else None
    set_text(n,text); p.addnext(n); return n
def find_par(tc,sub):
    for p in tc.iter(W('p')):
        if sub in ptext(p): return p
    raise Exception('nf '+sub)
def strip_num(p):
    ppr=p.find(W('pPr'))
    if ppr is not None:
        n=ppr.find(W('numPr'))
        if n is not None: ppr.remove(n)

# ---------- global replacements ----------
G=[('115年1月1日到115年12月31日','116年1月1日到116年12月31日'),('115年1月1日至115年12月31日','116年1月1日至116年12月31日'),
   ('115年度之美食計畫','116年度之美食計畫'),('預計115年將先著手邀請','預計116年邀請'),('115年會邀請','116年度賡續邀請'),
   ('115年度亦再開發','116年度賡續開發'),('115年度除了續辦理','116年度除了續辦理'),('仍規劃於115年度不定時續行推動','仍規劃於116年度不定時續行推動'),
   ('115年消毒噴藥時程','116年消毒噴藥時程'),
   ('湯劵','湯券'),('票劵','票券'),('優待卷','優待券'),('票卷','票券'),('湯卷價格','湯券價格'),('惬意','愜意'),('具以實施','據以實施'),
   ('隨身物物品','隨身物品'),('整合經營自今','整合經營至今'),('亙動','互動'),('使園遊客','使來園遊客'),('尤其共發二樓','尤其遊客中心二樓'),
   ('等活動服務。）','等活動服務。')]
for p in body.iter(W('p')):
    for a,b in G: rep(p,a,b)

# ---------- 前言 ----------
set_text(E[2],'本計畫書依契約5.5.4提送116年營運計畫。本公司自111年10月31日點交復業後持續營運，茲就116年度各營運項目、活動內容、園區維護及回饋事項，提交營運計畫向縣府備查。')
add_par_after(E[2],'本計畫書已併同納入貴府對115年度營運計畫書所提審查意見之修正事項（各分項執行期程、收費停車場充電樁營運內容、回饋公益團體收據、委託第三人經營契約檢附等），116年度賡續依該等修正辦理。')

# ---------- T39 分項計畫 ----------
T=E[39]
set_cell(cell(T,6),'(五)湯屋內按摩、護理及調理服務。(規劃中)')
r7=rows(T)[7]; new=copy.deepcopy(r7); r7.addnext(new)
set_cell(cells(r7)[1],'(六)風呂區經絡調理服務。(規劃中)')
set_cell(cells(new)[1],'(七)泡湯周邊用品租賃、販售、服務。')
# vMerge continuation already copied from r7 (continuation) -> fine

# ---------- T43 男女湯屋 ----------
T=E[43]
set_cell(cell(T,6),'現場販售票價：依本計畫書「(二)現場湯券販售」所載票價辦理。')
tc=cell(T,8)
p=find_par(tc,'小男童'); set_text(p,'男童（含4歲以下）不得進入女湯。')
p=find_par(tc,'搓洗身體'); add_par_after(p,'為維護其他湯客權益，園區及湯池內未經本公司同意，不得從事推銷、販售等商業行為。')
tc=cell(T,9)
last=[p for p in cpars(tc)][-1]
n=copy.deepcopy(cpars(cell(T,4))[0]); set_text(n,'櫃檯結帳時開立統一發票並主動交付，櫃檯張貼「購票請索取發票」告示；溫泉水質檢驗合格報告備置於櫃檯，遊客得隨時要求查閱。'); tc.append(n)

# ---------- T52 電子票券 ----------
T=E[52]; p=cpars(cell(T,0))[-1]
s=ptext(cpars(cell(T,0))[0]); set_text(cpars(cell(T,0))[0], s+'各電子票券平台係以信託方式辦理販售。')
# ---------- T58 票券 ----------
T=E[58]; tc=cell(T,5); p=cpars(tc)[-1]
add_par_after(p,'預付型交易履約保障：本公司將依消費者保護法第17條及「商品（服務）禮券定型化契約應記載及不得記載事項」所定履約保障方式，建立預付型交易履約保障機制；具體保障方式、承作機構及完成時程另以專函向貴府提報，並依該方案同步修正本分項。')
# ---------- T66 按摩 / T71 經絡 ----------
T=E[66]; set_cell(cell(T,1),'P15【單車運動服務之(2)運動服務中心B：提供遊客洗浴及休閒之服務，包含足療及按摩等。】')
set_cell(cell(T,3),'116年度內，於簽訂委託契約並依契約5.8送貴府備查後，始行提供服務。')
set_text(E[70],'(六)風呂區經絡調理服務（規劃中)：')
T=E[71]; set_cell(cell(T,3),'116年度內，於簽訂委託契約並依契約5.8送貴府備查後，始行提供服務。')
set_text(E[73],'(七)泡湯周邊用品租賃、販售、服務：')
# ---------- T77 美食 ----------
T=E[77]; set_cell(cell(T,9),'小農市集：本項目與農會合作後成效不錯，將延續合作默契於本年度再次邀請共同舉辦。')
# ---------- T83 泡腳亭 ----------
T=E[83]; ps=cpars(cell(T,0)); p=ps[-1]
s=ptext(p); set_text(p,s+'116年度賡續與森林風呂辦理「森林風呂御神籤」異業合作（詳本章八、園區行銷及異業合作）。')
# ---------- T101 文創市集 ----------
set_cell(cell(E[101],0),'116年度預計與縣內文創市集團體接洽，洽談於本園區舉辦假日文創市集之可行性，將可使本園區更加豐富。')
# ---------- T111 停車場 ----------
T=E[111]
p=cpars(cell(T,0))[-1]; set_text(p,ptext(p)+'本停車場業經貴府核發停車場登記證（府交停字第1150141230號、宜縣停場登字第069-2號，有效期限自115年8月25日起至117年10月13日止）。')
r1=rows(T)[1]; nr=copy.deepcopy(r1); r1.addnext(nr)
set_cell(cells(nr)[0],'營運方式'); set_cell(cells(nr)[1],'停車場自營；電動汽車充電樁依「契約5.8委託經營」辦理。')
set_cell(cell(T,4),'礁溪溫泉公園18巷停車場（宜蘭縣礁溪鄉公園路16號）。')
set_cell(cell(T,5),'依「宜蘭縣設置路外公共停車場申請須知」劃設計時收費停車格，小型車52席（含無障礙停車格2格、電動汽車充電專用停車位1席）。')
tc=cell(T,7)
for p in cpars(tc):
    s=ptext(p)
    if '充電' in s and '收費標準' not in s:
        set_text(p,'充電樁：由本公司委託華城電能科技股份有限公司辦理充電樁之建置、維護及系統管理（合作協議期間115年11月1日起至116年12月31日止，未逾本契約期間，業依契約5.8檢送貴府備查），充電服務費依受託廠商充電系統公告之費率收取。協議期滿前將檢討續約，續約時依契約5.8送貴府備查。')
    elif '收費標準' in s:
        s=s.replace('收費標準：','收費標準：依停車場登記證所載收費標準，')
        s=re.sub(r'\(4\)\s*充電樁.*$','',s).rstrip()
        set_text(p,s+'本停車場現行僅辦理計時收費，不辦理月租；日後如需提供月租車位，將先依規定向主管機關申請增列月租收費標準，核准後始行辦理並公開受理申請。')
        if '充電樁' in ptext(E[111]) : pass
# if charger text was inside 收費標準 paragraph, add separate charger paragraph
if '華城' not in ''.join(ptext(p) for p in cpars(tc)):
    add_par_after(cpars(tc)[-1],'充電樁：由本公司委託華城電能科技股份有限公司辦理充電樁之建置、維護及系統管理（合作協議期間115年11月1日起至116年12月31日止，未逾本契約期間，業依契約5.8檢送貴府備查），充電服務費依受託廠商充電系統公告之費率收取。協議期滿前將檢討續約，續約時依契約5.8送貴府備查。')
tc=cell(T,8)
p=find_par(tc,'進出場程序'); s=ptext(p)
set_text(p,s.replace('請取單走至森林風呂或小賣店付費。','請取單走至森林風呂或小賣店付費；收費人員依停車場登記證所載收費標準逐次開單。'))

# ---------- T114 回饋 ----------
T=E[114]
FB=['116年度辦理計畫',
 '本公司全年為縣府保留至少5次免費舞台場地使用額度，縣府提出需求即無償配合，並逐場留存紀錄及照片。',
 '依回饋事項要求辦理；活動期間依主辦單位需求提供場域及泡湯優惠券，並留存贊助紀錄。',
 '依回饋事項要求辦理。116年度預定辦理礁溪溫泉鄉人文風土策展至少1次、邀請媒體影視專業人士參訪至少1次，並留存邀請及拍攝紀錄。',
 '維持宜蘭縣民八折（縣民票200元）。',
 '本公司以每年捐款新臺幣30萬元予公益團體之方式辦理，受贈公益團體由本公司自行選定、逐年輪換，捐款收據影本隨次年度計畫書檢附。',
 '本公司以小型睦鄰活動方式替代辦理，116年度預定辦理至少5場次，逐場留存活動紀錄表及照片。',
 '賡續聘用宜蘭縣縣民至少10名；員工名冊及勞保資料隨計畫書檢附。',
 '鄭玉屏']
for i,t in enumerate(FB):
    tc=cell(T,i)
    for p in cpars(tc)[1:]: tc.remove(p)
    p=cpars(tc)[0]
    for r in list(p.iter(W('r'))):
        if r.find('.//'+W('drawing')) is not None or r.find('.//'+W('pict')) is not None: r.getparent().remove(r)
    set_text(p,t)
# ---------- 八、園區行銷及異業合作 ----------
h=copy.deepcopy(E[113]); set_text(h,'八、園區行銷及異業合作：')
tb=copy.deepcopy(E[104])
V=['為提高森林風呂來客回訪率及園區內各營運點之串連，本公司與泡腳亭既有販賣店咖啡休憩區（時間到咖啡館）自115年9月28日起合作辦理「森林風呂御神籤」活動，116年度賡續辦理。',
   'P19~P22【發展策略(3)規劃流行藝文展演活動…略以】',
   '自行辦理，與園區委託營運單位合作。',
   '116年1月1日到116年12月31日。',
   '森林風呂、泡腳亭既有販賣店咖啡休憩區。',
   '森林風呂遊客掃描QR code填答園區滿意度及旅遊問卷後抽籤，抽中者得於當日至園區咖啡休憩區折抵飲料一杯30元（每日名額依公告，咖啡休憩區公休日不發券）；問卷結果作為本公司改善服務品質之參考；遊客選填之電子郵件，依個人資料保護法告知蒐集目的並取得同意後使用。']
for i,t in enumerate(V): set_cell(cell(tb,i),t)
sp=copy.deepcopy(E[112]) if E[112].tag==W('p') else None
E[114].addnext(h); h.addnext(tb)
blank=copy.deepcopy(E[115]); E[114].addnext(blank)

# ---------- 參、三 木構造 ----------
h3=copy.deepcopy(E[153]); set_text(h3,'三、森林風呂木構造設施安全管理：')
E[153].addprevious(h3)
BODY=['(一)現況：115年10月23日至24日颱風過境，園區木棧道、圍籬受損並有樹木傾倒，本公司於10月25日至26日停業二日完成緊急清理及應急加固。木棧道、圍籬及湯屋木構件長年處於風雨及碳酸氫鈉泉區潮濕環境，多處已有腐朽、鬆動情形。本公司已依契約5.4.2第3點通知貴府確認是否辦理報廢（115年11月11日115北輕字第1151111-1號函），貴府並於115年11月16日會同辦理現地會勘。',
 '(二)116年度安全措施：',
 '1.報廢確認及後續修繕、重置完成前，有安全疑慮之區域暫停開放。',
 '2.其餘開放區域於湯屋加設止滑墊及警示標示，每日開園前巡檢並留存巡檢紀錄。',
 '3.颱風、豪雨過後當日全面巡檢，發現鬆動、斷裂即行圍封並通報貴府。',
 '(三)後續修繕或重置之權責、經費及施工期程，依貴府報廢確認結果及雙方協商結果辦理；施工期間本公司配合營運調度與現場協管。']
prev=h3
for t in BODY:
    n=copy.deepcopy(E[158]); set_text(n,t); prev.addnext(n); prev=n
set_text(E[153],'四、年度消毒計畫書：')
strip_num(E[156]); set_text(E[156],'五、管理計畫：')
set_text(E[183],'六、緊急應變計畫與預防措施：')
# 緊急處理小組
T=E[188]; set_cell(cell(T,2,2),'賴香妤'); set_cell(cell(T,2,3),'03-9251000#1811')

# ---------- 肆、116年度營運目標 ----------
h4=copy.deepcopy(E[210]); set_text(h4,'116年度營運目標：')
tb=copy.deepcopy(E[155])
R=rows(tb)
GOAL=[('項目','116年度目標','衡量方式'),('森林風呂入園人次','較115年度成長','售票系統月報'),('遊客滿意度','較115年度提升','御神籤問卷月統計'),
      ('陳情案件數','較115年度減少','縣府轉知及現場客訴紀錄'),('免費舞台場地提供縣府','保留至少5次','場次紀錄及照片'),('睦鄰回饋活動','至少5場次','活動紀錄表及照片'),
      ('員工教育訓練','每季至少1次','簽到表'),('木構造巡檢','開放區域每日1次','巡檢紀錄')]
for r in R[len(GOAL):]: tb.remove(r)
for i,g in enumerate(GOAL):
    for j,v in enumerate(g): set_cell(cells(rows(tb)[i])[j],v)
E[210].addprevious(h4); h4.addnext(tb)
# page break before 總結 as original likely has; add empty para
set_text(E[211],'116年度將著重加強員工教育訓練，每季至少辦理1次，內容包括專業知識、衛生講座、急救課程、發票開立與收費作業、入浴須知及勸導用語、工作態度禮儀；並提高園區、湯屋環境衛生品質，定期設備保養維護，落實木構造設施每日巡檢；以前開營運目標為衡量基準，每季檢討執行情形，提升服務品質、創造營收、帶來人潮，希望新的一年有新的亮麗佳績。')
def pbb(p):
    ppr=p.find(W('pPr'))
    if ppr is None: ppr=p.makeelement(W('pPr'),{}); p.insert(0,ppr)
    e=ppr.makeelement(W('pageBreakBefore'),{}); ppr.insert(0,e)
def kwn(p):
    ppr=p.find(W('pPr'))
    if ppr is None: ppr=p.makeelement(W('pPr'),{}); p.insert(0,ppr)
    e=ppr.makeelement(W('keepNext'),{}); ppr.insert(0,e)
for i in list(range(3,19))+[115,116,117,118]:
    if E[i].tag==W('p') and not ptext(E[i]).strip() and not has_draw(E[i]) and E[i].find('.//'+W('sectPr')) is None:
        body.remove(E[i])
pbb(E[19]); pbb(E[119]); pbb(E[216])
for p in (h,h3,h4): kwn(p)
d.save(OUT); print('saved')
