import content
from content import *
import art,cairosvg,io
from docx import Document
from docx.shared import Pt,Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH,WD_BREAK
from docx.enum.section import WD_SECTION
L=content.load()
exec(open('build.py').read().split("def vignette")[0].split("L=load()")[0].replace("import content,art,html,sys,os,subprocess","").replace("from content import *","")) if False else None
def balance(l):
    paras=l['left']+l['right'];tot=sum(len(p.split()) for p in paras);best=None;acc=0
    for i in range(1,len(paras)):
        acc+=len(paras[i-1].split());d=abs(acc-tot*.5)
        if best is None or d<best[0]: best=(d,i)
    return paras[:best[1]],paras[best[1]:]
# ---------- DOCX ----------
d=Document()
sec=d.sections[0]
sec.page_width=Inches(5.5);sec.page_height=Inches(8.5)
sec.top_margin=Inches(.75);sec.bottom_margin=Inches(.8);sec.left_margin=Inches(.8);sec.right_margin=Inches(.55);sec.gutter=Inches(0)
st=d.styles['Normal'];st.font.name='EB Garamond';st.font.size=Pt(14)
st.paragraph_format.line_spacing=1.3;st.paragraph_format.space_after=Pt(8)
sec.different_first_page_header_footer=False
hp=sec.header.paragraphs[0];hp.text=TITLE.upper();hp.alignment=WD_ALIGN_PARAGRAPH.CENTER
for r in hp.runs: r.font.size=Pt(8);r.font.name='EB Garamond'
def para(t,size=None,bold=False,italic=False,align=None,after=None):
    p=d.add_paragraph();r=p.add_run(t);r.bold=bold;r.italic=italic
    if size:r.font.size=Pt(size)
    if align is not None:p.alignment=align
    if after is not None:p.paragraph_format.space_after=Pt(after)
    return p
C=WD_ALIGN_PARAGRAPH.CENTER
for _ in range(8):para('')
para(TITLE,28,True,align=C);para(SUB,13,italic=True,align=C);para('');para(AUTHOR.upper(),15,align=C)
d.add_page_break()
para('© 2026 '+AUTHOR+'. Tous droits réservés.',10)
para('Première édition, 2026. Publié de manière indépendante.',10)
d.add_page_break()
para('Avant les lettres',17,True,align=C)
for t in ["Ce livre n’est pas une histoire que l’on lit d’une traite. Ce sont quatre-vingts lettres, écrites par un chien qui n’est plus là, à celui ou celle qui l’a aimé.","Le chien n’a pas de nom, pas de race, pas de couleur de poil. Et la personne à qui il écrit n’a ni âge, ni visage. C’est voulu : ces pages sont à vous.","Chaque lettre tient sur deux pages. Lisez-en une, ou deux, ou dix. Vous n’avez pas à aller vite."]: para(t)
for (pn,pt,a,b,ep) in PARTS:
    d.add_page_break();para('');para('');para('');para(pn.upper(),11,align=C);para(pt,30,True,align=C);para(f'Lettres {a} à {b}',12,italic=True,align=C)
    d.add_page_break();para('');para('');para('');para('');para(typo(ep),15,italic=True,align=C)
    for n in range(a,b+1):
        l=L[n];lp,rp=balance(l)
        d.add_page_break()
        para(f'LETTRE #{n}',10,True,after=0);h=para(l['title'],17,True)
        for p in lp:para(p)
        d.add_page_break()
        for p in rp:para(p)
        para(l['close'],15,italic=True)
        svg=cairosvg.svg2png(url=f'../art/{art.icon_for(n)}.svg',output_width=150,background_color='white')
        pp=d.add_paragraph();pp.alignment=C;pp.add_run().add_picture(io.BytesIO(svg),width=Inches(.5))
d.add_page_break();para('Si ta peine est trop lourde',17,True,align=C)
para("Perdre un animal que l’on aime est un vrai deuil. Parle-en à quelqu’un de proche, à ton vétérinaire, à un médecin ou à un psychologue.")
para("En France, le 3114 est le numéro national de prévention du suicide : gratuit, 24 h/24 et 7 j/7. En cas de danger immédiat : 15 ou 112.")
d.add_page_break();para('Merci',17,True,align=C);para("Merci d’avoir lu ces lettres jusqu’au bout.")
para("À propos de l’autrice",14,True);para("Ysaline Corbier écrit des textes courts, tendres et sincères pour celles et ceux qui ont aimé un animal.")
d.save('../out/livre_editable.docx')
# ---------- EPUB ----------
from ebooklib import epub
b=epub.EpubBook();b.set_identifier('de-la-haut-je-t-ecris');b.set_title(TITLE);b.set_language('fr');b.add_author(AUTHOR)
css=epub.EpubItem(uid='css',file_name='style.css',media_type='text/css',content='body{font-family:serif;line-height:1.5}h1,h2,h3{text-align:center}p{text-indent:0;margin:0 0 .8em}.c{font-style:italic;margin-top:1.2em}.v{text-align:center}.ep{text-align:center;font-style:italic;margin-top:30%}.no{text-align:center;font-size:.8em;letter-spacing:.15em;text-transform:uppercase}')
b.add_item(css)
cov=open('../out/couverture_kindle.jpg','rb').read();b.set_cover('cover.jpg',cov)
chs=[];
def ch(fn,title,body):
    c=epub.EpubHtml(title=title,file_name=fn,lang='fr');c.content=f'<html><body>{body}</body></html>';c.add_item(css);b.add_item(c);chs.append(c);return c
ch('title.xhtml','Titre',f'<h1 style="margin-top:20%">{TITLE}</h1><p class="v"><i>{SUB}</i></p><p class="v">{AUTHOR}</p><p class="v" style="margin-top:3em;font-size:.8em">© 2026 {AUTHOR}. Tous droits réservés.</p>')
ch('avant.xhtml','Avant les lettres','<h2>Avant les lettres</h2><p>Ce livre n’est pas une histoire que l’on lit d’une traite. Ce sont quatre-vingts lettres, écrites par un chien qui n’est plus là, à celui ou celle qui l’a aimé.</p><p>Le chien n’a pas de nom, pas de race, pas de couleur de poil. Et la personne à qui il écrit n’a ni âge, ni visage. C’est voulu : ces pages sont à vous.</p><p>Lisez-en une, ou deux, ou dix. Vous n’avez pas à aller vite.</p>')
toc=[];spine=['nav'] if False else []
for (pn,pt,a,bb,ep) in PARTS:
    c=ch(f'part{a}.xhtml',f'{pn} — {pt}',f'<h1 style="margin-top:20%">{pt}</h1><p class="v"><i>{pn} · Lettres {a} à {bb}</i></p><p class="ep">{typo(ep)}</p>')
    sub=[]
    for n in range(a,bb+1):
        l=L[n];body=f'<p class="no">Lettre #{n}</p><h2>{l["title"]}</h2>'+''.join(f'<p>{p}</p>' for p in l['left']+l['right'])+f'<p class="c">{l["close"]}</p>'
        sub.append(ch(f'l{n}.xhtml',f'{n}. {l["title"]}',body))
    toc.append((epub.Section(f'{pn} — {pt}',c.file_name),[ (s) for s in [c]+sub]))
ch('aide.xhtml','Si ta peine est trop lourde','<h2>Si ta peine est trop lourde</h2><p>Perdre un animal que l’on aime est un vrai deuil. Parle-en à quelqu’un de proche, à ton vétérinaire, à un médecin ou à un psychologue.</p><p>En France, le <b>3114</b> est le numéro national de prévention du suicide : gratuit, 24 h/24 et 7 j/7. En cas de danger immédiat : 15 ou 112.</p>')
ch('merci.xhtml','Merci','<h2>Merci</h2><p>Merci d’avoir lu ces lettres jusqu’au bout.</p><h3>À propos de l’autrice</h3><p>Ysaline Corbier écrit des textes courts, tendres et sincères pour celles et ceux qui ont aimé un animal.</p><p><i>Si ces lettres t’ont fait du bien, un avis sur Amazon aidera d’autres personnes à les trouver. Merci.</i></p>')
b.toc=[(epub.Section(p),[c for c in chs if c.file_name.startswith('l') and a<=int(c.file_name[1:-6] or 0)<=bb] if False else [c for c in chs if c.file_name.startswith('l') and c.file_name[1:-6].isdigit() and a<=int(c.file_name[1:-6])<=bb]) for (pn,pt,a,bb,ep),p in [(x,f'{x[0]} — {x[1]}') for x in PARTS]]
b.add_item(epub.EpubNcx());b.add_item(epub.EpubNav())
b.spine=['cover','nav']+chs
epub.write_epub('../out/livre_kindle.epub',b)
print('ok')
