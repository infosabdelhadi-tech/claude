import art,content,subprocess
from content import TITLE,SUB,AUTHOR
PAGES=188; SPINE=PAGES*0.0025
BG='#efe6d6'; INK='#2f3a45'
def front_inner(w_in,h_in,scale=1.0):
    s=scale
    return f'''<div style="position:absolute;inset:0;background:{BG}"></div>
<div style="position:absolute;left:0;right:0;top:{h_in*0.09}in;text-align:center;font-size:{12*s}pt;letter-spacing:{4*s}pt;color:{INK}">· LETTRES ·</div>
<img src="../art/cloud.svg" style="position:absolute;left:{w_in*0.5-0.9*s}in;top:{h_in*0.17}in;width:{1.8*s}in">
<div style="position:absolute;left:{w_in*0.08}in;right:{w_in*0.08}in;top:{h_in*0.34}in;text-align:center;color:{INK}">
 <div style="font-size:{44*s}pt;font-weight:bold;line-height:1.08">De là-haut,<br>je t’écris</div>
 <div style="width:{0.9*s}in;border-top:1.2pt solid {INK};margin:{0.25*s}in auto"></div>
 <div style="font-style:italic;font-size:{17*s}pt;line-height:1.3">80 lettres d’un chien<br>à celui qui l’a aimé</div></div>
<img src="../art/paw.svg" style="position:absolute;left:{w_in*0.5-0.3*s}in;top:{h_in*0.70}in;width:{0.6*s}in">
<div style="position:absolute;left:0;right:0;bottom:{h_in*0.07}in;text-align:center;font-size:{17*s}pt;letter-spacing:{4*s}pt;color:{INK}">YSALINE CORBIER</div>'''
FONT="@font-face{font-family:'EB Garamond';src:url('file:///usr/share/fonts/opentype/ebgaramond/EBGaramond12-Regular.otf')} @font-face{font-family:'EB Garamond';font-weight:bold;src:url('file:///usr/share/fonts/opentype/ebgaramond/EBGaramond12-Bold.otf')} @font-face{font-family:'EB Garamond';font-style:italic;src:url('file:///usr/share/fonts/opentype/ebgaramond/EBGaramond12-Italic.otf')} html{font-family:'EB Garamond'} body{margin:0}"
def page(w,h,inner,name):
    open(name,'w',encoding='utf8').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>@page{{size:{w}in {h}in;margin:0}}{FONT}.pg{{position:relative;width:{w}in;height:{h}in;overflow:hidden}}</style></head><body><div class="pg">{inner}</div></body></html>')
BLURB=("Tu l’as aimé. Il t’a aimé. Et maintenant qu’il n’est plus là, il a encore des choses à te dire.<br><br>"
"Quatre-vingts lettres, d’un chien à celui qui l’a aimé&nbsp;: la première nuit, les dimanches de pluie, la salle d’attente, le dernier regard… et ce qu’il voit d’ici.<br><br>"
"Un livre à lire lentement, une lettre à la fois. À garder, à offrir, à relire les soirs où le silence est trop grand.")
def back(w,h,s=1):
    return f'''<div style="position:absolute;inset:0;background:{BG}"></div>
<div style="position:absolute;left:{w*0.12}in;right:{w*0.12}in;top:{h*0.12}in;color:{INK};font-size:{12.5*s}pt;line-height:1.45;text-align:center">
<div style="font-size:{17*s}pt;font-style:italic;margin-bottom:{0.25*s}in">« Je te laisse le croire, c’est une belle histoire. »</div>{BLURB}</div>'''
# front 5.5x8.5 (trim) / Kindle
page(6.25,10,front_inner(6.25,10,1.12),'cover_kindle.html')
subprocess.run(['python3','-c',"from weasyprint import HTML;HTML('cover_kindle.html',base_url='.').write_pdf('cover_kindle.pdf')"],check=True)
subprocess.run('pdftoppm -jpeg -jpegopt quality=92 -scale-to-x 1600 -scale-to-y 2560 -singlefile cover_kindle.pdf ../out/couverture_kindle',shell=True,check=True)
# print wrap
W=0.125+5.5+SPINE+5.5+0.125; H=8.75
inner=f'<div style="position:absolute;left:0;top:0;width:{0.125+5.5}in;height:{H}in;overflow:hidden">{back(5.625,H)}</div>'
inner+=f'<div style="position:absolute;left:{0.125+5.5+SPINE}in;top:0;width:{5.5+0.125}in;height:{H}in;overflow:hidden"><div style="position:relative;width:{5.625}in;height:{H}in">{front_inner(5.5,H)}</div></div>'
inner+=f'<div style="position:absolute;left:{0.125+5.5}in;top:0;width:{SPINE}in;height:{H}in;background:{BG};"><div style="position:absolute;left:50%;top:50%;width:{H-1}in;height:{SPINE}in;line-height:{SPINE}in;margin-left:{-(H-1)/2}in;margin-top:{-SPINE/2}in;transform:rotate(90deg);text-align:center;color:{INK};font-size:13pt;white-space:nowrap">De là-haut, je t’écris &nbsp;·&nbsp; <span style="letter-spacing:2pt">YSALINE CORBIER</span></div></div>'
inner+=f'<div style="position:absolute;left:{5.625-2.3-0.4}in;bottom:0.625in;width:2in;height:1.2in;background:#fff"></div>'
page(W,H,inner,'cover_wrap.html')
subprocess.run(['python3','-c',"from weasyprint import HTML;HTML('cover_wrap.html',base_url='.').write_pdf('../out/couverture_complete_brouillon.pdf')"],check=True)
print('spine in',round(SPINE,3),'wrap',round(W,3),'x',H)
