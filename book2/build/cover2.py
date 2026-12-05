import subprocess,os
exec(open('cover.py').read().split('# front 5.5x8.5')[0])
BLURB=("Tu l’as aimé. Il t’a aimé, à sa façon : en silence, en diagonale, en clignant des yeux. Et maintenant qu’il n’est plus là, il a encore des choses à te dire.<br><br>"
"Quatre-vingts lettres, écrites depuis un rebord de fenêtre par un chat à celui qui l’a aimé&nbsp;: la boîte à grille, le fauteuil conquis, les matins à cinq heures, la dernière nuit… et ce qu’il voit d’ici.<br><br>"
"Un livre à lire lentement, une lettre à la fois. À garder, à offrir, à relire les soirs où la maison est trop silencieuse.")
FR='../art/cover_front.jpg'; BK='../art/cover_back.jpg'; SP='#3b2d5c'; TXT='#241b3f'
def bg(img,w,h): return f'<div style="position:absolute;inset:0;background:url({img}) center/cover no-repeat"></div>'
def front2(w,h,s=1.0,pad=0.0):
    # pad = bleed offset on the right side only matters for centering; keep text centered on trim area
    return bg(FR,w,h)+f'''
<div style="position:absolute;left:{w*0.15}in;right:{w*0.04+pad}in;top:{h*0.05}in;text-align:center;color:{TXT}">
 <div style="font-size:{44*s}pt;font-weight:bold;line-height:1.05;text-shadow:0 0 {10*s}pt rgba(255,240,225,.55)">Sur le rebord<br>du ciel,<br>je&nbsp;t’écris</div>
 <div style="width:{1.0*s}in;border-top:1.4pt solid {TXT};margin:{0.2*s}in auto"></div>
 <div style="font-style:italic;font-size:{17*s}pt;line-height:1.3;text-shadow:0 0 {8*s}pt rgba(255,240,225,.6)">80 lettres d’un chat<br>à celui qui l’a aimé</div></div>
<div style="position:absolute;left:0;right:{pad}in;bottom:{h*0.045}in;text-align:center;font-size:{17*s}pt;letter-spacing:{4*s}pt;color:#fbf1de">YSALINE CORBIER</div>'''
def back2(w,h,s=1.0,l=1.2,r=0.55):
    return bg(BK,w,h)+f'''
<div style="position:absolute;left:{l}in;right:{r}in;top:{h*0.08}in;color:#1c1433;text-shadow:0 0 {6*s}pt rgba(255,240,225,.45);font-size:{12*s}pt;line-height:1.45;text-align:center">
<div style="font-size:{15.5*s}pt;font-style:italic;margin-bottom:{0.18*s}in">« Tu crois m’avoir choisi. Je te laisse le croire. »</div>{BLURB}</div>'''
def pdf(html,out): subprocess.run(['python3','-c',f"from weasyprint import HTML;HTML('{html}',base_url='.').write_pdf('{out}')"],check=True)
# 1 separate trim pages
page(5.5,8.5,front2(5.5,8.5),'cf.html'); pdf('cf.html','../out/couverture_avant_5.5x8.5.pdf')
page(5.5,8.5,back2(5.5,8.5),'cb.html'); pdf('cb.html','../out/couverture_arriere_5.5x8.5.pdf')
for o in ('avant','arriere'): subprocess.run(f'pdftoppm -png -r 300 -singlefile ../out/couverture_{o}_5.5x8.5.pdf ../out/couverture_{o}_5.5x8.5',shell=True,check=True)
# 2 Kindle
page(6.25,10,front2(6.25,10,1.12),'ck.html'); pdf('ck.html','cover_kindle.pdf')
subprocess.run('pdftoppm -jpeg -jpegopt quality=92 -scale-to-x 1600 -scale-to-y 2560 -singlefile cover_kindle.pdf ../out/couverture_kindle',shell=True,check=True)
# 3 wrap
W=0.125+5.5+SPINE+5.5+0.125; H=8.75; PW=5.625
inner=f'<div style="position:absolute;left:0;top:0;width:{PW}in;height:{H}in;overflow:hidden"><div style="position:relative;width:{PW}in;height:{H}in">{back2(PW,H,1.0,1.2,0.5)}</div></div>'
inner+=f'<div style="position:absolute;left:{PW}in;top:0;width:{SPINE}in;height:{H}in;background:{SP}"><div style="position:absolute;left:50%;top:50%;width:{H-1}in;height:{SPINE}in;line-height:{SPINE}in;margin-left:{-(H-1)/2}in;margin-top:{-SPINE/2}in;transform:rotate(90deg);text-align:center;color:#fbf1de;font-size:13pt;white-space:nowrap">Sur le rebord du ciel, je t’écris &nbsp;·&nbsp; <span style="letter-spacing:2pt">YSALINE CORBIER</span></div></div>'
inner+=f'<div style="position:absolute;left:{PW+SPINE}in;top:0;width:{PW}in;height:{H}in;overflow:hidden"><div style="position:relative;width:{PW}in;height:{H}in">{front2(PW,H,1.0,0.125)}</div></div>'
page(W,H,inner,'cw.html'); pdf('cw.html','../out/couverture_complete_brouillon.pdf')
for f in ('cf','cb','ck','cw'): os.remove(f+'.html')
