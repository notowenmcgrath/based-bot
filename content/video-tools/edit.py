import subprocess, json, re, sys, os
from PIL import Image, ImageDraw, ImageFont
V='/tmp/claude-0/s/606714806058/scratchpad/video/'; B=V+'build/'; C='/home/user/based-bot/content/2026-12-07-cards/'
TL, VO, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
FPS=30; W,H=1080,1920
# (line, card or None, caption on timelapse)
S=[("ChatGPT recommended my business number one today.","01_hook"),
("I have zero Google reviews.","01_hook"),
("Here's my day.",None),
("I'm Owen. I do local SEO for contractors in West Hartford.",None),
("Morning. Presented my final in class.",None),
("Afternoon. Twenty follow-up emails to contractors.","02_emails"),
("Zero replies so far.","02_emails"),
("Day seven, I pick up the phone.",None),
("Then I asked ChatGPT what a contractor would ask.",None),
("Plumber in Manchester, who should I hire?","03_manchester"),
("It named me first.","03_manchester"),
("Landscaper in Windsor? First again.","04_windsor"),
("Painter in Simsbury? Not on the list.","05_simsbury"),
("And it told me why.","06_verify"),
("It can't verify my results. No reviews.","06_verify"),
("So I worked on that.","07_reviews"),
("Listed McGrathAi on five sites. Bing, Clutch, GoodFirms, Trustpilot.","08_listings"),
("Fixed my redirects. Every version of my site lands on one address now.","09_redirects"),
("Then I checked my own site against Arno's SEO checklist.",None),
("21 of 22 page titles were wrong.","10_titles"),
("I'd tell a client to fix that on day one.","10_titles"),
("Took me until today to fix my own.","10_titles"),
("Sixteen titles rewritten.","10_titles"),
("Tomorrow, ten more follow-ups.",None),
("And I ask for my first review.",None),
("Zero is a number I can change.",None),
("Contractor near Hartford? Comment your trade and your town.","CTA"),
("I'll check who ChatGPT recommends for you.","CTA")]
if os.environ.get('LINES'):  # optional override file, one line per row: text|card
    S=[(l.split('|')[0],(l.split('|')[1] or None) if '|' in l else None) for l in open(os.environ['LINES']).read().strip().split('\n')]
def run(c): subprocess.run(c,check=True)
def dur(f): return float(json.loads(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','json',f],capture_output=True,text=True).stdout)['format']['duration'])
T=dur(VO); tld=dur(TL)
# speech intervals
r=subprocess.run(['ffmpeg','-i',VO,'-af','silencedetect=noise=-38dB:d=0.2','-f','null','-'],capture_output=True,text=True).stderr
ss=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',r)]; se=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',r)]
sil=list(zip(ss,se+[T]*(len(ss)-len(se))))
speech=[];cur=0
for a,b in sil:
    if a>cur: speech.append((cur,a))
    cur=b
if cur<T: speech.append((cur,T))
sp_total=sum(b-a for a,b in speech)
def sp2t(x):  # speech-time -> real time
    for a,b in speech:
        if x<=b-a: return a+x
        x-=b-a
    return T
mids=[(a+b)/2 for a,b in sil]
chars=[len(l) for l,_ in S]; tot=sum(chars); acc=0; bounds=[0.0]
for c in chars[:-1]:
    acc+=c; t=sp2t(sp_total*acc/tot)
    near=[m for m in mids if abs(m-t)<1.2 and m>bounds[-1]+0.8 and m not in bounds]
    bounds.append(min(near,key=lambda m:abs(m-t)) if near else max(t,bounds[-1]+0.8))
bounds.append(T)
if os.environ.get('STARTS'):
    st=[float(x) for x in open(os.environ['STARTS']).read().split()]
    assert len(st)==len(S),(len(st),len(S))
    bounds=[0.0]+st[1:]+[T]
for i in range(1,len(bounds)): bounds[i]=max(bounds[i],bounds[i-1]+0.2)
slots=[(bounds[i],bounds[i+1],S[i][0],S[i][1]) for i in range(len(S))]
json.dump(slots,open(B+'slots.json','w'),indent=1)
# group consecutive same card
groups=[]
for a,b,txt,card in slots:
    if groups and groups[-1][2]==card and card: groups[-1][1]=b
    else: groups.append([a,b,card])
# CTA overlay png
F='/usr/share/fonts/opentype/inter/'
cta=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(cta)
d.rounded_rectangle((70,560,1010,1060),radius=36,fill=(11,15,12,235),outline=(46,204,113,255),width=6)
f1=ImageFont.truetype(F+'Inter-Bold.otf',74); f2=ImageFont.truetype(F+'Inter-Medium.otf',48)
d.text((W/2,620),'Comment your',font=f1,fill='white',anchor='ma'); d.text((W/2,710),'trade + town',font=f1,fill=(46,204,113),anchor='ma')
d.text((W/2,840),'I\'ll check who ChatGPT',font=f2,fill=(220,225,222),anchor='ma'); d.text((W/2,905),'recommends for you',font=f2,fill=(220,225,222),anchor='ma')
cta.save(B+'cta.png')
# background: timelapse sped to T, 9:16 with blurred fill
speed=tld/T
run(['ffmpeg','-loglevel','error','-y','-i',TL,'-an','-filter_complex',
 f"[0:v]setpts=PTS/{speed},fps={FPS},split[a][b];[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=30:2,eq=brightness=-0.15[bg];[b]scale={W}:-2:force_original_aspect_ratio=decrease[fg];[bg][fg]overlay=(W-w)/2:'if(gte(h,H),0,(H-h)/2-80)',trim=0:{T}",
 '-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',B+'bg.mp4'])
# card clips with punch-in zoom
inputs=['-i',B+'bg.mp4','-i',VO]; fc=[]; last='0:v'; k=2
for a,b,card in groups:
    if not card: continue
    n=int((b-a)*FPS)+2
    if card=='CTA':
        inputs+=['-loop','1','-t',f'{b-a:.3f}','-i',B+'cta.png']
        fc.append(f"[{k}:v]format=rgba,fade=in:st=0:d=0.25:alpha=1,setpts=PTS+{a:.3f}/TB[c{k}]")
    else:
        inputs+=['-loop','1','-framerate',str(FPS),'-t',f'{b-a:.3f}','-i',C+card+'.png']
        fc.append(f"[{k}:v]scale=2160:3840,zoompan=z='if(lt(on,7),1.10-0.10*on/7,1+0.0007*(on-7))':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS},trim=end_frame={n},setpts=PTS+{a:.3f}/TB[c{k}]")
    fc.append(f"[{last}][c{k}]overlay=0:0:enable='between(t,{a:.3f},{b:.3f})':eof_action=pass[v{k}]"); last=f'v{k}'; k+=1
# captions for timelapse lines (ASS), 2-4 word chunks with pop
def ts(t): h=int(t//3600); m=int(t%3600//60); s=t%60; return f"{h}:{m:02d}:{s:05.2f}"
ass=["[Script Info]","PlayResX: 1080","PlayResY: 1920","[V4+ Styles]",
"Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
"Style: Cap,Inter,92,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,7,3,2,60,60,560,1",
"[Events]","Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
for a,b,txt,card in slots:
    if card: continue
    words=txt.split(); chunks=[]; i=0
    while i<len(words):
        n=3 if len(words)-i!=4 else 2; chunks.append(' '.join(words[i:i+n])); i+=n
    L=sum(len(c) for c in chunks); t=a
    for c in chunks:
        e=t+(b-a)*len(c)/L
        hl=re.sub(r"(\b\d+\b|ZERO|TWENTY|FIRST|CHATGPT|SEVEN|TEN)",r"{\\c&H71CC2E&}\1{\\c&HFFFFFF&}",c.upper())
        ass.append(f"Dialogue: 0,{ts(t)},{ts(e)},Cap,,0,0,0,,{{\\fscx85\\fscy85\\t(0,90,\\fscx100\\fscy100)}}{hl}"); t=e
open(B+'caps.ass','w').write('\n'.join(ass))
fc.append(f"[{last}]ass={B}caps.ass:fontsdir=/usr/share/fonts/opentype/inter[vc]")
fc.append(f"color=c=0x2ECC71:s={W}x12:r={FPS}:d={T:.3f}[bar];[vc][bar]overlay=x='-w+w*t/{T:.3f}':y=0:shortest=1[vout]")
fc.append("[1:a]highpass=f=80,acompressor=threshold=-20dB:ratio=3,loudnorm=I=-14:TP=-1.5:LRA=9[aout]")
run(['ffmpeg','-loglevel','error','-y']+inputs+['-filter_complex',';'.join(fc),'-map','[vout]','-map','[aout]','-t',f'{T:.3f}',
 '-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-r',str(FPS),'-c:a','aac','-b:a','192k','-movflags','+faststart',OUT])
print('done',OUT,round(T,1),'s; groups',len(groups))
