import subprocess,os
exec(open('cover.py').read().split('# front 5.5x8.5')[0])
FR='../art/cover_img25.jpg'; BK='../art/cover_img24.jpg'; SP='#3b2d5c'; TXT='#241b3f'
def bg(img,w,h): return f'<div style="position:absolute;inset:0;background:url({img}) center/cover no-repeat"></div>'
def front2(w,h,s=1.0,pad=0.0):
    # pad = bleed offset on the right side only matters for centering; keep text centered on trim area
    return bg(FR,w,h)+f'''
<div style="position:absolute;left:{w*0.06}in;right:{w*0.06+pad}in;top:{h*0.055}in;text-align:center;color:{TXT}">
 <div style="font-size:{50*s}pt;font-weight:bold;line-height:1.05;text-shadow:0 0 {10*s}pt rgba(255,240,225,.55)">De là-haut,<br>je t’écris</div>
 <div style="width:{1.0*s}in;border-top:1.4pt solid {TXT};margin:{0.2*s}in auto"></div>
 <div style="font-style:italic;font-size:{17*s}pt;line-height:1.3;text-shadow:0 0 {8*s}pt rgba(255,240,225,.6)">80 lettres d’un chien<br>à celui qui l’a aimé</div></div>
<div style="position:absolute;left:0;right:{pad}in;bottom:{h*0.045}in;text-align:center;font-size:{17*s}pt;letter-spacing:{4*s}pt;color:#fbf1de">YSALINE CORBIER</div>'''
def back2(w,h,s=1.0,l=0.6,r=0.6):
    return bg(BK,w,h)+f'''
<div style="position:absolute;left:{l}in;right:{r}in;top:{h*0.08}in;background:rgba(255,248,236,.82);border-radius:{0.08*s}in;padding:{0.3*s}in {0.3*s}in;color:{TXT};font-size:{12*s}pt;line-height:1.45;text-align:center">
<div style="font-size:{15.5*s}pt;font-style:italic;margin-bottom:{0.18*s}in">« Je te laisse le croire, c’est une belle histoire. »</div>{BLURB}</div>'''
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
inner=f'<div style="position:absolute;left:0;top:0;width:{PW}in;height:{H}in;overflow:hidden"><div style="position:relative;width:{PW}in;height:{H}in">{back2(PW,H,1.0,0.6,0.5)}</div></div>'
inner+=f'<div style="position:absolute;left:{PW}in;top:0;width:{SPINE}in;height:{H}in;background:{SP}"><div style="position:absolute;left:50%;top:50%;width:{H-1}in;height:{SPINE}in;line-height:{SPINE}in;margin-left:{-(H-1)/2}in;margin-top:{-SPINE/2}in;transform:rotate(90deg);text-align:center;color:#fbf1de;font-size:13pt;white-space:nowrap">De là-haut, je t’écris &nbsp;·&nbsp; <span style="letter-spacing:2pt">YSALINE CORBIER</span></div></div>'
inner+=f'<div style="position:absolute;left:{PW+SPINE}in;top:0;width:{PW}in;height:{H}in;overflow:hidden"><div style="position:relative;width:{PW}in;height:{H}in">{front2(PW,H,1.0,0.125)}</div></div>'
page(W,H,inner,'cw.html'); pdf('cw.html','../out/couverture_complete_brouillon.pdf')
for f in ('cf','cb','ck','cw'): os.remove(f+'.html')
