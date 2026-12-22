# 在文化局原表 PDF 上直接填字(身分證字號、簽章留給本人手寫)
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
t(106,210,'輕車悠遊股份有限公司',10.5)
t(406,228,'115');t(466,228,'12');t(523,228,'23')
for x,y in [(162.9,249.2),(162.9,286.2),(162.9,304.4),(162.9,322.6),(162.9,340.8),(162.9,377.2),(162.9,395.5),(162.9,431.9)]: ck(x,y)
t(262,432.5,'（活動範圍圖、劇場配置圖、緊急救護計畫）',11)
t(168,455,'第二屆蘭城暴動LanTown Riot音樂祭')
t(168,483,'輕車悠遊股份有限公司、佛光大學熱門音樂社')
t(168,515,'王廸立')
t(168,552,'詳附公司登記證明文件',12);t(424,552,'53720464')
t(168,579.5,'宜蘭縣礁溪鄉公園路70巷60號')
t(181,598.5,'03');t(222,598.5,'9876416')
t(168,622,'onlycoffee99@gmail.com')
for i,s in enumerate(['1.活動期間：115年12月26日10時30分至22時；場地業經貴府115年10月15日府旅商字','   第1150170314B號函備查。','2.預計參加人數未達600人，為維護活動安全，自主提送報備。','3.申請人即為活動場所（礁溪溫泉公園）之營運管理者。']): t(166,648+i*12,s,9.8)
c.save();b.seek(0)
p=PdfReader(H+'/圖/空白表_附件一申請書.pdf').pages[0];p.merge_page(PdfReader(b).pages[0])
w=PdfWriter();w.add_page(p);w.write(H+'/附件一_報備申請書_已填.pdf')
