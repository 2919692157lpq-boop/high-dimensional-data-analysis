"""本组 QMD 模板的简易 PDF 校样，仅处理文中使用的标题、段落、表格、图片及链接。"""
from pathlib import Path
import re
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (Image, KeepTogether, Paragraph, SimpleDocTemplate, Table,
                                TableStyle)


def render(work, text):
    for key, filename in [("CJK", "Deng.ttf"), ("CJKB", "Dengb.ttf")]:
        src = Path("C:/Windows/Fonts") / filename
        if not src.exists():
            raise ValueError("未找到等线字体，请改用 Quarto 渲染 paper.generated.qmd。")
        pdfmetrics.registerFont(TTFont(key,str(src)))
    ink, green = colors.HexColor("#122c3d"), colors.HexColor("#00625e")
    styles={}
    for name,sz,lead,heavy,before,after in [
            ("title",20,30,1,0,6),("sub",10,16,0,0,13),("h",14,22,1,9,6),("h2",12,18,1,6,4),
            ("body",11,18,0,0,7),("note",9,14,0,2,6),("cell",9,13,0,0,0)]:
        styles[name]=ParagraphStyle(name,fontName="CJKB" if heavy else "CJK",fontSize=sz,
                    leading=lead,textColor=green if name in ("sub","h2") else ink,
                    alignment=1 if name in ("title","sub","cell") else 0,
                    spaceBefore=before,spaceAfter=after,wordWrap="CJK",allowOrphans=0,
                    keepWithNext=name in ("h","h2","title"))
    def para(line,style):
        line=escape(line.replace("−","-").replace("**",""))
        line=re.sub(r"\[([^\]]+)\]\((https://[^ )]+)\)",
                    r'<link href="\2" color="#00625e">\1</link>',line)
        return Paragraph(line,styles[style])
    _,header,body=text.split("---",2)
    def field(key):
        item=re.search("^"+key+r":\s*(.+)$",header,re.M)
        return item[1].strip().strip("\"'") if item else ""
    items=[para(field("title"),"title"),para(field("subtitle"),"sub")]
    doc=SimpleDocTemplate(str(work/"paper-preview.pdf"),title=field("title"),author="A06",
                          pagesize=A4,leftMargin=59,rightMargin=59,topMargin=55,bottomMargin=54)
    width=doc.width-12
    for block in re.split(r"\n\s*\n",body.strip()):
        block=block.strip()
        if block.startswith("## "):
            items.append(para(block[3:],"h"))
        elif block.startswith("### "):
            items.append(para(block[4:],"h2"))
        elif block.startswith("!["):
            m=re.fullmatch(r"!\[(.+)\]\(([^)]+)\)",block)
            if not m or m[2] not in ("paths.png","output/compare.png"):
                raise ValueError("请用 Quarto 排版额外插图")
            img=str(work/m[2])
            w,h=ImageReader(img).getSize()
            cap = [Image(img,width,height=width*h/w),para(m[1],"note")]
            if items and isinstance(items[-1], Paragraph) and items[-1].style.name in ("h","h2"):
                cap.insert(0,items.pop())
            items.append(KeepTogether(cap))
        elif block.startswith("|"):
            data=[[para(v.strip(),"cell") for v in line.strip("|").split("|")]
                  for i,line in enumerate(block.splitlines()) if i!=1]
            table=Table(data,colWidths=[width*n for n in (.13,.30,.30,.27)],repeatRows=1,spaceAfter=9)
            table.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor("#e5f1f0")),
                    ("GRID",(0,0),(-1,-1),.3,colors.HexColor("#a6c2c8")),
                    ("VALIGN",(0,0),(-1,-1),"MIDDLE"),("TOPPADDING",(0,0),(-1,-1),5),
                    ("BOTTOMPADDING",(0,0),(-1,-1),5)]))
            items.append(table)
        else:
            p=para(block, "note" if re.match(r"^\[\d+\]",block) else "body")
            if block.startswith("表 1"):
                p.keepWithNext=1
            items.append(p)
    def footer(c,d):
        c.setFont("CJK",9)
        c.setFillColor(ink)
        c.drawCentredString(A4[0]/2,30,str(c.getPageNumber()))
    doc.build(items,onFirstPage=footer,onLaterPages=footer)
