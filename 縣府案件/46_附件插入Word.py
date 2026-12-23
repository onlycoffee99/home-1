# 文46:函稿 Word 後面加附件頁(富邦保險單第1頁)。先跑 qc_letter.py 再跑本檔。
import os
from io import BytesIO
from PIL import Image, ImageOps
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
H = os.path.dirname(os.path.abspath(__file__))
DOC = os.path.join(H, '46_蘭城暴動音樂祭_公共意外責任險投保證明報請備查_函稿.docx')
IMG = os.path.join(H, '附件/46_蘭城暴動/富邦公共意外責任保險單_26APL0001782.jpg')
im = ImageOps.exif_transpose(Image.open(IMG)).convert('RGB')
w, h = im.size
im = im.crop((0, int(h * 0.112), w, h))  # 只裁掉上方桌面,保單內容不修改
buf = BytesIO(); im.save(buf, 'JPEG', quality=92); buf.seek(0)
d = Document(DOC)
p = d.add_paragraph(); p.paragraph_format.page_break_before = True
p.paragraph_format.space_after = Pt(4)
r = p.add_run('附件　公共意外責任保險單影本'); r.font.size = Pt(14); r.font.name = '標楷體'
r._element.get_or_add_rPr().get_or_add_rFonts().set(qn('w:eastAsia'), '標楷體')
p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(0)
p.add_run().add_picture(buf, height=Cm(22))
d.save(DOC)
