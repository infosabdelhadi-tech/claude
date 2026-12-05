import sys,subprocess,os
sys.path.insert(0,'../build')
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import quotes
D='/usr/share/fonts/opentype/ebgaramond/'
W,H=1080,1920
P={81:"Ce n’était pas « qu’un chien ». C’était tout ton quotidien.",82:"Si tu pleures pour lui, c’est qu’il t’a bien aimé. Et que tu l’as bien aimé.",83:"Un chien ne compte pas les jours. Il compte les fois où tu es rentré.",85:"Dire son nom à voix haute, c’est encore lui parler.",86:"Le silence de la maison est plein de lui.",87:"Il n’y a pas de bonne durée pour un deuil. Il y a ta durée.",88:"Garder sa laisse, ce n’est pas s’accrocher. C’est se souvenir.",89:"Les « et si… » n’ont jamais de réponse. Les souvenirs, si.",90:"Il t’a aimé sans condition. Aime-toi un peu pour lui.",91:"Pleurer un chien, c’est pleurer un ami qui ne t’a jamais trahi.",92:"Ses pas ne résonnent plus. Son amour, si.",93:"Tu n’as pas à aller mieux aujourd’hui.",94:"La plus belle preuve d’amour est parfois la plus difficile.",96:"Il n’a pas eu une vie de chien. Il a eu une vie avec toi.",97:"Ton chagrin est à la taille de son amour.",98:"Chaque poil blanc est une promenade de plus.",99:"Il t’attendait derrière la porte. Il t’attend peut-être encore, autrement.",100:"Si tu l’as aimé, tu as déjà tout bien fait."}
L=[quotes.Q[54].replace("'","’"),quotes.Q[68].replace("'","’")]+[P[k] for k in sorted(P)]
assert len(L)==20
def nb(t):
    import re
    t=re.sub(r'«\s*','« ',t);t=re.sub(r'\s*»',' »',t);t=re.sub(r'\s+([?!;:])',' \\1',t);return t
f=ImageFont.truetype(D+'EBGaramond12-Italic.otf',84); fr=ImageFont.truetype(D+'EBGaramond12-Regular.otf',40); fs=ImageFont.truetype(D+'EBGaramond12-Regular.otf',32)
def wrap(d,t):
    out=[];cur=''
    for w in t.split(' '):
        x=(cur+' '+w).strip()
        if d.textlength(x.replace(' ',' '),font=f)<=860: cur=x
        else: out.append(cur);cur=w
    out.append(cur);return out
for i,t in enumerate(L,1):
    ov=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(ov)
    ls=wrap(d,nb(t));lh=118;y=250
    glow=Image.new('RGBA',(W,H),(0,0,0,0));g=ImageDraw.Draw(glow)
    for l in ls:
        l2=l.replace(' ',' ');w=d.textlength(l2,font=f)
        g.text(((W-w)/2,y),l2,font=f,fill=(255,243,228,255),stroke_width=8,stroke_fill=(255,243,228,255))
        y+=lh
    glow=glow.filter(ImageFilter.GaussianBlur(14));ov.alpha_composite(glow)
    d=ImageDraw.Draw(ov);y=250
    for l in ls:
        l2=l.replace(' ',' ');w=d.textlength(l2,font=f);d.text(((W-w)/2,y),l2,font=f,fill=(36,27,63,255));y+=lh
    ov.save('ov.png')
    ov2=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(ov2)
    a='DE LÀ-HAUT, JE T’ÉCRIS';b='YSALINE CORBIER'
    d.text(((W-d.textlength(a,font=fr))/2-0,H-250),a,font=fr,fill=(251,241,222,255))
    d.text(((W-d.textlength(b,font=fs))/2,H-190),b,font=fs,fill=(251,241,222,255))
    ov2.save('ov2.png')
    bgi='../art/cover_img25.jpg' if i%2 else '../art/cover_img24.jpg'
    fc=("[0:v]scale=1296:-1,crop=1080:1920:'(iw-1080)/2+(t-5)*6':'(ih-1920)*(1-t/10)',setsar=1[b];"
        "[1:v]format=rgba,fade=t=in:st=0.7:d=1.2:alpha=1[t];"
        "[2:v]format=rgba,fade=t=in:st=3:d=1:alpha=1[a];"
        "[b][t]overlay[x];[x][a]overlay,fade=t=in:st=0:d=0.5,fade=t=out:st=9.5:d=0.5,format=yuv420p")
    subprocess.run(['ffmpeg','-y','-loglevel','error','-loop','1','-t','10','-framerate','30','-i',bgi,'-loop','1','-t','10','-framerate','30','-i','ov.png','-loop','1','-t','10','-framerate','30','-i','ov2.png','-filter_complex',fc,'-r','30','-c:v','libx264','-crf','18',f'reels/video_{i:02d}.mp4'],check=True)
os.remove('ov.png');os.remove('ov2.png')
open('reels/phrases.txt','w',encoding='utf8').write('\n'.join(f'{i:02d}. {t}' for i,t in enumerate(L,1)))
