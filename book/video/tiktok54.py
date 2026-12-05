import sys,subprocess,os
sys.path.insert(0,'../build')
from PIL import Image,ImageDraw,ImageFont
import cairosvg,io
from content import typo
W,H=1080,1920; BG=(239,230,214); INK=(47,58,69)
D='/usr/share/fonts/opentype/ebgaramond/'
def F(n,s): return ImageFont.truetype(D+n,s)
R,I,B=F('EBGaramond12-Regular.otf',66),F('EBGaramond12-Italic.otf',66),F('EBGaramond12-Regular.otf',96)
def wrap(d,t,f,mw):
    out=[];cur=''
    for w in t.split(' '):
        x=(cur+' '+w).strip()
        if d.textlength(x,font=f)<=mw: cur=x
        else: out.append(cur);cur=w
    out.append(cur);return out
def card(lines_spec,name,cloud=False):
    im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
    blocks=[]
    for t,f,gap in lines_spec:
        ls=wrap(d,typo(t).replace(' ',' ').replace(' ',' '),f,W-220)
        blocks.append((ls,f,gap))
    lh=lambda f:int(f.size*1.35)
    tot=sum(len(ls)*lh(f)+g for ls,f,g in blocks)
    y=(H-tot)//2
    if cloud:
        c=Image.open(io.BytesIO(cairosvg.svg2png(url='../art/cloud.svg',output_width=300))).convert('RGBA')
        im.paste(c,((W-300)//2,y-380),c)
    for ls,f,g in blocks:
        for l in ls:
            w=d.textlength(l,font=f);d.text(((W-w)/2,y),l,font=f,fill=INK,stroke_width=(2 if f.size==96 else 0),stroke_fill=INK);y+=lh(f)
        y+=g
    d.text((W//2-190,H-170),'DE LÀ-HAUT, JE T’ÉCRIS',font=F('EBGaramond12-Regular.otf',34),fill=(120,120,120))
    im.save(name)
S=[
 ([("Lettre #54",I,20),("Ce n’est pas ta faute",B,0)],3.5),
 ([("Je sais ce que tu te répètes, parfois tout bas, parfois dans ta tête.",R,40),("Les mêmes questions, en boucle.",I,0)],6),
 ([("Aurais-tu dû voir plus tôt ?",R,20),("Aurais-tu dû agir autrement ?",R,20),("Aurais-tu dû attendre, ou décider plus vite ?",R,0)],6.5),
 ([("Je les entends d’ici, ces questions.",R,20),("Elles montent jusqu’à moi comme de la fumée.",I,0)],5.5),
 ([("Alors laisse-moi te répondre, une fois pour toutes, avec la seule autorité que j’ai :",R,20),("celle de quelqu’un qui t’aimait.",I,0)],7),
 ([("Tu as fait de ton mieux avec ce que tu savais à ce moment-là.",R,30),("Personne ne peut demander davantage.",I,0)],7),
 ([("La culpabilité, c’est souvent de l’amour qui ne sait plus où aller.",I,0)],6),
 ([("Dépose-la ici, dans mes pattes.",R,30),("Elle est trop lourde pour tes bras, et moi, j’ai appris à porter des choses bien plus lourdes.",R,0)],8),
 ([("Je la garde.",B,0)],4.5),
 ([("De là-haut,",B,0),("je t’écris",B,40),("80 lettres d’un chien",I,0),("à celui qui l’a aimé",I,40),("YSALINE CORBIER",R,0)],5),
]
fade=0.6;parts=[]
for i,(sp,dur) in enumerate(S):
    card(sp,f's{i}.png',cloud=(i==len(S)-1))
    subprocess.run(['ffmpeg','-y','-loglevel','error','-loop','1','-i',f's{i}.png','-t',str(dur),'-vf',f'fade=t=in:st=0:d={fade},fade=t=out:st={dur-fade}:d={fade},fps=30,format=yuv420p','-c:v','libx264','-crf','18',f'v{i}.mp4'],check=True)
    parts.append(f'v{i}.mp4')
open('list.txt','w').write(''.join(f"file '{p}'\n" for p in parts))
subprocess.run('ffmpeg -y -loglevel error -f concat -i list.txt -c copy lettre54_tiktok.mp4',shell=True,check=True)
for p in parts+[f's{i}.png' for i in range(len(S))]+['list.txt']: os.remove(p)
