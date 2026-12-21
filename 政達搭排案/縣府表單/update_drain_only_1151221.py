#!/usr/bin/env python3
# 115/12/21 老闆:本案只申請縣府搭排(排水)許可,既設版橋已有111年許可,不併案 → 01~04 刪除版橋內容
import copy, docx
def setp(p, text):
    rpr = p.runs[0]._r.rPr if p.runs else None
    for x in list(p.runs): x._r.getparent().remove(x._r)
    r = p.add_run(text)
    if rpr is not None: r._r.insert(0, copy.deepcopy(rpr))
def all_pars(d):
    for p in d.paragraphs: yield p
    for t in d.tables:
        for row in t.rows:
            for c in row.cells:
                for p in c.paragraphs: yield p
def repl(path, pairs):
    d = docx.Document(path); n = 0; done = set()
    for p in all_pars(d):
        if p._p in done: continue
        done.add(p._p); t = p.text; t2 = t
        for a, b in pairs: t2 = t2.replace(a, b)
        if t2 != t: setp(p, t2); n += 1
    d.save(path); print(path, n)
F = '縣府表單/'
repl(F+'01_封面_水利事業建造物申請書件_政達二廠.docx', [
 ('既設版橋及生活污水搭排梅花排水申請案', '既設生活污水放流管搭排梅花排水申請案')])
d = docx.Document(F+'02_水利事業建造物申請書_政達二廠.docx')
vals = {
 '使用行為名稱': '既設生活污水放流管搭排梅花排水(排水),現況補辦',
 '使用內容': '一、既設放流管:二廠生活污水經既有化糞池處理後,由既設放流管(管徑30公分,現地實測)經廠區正門口側穿入水利用地(梅山段329地號)至梅花排水介入口排放;日最大排放量2.25立方公尺,年排放量821.25立方公尺(年365日)。二、本案放流管已既設,依現況補辦排水許可,無新設施工(詳現況說明書)。三、廠區正門口既設版橋業經 貴府111年11月18日府水行字第1110167187號函核准通行使用,不在本案申請範圍。',
 '使用水道面積': '放流管約1.15平方公尺(管徑0.3公尺×通過長度約3.83公尺)',
 '預定施工期間': '無(放流管已施設完成,依現況補辦,不另施工)',
}
for r in d.tables[0].rows:
    k = r.cells[0].text.replace(' ', '').replace('　', '').strip()
    if k in vals:
        c = r.cells[1]
        for extra in c.paragraphs[1:]: extra._p.getparent().remove(extra._p)
        setp(c.paragraphs[0], vals[k])
d.save(F+'02_水利事業建造物申請書_政達二廠.docx'); print('02 ok')
repl(F+'03_使用河川地切結書_政達二廠.docx', [
 ('既設版橋及生活污水放流管線、介入口', '既設生活污水放流管線及介入口(排水)')])
repl(F+'04_土地使用同意書_梅山段349_政達二廠.docx', [
 ('施設跨越梅花排水之出入版橋(既設)及生活污水放流管線,並將', '施設生活污水放流管線(既設),並將'),
 ('一、使用範圍:(一)廠區正門口既設版橋之橋臺銜接範圍;(二)放流管線', '一、使用範圍:放流管線')])
