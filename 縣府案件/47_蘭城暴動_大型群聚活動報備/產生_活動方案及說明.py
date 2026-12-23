# 活動方案及說明(縣府點收項目單獨成冊);內容取自安全工作計畫,不另增事實
import os
H=os.path.dirname(os.path.abspath(__file__))
exec(compile(open(H+'/產生_附件二計畫書.py').read().split('\ndef build(pg):')[0],'詳版','exec'))
def doc():
    d=Document();s=d.sections[0];s.page_width=Cm(21);s.page_height=Cm(29.7);s.left_margin=s.right_margin=Cm(2);s.top_margin=s.bottom_margin=Cm(1.8)
    return d
def save(d,n):
    f=H+'/'+n+'.docx';d.save(f);subprocess.run(['soffice','--headless','--convert-to','pdf','--outdir',H,f],check=True,capture_output=True)
d=doc();q=lambda s,h=1.0,**k:P(d,s,14,hang=h,line=21,**k)
P(d,'第二屆蘭城暴動LanTown Riot音樂祭',18,True,A.CENTER,line=28);P(d,'活動方案及說明',18,True,A.CENTER,line=30)
for x in['一、活動名稱：第二屆蘭城暴動LanTown Riot音樂祭（蘭城暴動LanTown Riot礁溪龐克復興VOL2）','二、主辦單位：佛光大學熱門音樂社（負責人賴柏丞）；協辦及場地營運單位：輕車悠遊股份有限公司','三、活動目的：集結佛光大學歷屆校友與在校樂團及宜蘭在地學生樂團，提供青年原創音樂展演舞台，推廣宜蘭青年音樂文化。','四、活動時間：115年12月26日（星期六）10時30分至22時','五、活動地點：礁溪溫泉公園（宜蘭縣礁溪鄉公園路16號）','六、活動對象及人數：一般民眾、學生及樂團愛好者；預估總人數未達600人（含工作人員約70人及表演人員）','七、活動內容：樂團現場演出及市集。設蘭城舞台（礁溪劇場）、暴動舞台（泡腳池旁停車場）、龜山島舞台（公園路入口）三座舞台，另設市集攤位6攤及官方攤位6攤。']:q(x)
q('八、活動流程：',keep=True)
table(d,[['時間','內容'],['12月25日 18:00～22:00','舞台、帳篷、電力、音響及燈光進場搭設'],['12月26日 9:00～10:30','工作人員集合、安全講習、系統測試'],['10:30','活動開始，開放換票'],['10:50','觀眾入場'],['11:00～21:00','市集'],
['蘭城舞台\n12:00～22:00','SADDOG、BB彈、普通隊長、頂加集會Ft.詹秉諺、八十八顆芭樂籽、無先生、胖虎、龐蟹'],['暴動舞台\n11:30～21:30','波波剛點的的牛排、蝸牛蓋瑞、九月高校、倒數計時、蘿拉、應聲倒地、emoment、Shootup'],['龜山島舞台\n12:45～19:00','宜中|羅高|羅商、七分鐘的告白、呂杰達、林哲安、吳思岑'],['22:00～23:00','活動結束，引導散場、場地清潔']],[5.6,11.2],13,19,'c ')
q('九、安全維護：詳如活動安全工作計畫。',before=4);q('十、保險：已投保富邦產物公共意外責任險（保險單號碼0531字第26APL0001782號），保險單影本如附。')
save(d,'活動方案及說明')
d=doc();P(d,'公共意外責任保險單影本',16,True,A.CENTER,line=28);p=d.add_paragraph();p.alignment=A.CENTER;p.add_run().add_picture(H+'/圖/保單.jpg',width=Cm(15.5));save(d,'公共意外責任保險單影本')
