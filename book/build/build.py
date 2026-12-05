import content,art,html,sys,os,subprocess
from content import *
L=load()
FS=float(os.environ.get('FS','14')); LH=float(os.environ.get('LH','1.5'))
def balance(l):
    paras=l['left']+l['right']
    tot=sum(len(p.split()) for p in paras)
    best=None;acc=0
    for i in range(1,len(paras)):
        acc+=len(paras[i-1].split())
        d=abs(acc-tot*0.5)
        if best is None or d<best[0]: best=(d,i)
    return paras[:best[1]],paras[best[1]:]
def vignette(n,w=0.5):
    return f'<img class="vig" src="../art/{art.icon_for(n)}.svg" style="width:{w}in">'
def esc(s): return html.escape(s,quote=False)
CSS=f"""
@font-face{{font-family:'EB Garamond';src:url('file:///usr/share/fonts/opentype/ebgaramond/EBGaramond12-Regular.otf');}}
@page{{size:5.5in 8.5in;margin:0.75in 0.55in 0.8in 0.8in;
  @top-center{{content:'';}} @bottom-center{{content:'';}}}}
@page:left{{margin-left:0.55in;margin-right:0.8in;}}
@page:right{{margin-left:0.8in;margin-right:0.55in;}}
@page letter{{@top-center{{content:"{esc(TITLE)}";font-family:'EB Garamond';font-size:8.5pt;letter-spacing:1.6pt;text-transform:lowercase;font-variant-caps:all-small-caps;color:#444;vertical-align:bottom;padding-bottom:12pt;}}
  @bottom-center{{content:counter(page);font-family:'EB Garamond';font-size:10pt;color:#444;vertical-align:top;padding-top:14pt;}}}}
@page num{{@bottom-center{{content:counter(page);font-family:'EB Garamond';font-size:10pt;color:#444;vertical-align:top;padding-top:14pt;}}}}
@page plain{{@top-center{{content:none}} @bottom-center{{content:none}}}}
html{{font-family:'EB Garamond',serif;font-size:{FS}pt;line-height:{LH};color:#1a1a1a;hyphens:manual;}}
body{{margin:0}}
p{{margin:0 0 0.7em 0;text-align:justify;orphans:2;widows:2;hyphens:auto}}
.pg{{page:plain;break-before:page}}
.pgL{{page:plain;break-before:left}} .pgR{{page:plain;break-before:right}}
.center{{text-align:center}}
.letterL{{page:letter;break-before:left}} .letterR{{page:letter;break-before:right}}
.lh{{margin:0 0 1.1em 0;text-align:left}}
.lh .no{{font-weight:bold;font-size:0.8em;letter-spacing:1.5pt;text-transform:uppercase;display:block;color:#555}}
.lh h2{{font-size:1.25em;font-weight:bold;margin:0.1em 0 0 0;line-height:1.2}}
.close{{margin-top:1.1em;text-align:left;font-style:italic;font-size:1.08em}}
.vigwrap{{text-align:center;margin-top:1.6em}}
.vig{{height:auto;}}
.ht{{margin-top:2.6in;font-size:20pt;letter-spacing:2pt;font-variant-caps:all-small-caps;text-transform:lowercase;text-align:center}}
.tt{{margin-top:1.6in;text-align:center}}
.tt h1{{font-size:28pt;font-weight:bold;line-height:1.15;margin:0 0 0.35em}}
.tt .sub{{font-style:italic;font-size:13pt;line-height:1.35}}
.tt .au{{margin-top:1.5in;font-size:15pt;letter-spacing:3pt;font-variant-caps:all-small-caps;text-transform:lowercase}}
.small{{font-size:9.5pt;line-height:1.45}}
.sm p{{text-align:left}}
h3.sec{{text-align:center;font-size:17pt;margin:0.2in 0 0.3in;font-weight:bold}}
.toc{{font-size:8.6pt;line-height:1.2}}
.toc .part{{font-weight:bold;margin:0.45em 0 0.1em;letter-spacing:.5pt}}
.toc .row{{display:block}}
.toc a{{text-decoration:none;color:inherit}}
.toc a::after{{content:leader('.') target-counter(attr(href),page);}}
.opL{{text-align:center;padding-top:2.3in}}
.opL .pn{{font-size:11pt;letter-spacing:3pt;text-transform:uppercase;color:#555}}
.opL h1{{font-size:30pt;margin:.2em 0 .25em;font-weight:bold}}
.opL .rg{{font-style:italic;color:#555}}
.opR{{text-align:center;padding-top:2.9in;font-style:italic;font-size:15pt;line-height:1.5;padding-left:.2in;padding-right:.2in}}
.rule{{border-bottom:0.6pt solid #888;height:{FS*LH*1.15}pt}}
.frame{{border:0.8pt solid #444;height:3.6in;margin:0.4in 0.3in 0.3in;}}
"""
import json
TIER=json.load(open('tier.json')) if os.path.exists('tier.json') else {}
SIZES={0:(2.1,1.6),1:(1.5,1.15),2:(1.0,0.8),3:None}
def letter(n):
    l=L[n]
    h=f'<div class="letterL" id="l{n}"><div class="lh"><span class="no">Lettre&nbsp;#{n}</span><h2>{l["title"]}</h2></div>'
    h+=''.join(f'<p>{p}</p>' for p in l['left']+l['right'])
    h+=f'<p class="close">{l["close"]}</p>'
    t=TIER.get(str(n),0)
    if SIZES[t] is None: h+=f'<div class="vigwrap">{vignette(n)}</div>'
    else:
        d='sitdog' if n%2 else 'headdog'
        h+=f'<div class="vigwrap" style="margin-top:1.0em"><img class="vig" src="../art/{d}.svg" style="width:{SIZES[t][0] if d=="sitdog" else SIZES[t][1]}in"></div>'
    return h+'</div>'
def build():
    B=[]
    B.append(f'<div class="pgR"><div class="ht">{esc(TITLE)}</div></div>')
    B.append('<div class="pgL"></div>')
    B.append(f'<div class="pgR tt"><h1>{esc(TITLE)}</h1><div class="sub">{esc(SUB)}</div><div class="au">{AUTHOR}</div></div>')
    B.append(f'<div class="pgL sm small" style="padding-top:5.2in"><p>© 2026 {AUTHOR}. Tous droits réservés.</p><p>Aucune partie de ce livre ne peut être reproduite sans l’autorisation écrite de l’autrice, sauf brèves citations dans un article ou une critique.</p><p>Ce livre est une œuvre littéraire. Le chien qui écrit n’a ni nom ni race&nbsp;: c’est le vôtre.</p><p>Illustrations originales de l’autrice.<br>Première édition, 2026. Publié de manière indépendante.</p></div>')
    B.append('<div class="pgR center" style="padding-top:2.6in"><p style="text-align:center;font-style:italic;font-size:16pt">Pour</p><div style="width:2.6in;margin:.5in auto 0;border-bottom:0.8pt solid #444;height:.1in"></div><p style="text-align:center;margin-top:.8in;font-style:italic">et pour tous ceux qui attendent encore<br>un pas derrière la porte.</p></div>')
    B.append('<div class="pgL center"><div style="margin-top:.9in;text-align:center;font-style:italic">Son nom, et sa photo</div><div class="frame"></div><p class="center" style="font-style:italic;font-size:11pt">Colle ici une photo, ou dessine-le.</p></div>')
    B.append('<div class="pgR"><h3 class="sec">Avant les lettres</h3>'
      '<p>Ce livre n’est pas une histoire que l’on lit d’une traite. Ce sont quatre-vingts lettres, écrites par un chien qui n’est plus là, à celui ou celle qui l’a aimé.</p>'
      '<p>Le chien n’a pas de nom, pas de race, pas de couleur de poil. Et la personne à qui il écrit n’a ni âge, ni visage. C’est voulu&nbsp;: ces pages sont à vous. Mettez-y le nom que vous murmurez encore dans la maison.</p>'
      '<p>Chaque lettre tient sur deux pages. Lisez-en une, ou deux, ou dix. Posez le livre quand il faut. Vous n’avez pas à aller vite.</p>'
      '<p>Il n’y a rien à réussir ici. Seulement quelqu’un qui vous écrit.</p></div>')
    # TOC
    t='<div class="pgL"><h3 class="sec" style="margin-bottom:.15in">Les lettres</h3><div class="toc">'
    for (pn,ptitle,a,b,ep) in PARTS:
        t+=f'<div class="part">{pn} — {ptitle}</div>'
        for n in range(a,b+1):
            t+=f'<div class="row"><a href="#l{n}">{n}. {L[n]["title"]}</a></div>'
    t+='</div></div>'
    B.append(t)
    for (pn,ptitle,a,b,ep) in PARTS:
        B.append(f'<div class="pgL opL"><div class="pn">{pn}</div><h1>{ptitle}</h1><div class="rg">Lettres {a} à {b}</div><div style="margin-top:.5in">{vignette(a,0.9)}</div></div>')
        B.append(f'<div class="pgR opR">{typo(ep)}</div>')
        for n in range(a,b+1): B.append(letter(n))
    prompts=["Écris-lui ce que tu n’as pas pu dire. Commence par son nom.","Raconte-lui un souvenir qui te fait sourire.","Dis-lui ce que sa présence t’a appris, et ce que tu emportes."]
    nl=int((6.95*72)/(FS*LH*1.15))-1
    for i,p in enumerate(prompts):
        B.append(f'<div class="pgL" style="page:num"><h3 class="sec">Ta lettre à toi</h3><p style="text-align:center;font-style:italic">{typo(p)}</p>'+'<div class="rule"></div>'*(nl-6)+'</div>')
        B.append('<div class="pgR" style="page:num">'+'<div class="rule"></div>'*nl+'</div>')
    B.append('<div class="pgL"><h3 class="sec">Si ta peine est trop lourde</h3>'
      '<p>Perdre un animal que l’on aime est un vrai deuil. Il n’y a pas de « bonne » durée, ni de « bonne » façon de le vivre.</p>'
      '<p>Parle-en à quelqu’un de proche, à ton vétérinaire, à un médecin ou à un psychologue. Tu n’as pas à porter cela seul.</p>'
      '<p>Si tu as des pensées sombres ou l’envie d’en finir, en France, le <b>3114</b> est le numéro national de prévention du suicide&nbsp;: gratuit, joignable 24&nbsp;h/24 et 7&nbsp;j/7. En cas de danger immédiat, appelle le <b>15</b> ou le <b>112</b>.</p></div>')
    B.append('<div class="pgR"><h3 class="sec">Merci</h3><p>Merci d’avoir lu ces lettres jusqu’au bout, lentement ou par morceaux.</p><p>Merci à celles et ceux qui ouvrent leur maison à un animal, le jour où il arrive et le jour où il part.</p>'
      '<h3 class="sec" style="margin-top:.5in;font-size:14pt">À propos de l’autrice</h3><p>Ysaline Corbier écrit des textes courts, tendres et sincères pour celles et ceux qui ont aimé un animal. <i>De là-haut, je t’écris</i> est son premier livre.</p>'
      '<p style="margin-top:.3in;font-style:italic">Si ces lettres t’ont fait du bien, un avis sur Amazon aidera d’autres personnes à les trouver. Merci.</p></div>')
    B.append('<div class="pgL"></div>')
    return ''.join(B)
html_doc=f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>{esc(TITLE)}</title><style>{CSS}</style></head><body>{build()}</body></html>'
open('book.html','w',encoding='utf8').write(html_doc)
from weasyprint import HTML
doc=HTML('book.html',base_url='.').render()
n=len(doc.pages)
if n%2: print("odd pages",n)
doc.write_pdf('../out/interieur.pdf')
print('pages',n)
