import sys,subprocess,os,re
sys.path.insert(0,'../build')
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from concurrent.futures import ThreadPoolExecutor
import quotes
D='/usr/share/fonts/opentype/ebgaramond/'
W,H=1080,1920
f=ImageFont.truetype(D+'EBGaramond12-Italic.otf',86); fT=ImageFont.truetype(D+'EBGaramond12-Regular.otf',108); fS=ImageFont.truetype(D+'EBGaramond12-Italic.otf',52); fA=ImageFont.truetype(D+'EBGaramond12-Regular.otf',46)
sel=[1,2,3,5,6,7,8,9,10,12,13,15,16,17,19,20,21,24,27,28,29,30,31,33,35,36,37,38,39,43,45,46,47,49,50,52,55,56,58,59,60,62,65,67,71,72,76,77,79,80]
L=[quotes.Q[k].replace("'","’") for k in sel[:48]]+["On ne perd jamais vraiment ce qu’on a aimé avec tout son cœur.","Un jour, tu repenseras à lui et tu sourieras avant de pleurer."]
assert len(L)==50
BOTTOM={3}  # photos where subject fills the top: put text at bottom
def nb(t):
    t=re.sub(r'«\s*','« ',t);t=re.sub(r'\s*»',' »',t);t=re.sub(r'\s+([?!;:])',' \\1',t);return t
def wrap(d,t,font,mw=860):
    out=[];cur=''
    for w in t.split(' '):
        x=(cur+' '+w).strip()
        if d.textlength(x.replace(' ',' '),font=font)<=mw: cur=x
        else: out.append(cur);cur=w
    out.append(cur);return out
def make(i):
    t=L[i-1]; ph=(i*7)%24+1
    d0=ImageDraw.Draw(Image.new('RGB',(1,1)))
    ls=wrap(d0,nb(t),f);lh=122;th=len(ls)*lh
    bottom=ph in BOTTOM; y0=(H-th-330) if bottom else 230
    ov=Image.new('RGBA',(W,H),(0,0,0,0))
    # scrim gradient
    sc=Image.new('RGBA',(W,H),(0,0,0,0));sd=ImageDraw.Draw(sc)
    ya,yb=(y0-180,H) if bottom else (0,y0+th+200)
    for yy in range(max(0,ya),min(H,yb)):
        p=(yy-ya)/(yb-ya); a=int(130*((p) if bottom else (1-p))) 
        sd.line([(0,yy),(W,yy)],fill=(25,12,40,max(0,a)))
    ov.alpha_composite(sc)
    sh=Image.new('RGBA',(W,H),(0,0,0,0));g=ImageDraw.Draw(sh);y=y0
    for l in ls:
        l2=l.replace(' ',' ');w=d0.textlength(l2,font=f);g.text(((W-w)/2+3,y+4),l2,font=f,fill=(0,0,0,200));y+=lh
    sh=sh.filter(ImageFilter.GaussianBlur(6));ov.alpha_composite(sh)
    d=ImageDraw.Draw(ov);y=y0
    for l in ls:
        l2=l.replace(' ',' ');w=d.textlength(l2,font=f);d.text(((W-w)/2,y),l2,font=f,fill=(255,245,230,255));y+=lh
    ov.save(f'/tmp/ov_{i}.png')
    en=Image.new('RGBA',(W,H),(30,18,50,110));d=ImageDraw.Draw(en)
    def c(txt,font,y,fill=(255,245,230,255)):
        w=d.textlength(txt,font=font);d.text(((W-w)/2,y),txt,font=font,fill=fill)
    c('De là-haut,',fT,720);c('je t’écris',fT,850);c('80 lettres d’un chien à celui qui l’a aimé',fS,1030);c('YSALINE CORBIER',fA,1150)
    en.save(f'/tmp/en_{i}.png')
    fc=("[0:v]scale=1296:-1,crop=1080:1920:'(iw-1080)/2+(t-10)*5':'(ih-1920)*(1-t/20)',setsar=1[b];"
        "[1:v]format=rgba,fade=t=in:st=0.8:d=1.2:alpha=1,fade=t=out:st=15:d=1:alpha=1[t];"
        "[2:v]format=rgba,fade=t=in:st=16:d=1.2:alpha=1[e];"
        "[b][t]overlay[x];[x][e]overlay,fade=t=in:st=0:d=0.6,fade=t=out:st=19.4:d=0.6,format=yuv420p")
    out=f'reels50/video_{i:02d}.mp4'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-loop','1','-t','20','-framerate','30','-i',f'images/photo_{ph:02d}.png','-loop','1','-t','20','-framerate','30','-i',f'/tmp/ov_{i}.png','-loop','1','-t','20','-framerate','30','-i',f'/tmp/en_{i}.png','-filter_complex',fc,'-r','30','-c:v','libx264','-preset','veryfast','-crf','20',out],check=True)
    os.remove(f'/tmp/ov_{i}.png');os.remove(f'/tmp/en_{i}.png')
    return i,ph
os.makedirs('reels50',exist_ok=True)
with ThreadPoolExecutor(3) as ex: res=list(ex.map(make,range(1,51)))
open('reels50/phrases.txt','w',encoding='utf8').write('\n'.join(f'{i:02d} (photo_{ph:02d}). {L[i-1]}' for i,ph in res))
print('done')
