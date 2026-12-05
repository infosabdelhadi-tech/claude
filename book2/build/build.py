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
.qt{{position:absolute;left:0.25in;right:0.25in;bottom:0;text-align:center;font-style:italic;font-size:1.05em;line-height:1.4;padding-top:0.8em;border-top:0.5pt solid #999;color:#333;}} .vigwrap{{text-align:center;margin-top:1.6em}}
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
INTRO={"Première partie":"Un chat ne dit presque rien, et pourtant il dit tout. Voici ce que je n’ai jamais dit.","Deuxième partie":"Les jours ordinaires sont ceux qu’on regrette le plus. Je te les rends, un à un.","Troisième partie":"Le temps a commencé à marcher plus doucement. Nous avons marché avec lui, jusqu’au seuil.","Quatrième partie":"Ces lettres sont les plus difficiles. Lis-les quand tu le peux, ou ne les lis pas.","Cinquième partie":"La vie continue, autrement. Je continue de t’écrire, et toi, de vivre."}
def letter(n):
    l=L[n]
    h=f'<div class="letterL" id="l{n}"><div class="lh"><span class="no">Lettre&nbsp;#{n}</span><h2>{l["title"]}</h2></div>'
    h+=''.join(f'<p>{p}</p>' for p in l['left']+l['right'])
    h+=f'<p class="close">{l["close"]}</p>'
    import quotes
    h+=f'<div class="qt">«\u00a0{typo(quotes.Q[n])}\u00a0»</div>'
    return h+'</div>'
def build():
    B=[]
    B.append(f'<div class="pgR"><div class="ht">{esc(TITLE)}</div></div>')
    B.append('<div class="pgL"></div>')
    B.append(f'<div class="pgR tt"><h1>{esc(TITLE)}</h1><div class="sub">{esc(SUB)}</div><div class="au">{AUTHOR}</div></div>')
    B.append(f'<div class="pgL sm small" style="padding-top:5.2in"><p>© 2026 {AUTHOR}. Tous droits réservés.</p><p>Aucune partie de ce livre ne peut être reproduite sans l’autorisation écrite de l’autrice, sauf brèves citations dans un article ou une critique.</p><p>Ce livre est une œuvre littéraire. Le chat qui écrit n’a ni nom ni race&nbsp;: c’est le tien.</p><p>Première édition, 2026. Publié de manière indépendante.</p><p>ISBN&nbsp;: 9798149036844</p></div>')
    B.append('<div class="pgR center" style="padding-top:2.6in"><p style="text-align:center;font-style:italic;font-size:16pt">Pour</p><div style="width:2.6in;margin:.5in auto 0;border-bottom:0.8pt solid #444;height:.1in"></div><p style="text-align:center;margin-top:.8in;font-style:italic">et pour tous ceux qui attendent encore<br>un pas derrière la porte.</p></div>')
    B.append('<div class="pgL center"><div style="margin-top:.9in;text-align:center;font-style:italic">Son nom, et sa photo</div><div class="frame"></div><p class="center" style="font-style:italic;font-size:11pt">Colle ici une photo, ou dessine-le.</p></div>')
    B.append('<div class="pgR"><h3 class="sec">Avant les lettres</h3>'
      '<p>Ce livre n’est pas une histoire que l’on lit d’une traite. Ce sont quatre-vingts lettres, écrites par un chat qui n’est plus là, à celui ou celle qui l’a aimé.</p>'
      '<p>Le chat n’a pas de nom, pas de race, pas de couleur de poil. Et la personne à qui il écrit n’a ni âge, ni visage. C’est voulu&nbsp;: ces pages sont à toi. Mets-y le nom que tu murmures encore dans la maison.</p>'
      '<p>Chaque lettre tient sur deux pages. Lis-en une, ou deux, ou dix. Pose le livre quand il le faut. Tu n’as pas à aller vite.</p>'
      '<p>Chaque histoire est différente. Certaines lettres racontent une fin accompagnée&nbsp;; si la tienne n’a pas été ainsi, ou si tu n’as pas pu être là, passe celles qui ne te parlent pas, ou commence par la 49 et la 60.</p>'
      '<p>Il n’y a rien à réussir ici. Seulement quelqu’un qui t’écrit.</p></div>')
    # TOC
    t='<div class="pgL"><h3 class="sec" style="margin-bottom:.15in">Les lettres</h3><div class="toc">'
    for (pn,ptitle,a,b,ep) in PARTS:
        t+=f'<div class="part">{pn} — {ptitle}</div>'
        for n in range(a,b+1):
            t+=f'<div class="row"><a href="#l{n}">{n}. {L[n]["title"]}</a></div>'
    t+='</div></div>'
    B.append(t)
    for (pn,ptitle,a,b,ep) in PARTS:
        B.append(f'<div class="pgL opL"><div class="pn">{pn}</div><h1>{ptitle}</h1><div class="rg">Lettres {a} à {b}</div><p style="font-style:italic;text-align:center;font-size:12pt;margin:.5in .3in 0">{typo(INTRO[pn])}</p></div>')
        B.append(f'<div class="pgR opR">{typo(ep)}</div>')
        for n in range(a,b+1): B.append(letter(n))
    nl=int((6.95*72)/(FS*LH*1.15))-1
    def pg(title,lines,k): return f'<div class="pgL" style="page:num"><h3 class="sec">{title}</h3>'+''.join(f'<p style="margin:.1em 0;font-style:italic;font-size:11.5pt">{typo(x)}</p><div class="rule"></div>' for x in lines)+'<div class="rule"></div>'*k+'</div>'
    f1=["Son nom :","Arrivé(e) chez moi le :","Parti(e) le :","Ce qu’il ou elle aimait le plus :","Son endroit préféré :","Sa manie la plus drôle :","Le mot qu’il ou elle comprenait toujours :","Son odeur, je m’en souviens comme de :"]
    f2=["Le jour où…","Ce soir-là…","La fois où…"]
    f3=["Commence par une de ces phrases, ou par la tienne :","« Ce que je ne t’ai pas dit, c’est… »","« Si tu pouvais me voir aujourd’hui, tu verrais… »","« Merci d’avoir… »"]
    for ti,lines in (("Fiche souvenir",f1),("Nos trois souvenirs",f2),("Ta lettre à toi",f3)):
        k=max(0,nl-2*len(lines)-3)
        B.append(f'<div class="pgL" style="page:num"><h3 class="sec">{ti}</h3>'+''.join(f'<p style="margin:.1em 0;font-style:italic;font-size:11.5pt">{typo(x)}</p><div class="rule"></div>' for x in lines)+'<div class="rule"></div>'*k+'</div>')
        B.append('<div class="pgR" style="page:num">'+'<div class="rule"></div>'*nl+'</div>')
    B.append('<div class="pgL"><h3 class="sec">Si ta peine est trop lourde</h3>'
      '<p>Perdre un animal que l’on aime est un vrai deuil. Il n’y a pas de « bonne » durée, ni de « bonne » façon de le vivre.</p>'
      '<p>Parle-en à quelqu’un de proche, à ton vétérinaire, à ton médecin ou à un psychologue. Tu n’as pas à porter cela seul ou seule.</p><p>Ce livre ne remplace pas un accompagnement par un professionnel de santé.</p>'
      '<p>Si tu as des pensées sombres ou l’envie d’en finir, en France, le <b>3114</b> est le numéro national de prévention du suicide&nbsp;: gratuit, joignable 24&nbsp;h/24 et 7&nbsp;j/7. En cas de danger immédiat, appelle le <b>15</b> ou le <b>112</b>.</p></div>')
    B.append('<div class="pgR"><h3 class="sec">Merci</h3><p>Merci d’avoir lu ces lettres jusqu’au bout, lentement ou par morceaux.</p><p>Merci à celles et ceux qui ouvrent leur maison à un animal, le jour où il arrive et le jour où il part.</p>'
      '<h3 class="sec" style="margin-top:.5in;font-size:14pt">À propos de l’autrice</h3><p>Ysaline Corbier écrit des textes courts, tendres et sincères pour celles et ceux qui ont aimé un animal.</p>'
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
