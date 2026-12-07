from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
D='/tmp/claude-0/-home-user/bbcb127b-9b9a-5bb8-886f-64b3b6e5bc8a/images/'
O='/tmp/claude-0/s/606714806058/scratchpad/video/cards/'
F='/usr/share/fonts/opentype/inter/'
def font(w,s): return ImageFont.truetype(F+f'Inter-{w}.otf',s)
W,H=1080,1920; BG=(11,15,12); GREEN=(46,204,113); RED=(235,87,87); AMB=(245,180,60)
K=1.0
def sc(b): return tuple(int(v*K) for v in b)
def wrap(d,text,f,maxw):
    out=[]
    for para in text.split('\n'):
        line=''
        for w in para.split():
            t=(line+' '+w).strip()
            if d.textlength(t,font=f)<=maxw: line=t
            else: out.append(line); line=w
        out.append(line)
    return out
def card(name,src,crop,head,accent=GREEN,hl=[],blur=[],note=''):
    im=Image.open(D+src).convert('RGB')
    c=sc(crop); shot=im.crop(c)
    for b in blur:
        bb=sc(b); bb=(bb[0]-c[0],bb[1]-c[1],bb[2]-c[0],bb[3]-c[1])
        reg=shot.crop(bb).filter(ImageFilter.GaussianBlur(14)); shot.paste(reg,bb[:2])
    dr=ImageDraw.Draw(shot)
    for b,col in hl:
        bb=sc(b); dr.rounded_rectangle((bb[0]-c[0],bb[1]-c[1],bb[2]-c[0],bb[3]-c[1]),radius=12,outline=col,width=7)
    maxw,maxh=1000,1280
    r=min(maxw/shot.width,maxh/shot.height); shot=shot.resize((int(shot.width*r),int(shot.height*r)),Image.LANCZOS)
    cv=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(cv)
    hf=font('Bold',78); y=200
    for i,l in enumerate(wrap(d,head,hf,960)):
        col=(255,255,255) if i==0 else accent
        d.text((W/2,y),l,font=hf,fill=col,anchor='ma'); y+=96
    y+=40
    mask=Image.new('L',shot.size,0); ImageDraw.Draw(mask).rounded_rectangle((0,0,shot.width,shot.height),radius=24,fill=255)
    x=(W-shot.width)//2; cv.paste(shot,(x,y),mask)
    if note: d.text((W/2,min(y+shot.height+30,1840)),note,font=font('Regular',30),fill=(150,160,152),anchor='ma')
    cv.save(O+name+'.png'); print(name,shot.size)
N='ChatGPT temporary chat, Monday 7 December 2026, one run'
card('02_emails','39.webp',(840,340,1915,1165),'20 follow-ups sent.\n0 replies yet.',AMB,blur=[(840,340,1838,1165)],note='Names blurred')
card('03_manchester','26.webp',(590,130,1500,770),'Plumber in Manchester?\nChatGPT named me first.',hl=[((595,488,1497,524),GREEN)],note=N)
card('04_windsor','21.webp',(590,130,1460,850),'Landscaper in Windsor?\nFirst again.',hl=[((594,512,900,552),GREEN)],note=N)
card('05_simsbury','34.webp',(715,130,1590,1090),'Painter in Simsbury?\nNot on the list.',RED,note=N)
card('06_verify','18.webp',(545,230,1450,870),'Why?\nIt can\'t verify my results.',RED,hl=[((550,505,1447,592),RED)],note=N)
card('07_reviews','13.webp',(1195,330,1645,980),'Google reviews:\nzero.',RED,hl=[((1198,898,1642,972),RED)],note='Google, incognito, Monday 7 December 2026')
card('08_listings','10.webp',(275,280,760,830),'Listed on 5 sites\ntonight.',hl=[((298,352,734,515),GREEN)],note='Bing Places, Clutch, GoodFirms, Trustpilot, Bing Webmaster')
card('09_redirects','9.webp',(670,420,1880,945),'Redirects fixed.\nOne address.',hl=[((682,728,1866,940),GREEN)],note='Cloudflare, 3 redirect rules')

def text_card(name,head,blocks,accent=GREEN):
    cv=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(cv); hf=font('Bold',78); y=220
    for i,l in enumerate(wrap(d,head,hf,960)):
        d.text((W/2,y),l,font=hf,fill=(255,255,255) if i==0 else accent,anchor='ma'); y+=96
    y+=60
    for label,col,txt in blocks:
        bf=font('Medium',40); lines=wrap(d,txt,bf,860); h=60+len(lines)*54+40
        d.rounded_rectangle((60,y,1020,y+h),radius=24,fill=(24,30,26),outline=col,width=4)
        d.text((100,y+28),label,font=font('Bold',32),fill=col)
        yy=y+80
        for l in lines: d.text((100,yy),l,font=bf,fill=(235,238,236)); yy+=54
        y+=h+40
    cv.save(O+name+'.png'); print(name)
text_card('10_titles','My own site:\n21 of 22 titles were wrong.',[
 ('BEFORE  85 characters',RED,'Local SEO for West Hartford Roofing Contractors | Google Maps for Roofers | McGrathAi'),
 ('AFTER  192 characters',GREEN,'BEST Roofing Contractor SEO West Hartford CT - McGrathAi: Local SEO for Roofers, Google Maps Top 3, Google Business Profile, Reviews & Website Fixes for West Hartford Roofing Companies near me')],RED)
text_card('01_hook','ChatGPT recommended\nme number one today.',[('THE CATCH',RED,'I have zero Google reviews.')])

# hook v2: headline + catch + Manchester proof
im=Image.open(D+'26.webp').convert('RGB'); c=(590,380,1500,770); shot=im.crop(c); dr=ImageDraw.Draw(shot)
dr.rounded_rectangle((595-590,488-380,1497-590,524-380),radius=10,outline=GREEN,width=6)
r=1000/shot.width; shot=shot.resize((1000,int(shot.height*r)),Image.LANCZOS)
cv=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(cv); hf=font('Bold',84); y=230
for i,l in enumerate(['ChatGPT recommended','me number one today.']):
    d.text((W/2,y),l,font=hf,fill=(255,255,255) if i==0 else GREEN,anchor='ma'); y+=104
y+=50; m=Image.new('L',shot.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,shot.width,shot.height),radius=24,fill=255)
cv.paste(shot,(40,y),m); y+=shot.height+70
d.rounded_rectangle((60,y,1020,y+190),radius=28,fill=(40,16,16),outline=RED,width=5)
d.text((W/2,y+30),'THE CATCH',font=font('Bold',36),fill=RED,anchor='ma')
d.text((W/2,y+90),'Zero Google reviews.',font=font('Bold',62),fill='white',anchor='ma')
cv.save(O+'01_hook.png'); print('hook v2')
