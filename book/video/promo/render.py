import json,subprocess,os,sys
from PIL import Image,ImageDraw,ImageFont
os.chdir(os.path.dirname(os.path.abspath(__file__)))
IM='../images/'
FPS=30; T=44.0
W=json.load(open('words.json'))
VO='assets/voiceover.mp3'
scenes=[(0,6.5,'photo_07.png'),(6.5,14.5,'photo_03.png'),(14.5,20.5,'photo_12.png'),(20.5,26.5,'photo_05.png'),(26.5,33.5,'photo_22.png'),(33.5,39.5,'photo_02.png')]
os.makedirs('tmp',exist_ok=True)
clips=[]
for i,(a,b,img) in enumerate(scenes):
    d=b-a+0.8; n=int(d*FPS)
    out=f'tmp/s{i}.mp4'
    z="min(1.0+0.0007*on,1.25)" if i%2==0 else "max(1.22-0.0007*on,1.0)"
    vf=f"scale=2160:-2,zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1080x1920:fps={FPS},fade=t=in:st=0:d=0.8,fade=t=out:st={d-0.8}:d=0.8,format=yuv420p"
    subprocess.run(['ffmpeg','-y','-loglevel','error','-loop','1','-i',IM+img,'-vf',vf,'-t',str(d),'-c:v','libx264','-crf','18',out],check=True)
    clips.append((a,out))
# end card: original cover
fr=Image.open('assets/book-front.jpg').convert('RGB')
bg=Image.new('RGB',(1080,1920),(36,27,63))
cw=800; ch=int(fr.height*cw/fr.width); fr=fr.resize((cw,ch),Image.LANCZOS)
bg.paste(fr,((1080-cw)//2,260)); 
F=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/ebgaramond/EBGaramond12-Regular.otf',s)
d=ImageDraw.Draw(bg)
for txt,y,sz in (("Une histoire d’amour qui ne s’efface jamais.",1540,44),("Découvrez le livre sur Amazon.",1640,40)):
    w=d.textlength(txt,font=F(sz)); d.text(((1080-w)/2,y),txt,font=F(sz),fill=(251,241,222))
bg.save('tmp/end.png')
subprocess.run(['ffmpeg','-y','-loglevel','error','-loop','1','-i','tmp/end.png','-vf',"scale=2160:-2,zoompan=z='min(1.0+0.0004*on,1.08)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=%d:s=1080x1920:fps=%d,fade=t=in:st=0:d=0.8,format=yuv420p"%(int(5.5*FPS),FPS),'-t','5.5','-c:v','libx264','-crf','18','tmp/end.mp4'],check=True)
clips.append((39.5,'tmp/end.mp4'))
# subtitles as PNG overlays
inputs=[];filt=[];last='[base]'
base=[f'[{i}:v]setpts=PTS-STARTPTS+{a}/TB[v{i}]' for i,(a,_) in enumerate(clips)]
cmd=['ffmpeg','-y','-loglevel','error']
for a,c in clips: cmd+=['-i',c]
fc=';'.join(base)
fc+=';[v0]'
prev='v0'
# overlay each clip on a black canvas in time order
fc=';'.join(base)+f";color=c=black:s=1080x1920:r={FPS}:d={T}[bg]"
cur='bg'
for i in range(len(clips)):
    fc+=f";[{cur}][v{i}]overlay=eof_action=pass[o{i}]"; cur=f'o{i}'
subs=[]
for k,(txt,a,b) in enumerate(W):
    img=Image.new('RGBA',(1080,1920),(0,0,0,0)); dr=ImageDraw.Draw(img)
    f=F(52); words=txt.split(); lines=[];ln=''
    for w in words:
        if dr.textlength((ln+' '+w).strip(),font=f)>900: lines.append(ln);ln=w
        else: ln=(ln+' '+w).strip()
    lines.append(ln); lines=lines[:2]
    y=1380
    for l in lines:
        w=dr.textlength(l,font=f); x=(1080-w)/2
        dr.rectangle((x-24,y-8,x+w+24,y+70),fill=(0,0,0,110))
        dr.text((x,y),l,font=f,fill=(255,255,255,255),stroke_width=1,stroke_fill=(0,0,0,255)); y+=84
    p=f'tmp/sub{k}.png'; img.save(p); subs.append((p,a,b+0.15))
n0=len(clips)
for p,a,b in subs: cmd+=['-i',p]
for k,(p,a,b) in enumerate(subs):
    fc+=f";[{cur}][{n0+k}:v]overlay=enable='between(t,{a},{b})'[s{k}]"; cur=f's{k}'
use_audio=os.path.exists(VO)
if use_audio: cmd+=['-i',VO]
fc+=f";[{cur}]format=yuv420p[vout]"
cmd+=['-filter_complex',fc,'-map','[vout]']
if use_audio:
    cmd+=['-map',f'{n0+len(subs)}:a','-af','apad,afade=t=out:st=41:d=2','-c:a','aac','-b:a','192k']
cmd+=['-t',str(T),'-r',str(FPS),'-c:v','libx264','-crf','19','-pix_fmt','yuv420p','-movflags','+faststart','de-la-haut-je-tecris-short.mp4' if use_audio else 'de-la-haut-je-tecris-short_SANS_VOIX.mp4']
subprocess.run(cmd,check=True); print('done',use_audio)
