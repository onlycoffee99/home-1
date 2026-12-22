# 在文化局原表 PDF 上直接填字(身分證字號、簽章不進版控:執行時以環境變數 EVENT_ID 帶入、OUTDIR 指定輸出處)
import os,io
from pypdf import PdfReader,PdfWriter
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
H=os.path.dirname(os.path.abspath(__file__))
pdfmetrics.registerFont(TTFont('K','/usr/share/fonts/truetype/arphic/ukai.ttc',subfontIndex=2))
b=io.BytesIO();c=canvas.Canvas(b,pagesize=(595.32,841.92))
def t(x,top,s,z=13): c.setFont('K',z);c.drawString(x,841.92-top-z*0.86,s)
def ck(x,top):
    y=841.92-top-7;c.setLineWidth(1.7);c.lines([(x+2.5,y,x+6,y-4.5),(x+6,y-4.5,x+12.5,y+6)])
t(106,204,'佛光大學熱門音樂社',11);t(106,217,'負責人 賴柏丞',11)
t(406,228,'115');t(466,228,'12');t(523,228,'23')
for x,y in [(162.9,249.2),(162.9,286.2),(162.9,304.4),(162.9,322.6),(162.9,340.8),(162.9,377.2),(162.9,395.5),(162.9,431.9)]: ck(x,y)
t(262,432.5,'（活動範圍圖、劇場配置圖、緊急救護計畫）',11)
t(168,455,'蘭城暴動LanTown Riot礁溪龐克復興VOL2')
t(168,483,'佛光大學熱門音樂社')
t(168,515,'賴柏丞');t(424,515,os.environ.get('EVENT_ID',''))
t(168,552,'(114)佛光學課證字第203號',11.5)
t(168,579.5,'宜蘭縣礁溪鄉林美村林尾路160號（佛光大學懷恩館B1）')
t(222,598.5,'0933-715-739');t(168,622,'lantownriot@gmail.com')
for i,s in enumerate(['1.即「第二屆蘭城暴動LanTown Riot音樂祭」，115年12月26日10時30分至22時。','2.場地由輕車悠遊股份有限公司營運，經貴府115.10.15府旅商字第1150170314B號函備查。','3.主辦為佛光大學學務處所屬學生社團，預估總人數未達600人，自主提送報備。','4.前送企劃書與本次文件不一致者，主辦單位及人數以本次文件為準。']): t(166,648+i*12,s,9.8)
c.save();b.seek(0)
p=PdfReader(H+'/圖/空白表_附件一申請書.pdf').pages[0];p.merge_page(PdfReader(b).pages[0])
w=PdfWriter();w.add_page(p);w.write(os.environ.get('OUTDIR',H)+'/附件一_報備申請書_已填.pdf')
