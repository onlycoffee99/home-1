#!/usr/bin/env python3
# 115/12/14 會勘後補件:本案無新設施工、僅現況說明;放流管管徑實測30cm → 更新 02 申請書欄位
import copy, docx
P = '縣府表單/02_水利事業建造物申請書_政達二廠.docx'
d = docx.Document(P)
vals = {
 '使用行為名稱': '既設版橋(跨越梅花排水)及既設生活污水放流管(搭排梅花排水),現況補辦',
 '使用內容': '一、既設版橋:廠區正門口跨越梅花排水之版橋一座(已施設完成),鋼筋混凝土版,長4.9公尺(跨越渠道方向)、寬7.6公尺,渠內無橋墩,供廠區出入通行。二、既設放流管:二廠生活污水經既有化糞池處理後,由既設放流管(管徑30公分,現地實測)沿水利用地(梅山段329)與縣府道路(梅山段328,宜30線)之交界至梅花排水介入口排放;日最大排放量2.25立方公尺,年排放量821.25立方公尺(年365日)。三、本案設施均已既設,依現況補辦申請,無新設施工(詳現況說明書)。',
 '使用水道面積': '版橋約37.24平方公尺(長4.9公尺×寬7.6公尺);放流管約1.15平方公尺(管徑0.3公尺×通過長度約3.83公尺)',
 '預定施工期間': '無(版橋及放流管均已施設完成,依現況補辦,不另施工)',
}
for r in d.tables[0].rows:
    k = r.cells[0].text.replace(' ', '').replace('　', '').strip()
    if k in vals:
        p = r.cells[1].paragraphs[0]
        rpr = p.runs[0]._r.rPr if p.runs else None
        for x in list(p.runs): x._r.getparent().remove(x._r)
        for extra in r.cells[1].paragraphs[1:]: extra._p.getparent().remove(extra._p)
        run = p.add_run(vals[k])
        if rpr is not None: run._r.insert(0, copy.deepcopy(rpr))
d.save(P); print('ok')
