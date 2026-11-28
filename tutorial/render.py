"""Assemble the offline edit from recorded screens, graphics and final audio."""
import argparse
import math
import os
from pathlib import Path
import subprocess
import textwrap
from PIL import Image, ImageDraw, ImageFont, ImageOps
from editorial import MAIN, VERTICAL, PROMO, MONTAGE

BASE = Path('tutorial')
TMP = Path('test/scratch/edit')
INK = '#f4f8ff'
DIM = '#b3c3dc'
CYAN = '#74f2ee'
NAVY = '#080e1d'
FPS = 24
TOKEN = '0xD34a99Bc0f67aE1bbd63C660e6d0b0dd03E263B7'
OUTPUTS = {'main': ('artifacts/video.mp4', 3840, 2160),
           'vertical': ('tutorial/imd-vertical.mp4', 1080, 1920),
           'promo': ('tutorial/imd-promo.mp4', 1920, 1080)}

def run(args):
    subprocess.run(args, check=True)

def ff(*args):
    run(['ffmpeg','-hide_banner','-loglevel','error','-y', *map(str,args)])

def font(size, weight=500):
    face = ImageFont.truetype(str(BASE/'Outfit.ttf'), size)
    face.set_variation_by_axes([weight])
    return face

def fit(source, width, height):
    return ImageOps.fit(source.convert('RGB'), (width,height), Image.Resampling.LANCZOS)

def crop(name, bounds=None):
    with Image.open(BASE/(name+'.jpg')) as source:
        return source.crop(bounds) if bounds else source.copy()

def rounded(im, source, box, radius=16):
    x,y,w,h = box
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((x-2,y-2,x+w+1,y+h+1),radius+2,fill='#3c5674')
    mask=Image.new('L',(w,h))
    ImageDraw.Draw(mask).rounded_rectangle((0,0,w-1,h-1),radius,fill=255)
    im.paste(fit(source,w,h),(x,y),mask)

def put(draw, xy, value, size, color=INK, weight=500, anchor=None, spacing=8):
    draw.multiline_text(xy,value,font=font(size,weight),fill=color,anchor=anchor,spacing=spacing,align="center" if anchor=="mm" else "left")

def wrap(value, width):
    return '\n'.join(textwrap.fill(line,width,break_long_words=False) for line in value.splitlines())

def pill(draw, xy, value, size=24):
    x,y=xy
    face=font(size,600)
    w=round(face.getlength(value))+32
    draw.rounded_rectangle((x,y,x+w,y+size+20),10,fill='#112a3e',outline='#2c6475',width=2)
    put(draw,(x+16,y+8),value,size,CYAN,600)

def header(im, tag, portrait):
    d=ImageDraw.Draw(im)
    x=76
    y=124 if portrait else 64
    with Image.open(BASE/'logo.png') as logo:
        im.paste(logo.resize((48,48),Image.Resampling.LANCZOS),(x,y))
    put(d,(x+64,y+4),'IMD.FUN',31,INK,650)
    if not portrait:
        put(d,(1850,y+10),tag,24,DIM,450,anchor='ra')
    else:
        put(d,(x+64,y+47),tag,20,DIM,450)

def backdrop(portrait, art=False):
    w,h = (1080,1920) if portrait else (1920,1080)
    im = Image.new('RGB',(w,h),NAVY)
    if art:
        image=crop('key-art')
        if portrait:
            image=image.crop((image.width//3,0,image.width,image.height))
            im.paste(fit(image,w,1050),(0,690))
        else:
            im=fit(image,w,h)
        wash=Image.new('RGBA',(w,h))
        d=ImageDraw.Draw(wash)
        for y in range(h):
            opacity=max(0, min(233, int((abs(y/h-(.64 if portrait else .46))-.19)*540)))
            d.line((0,y,w,y),fill=(6,12,25,opacity))
        return Image.alpha_composite(im.convert('RGBA'),wash).convert('RGB')
    d=ImageDraw.Draw(im)
    for y in range(h):
        v=math.sin(math.pi*y/h)
        d.line((0,y,w,y),fill=(8+int(5*v),14+int(10*v),29+int(18*v)))
    # A sparse right-aligned grid ties the instructional cards to the hero.
    for y in range(0,h,40):
        for x in range(w//2,w,40):
            d.point((x,y),fill='#35516b')
    return im

def diagram(im, box, mode):
    x,y,w,h=box
    d=ImageDraw.Draw(im)
    d.rounded_rectangle((x,y,x+w,y+h),25,fill='#0d192c',outline='#365972',width=2)
    if mode=='fund':
        entries=[('01','Copy your public wallet address'),('02','Choose Ethereum Mainnet'),('03','Check the address and send ETH')]
    else:
        entries=[('01','Review amounts and estimated gas'),('02','Confirm in your wallet'),('03','Wait for the success status')]
    for i,(num,line) in enumerate(entries):
        cy=y+int(h*(.19+i*.27))
        d.rounded_rectangle((x+38,cy-30,x+112,cy+44),16,fill='#12314a',outline='#3a768d',width=2)
        put(d,(x+75,cy+6),num,28,CYAN,700,'mm')
        put(d,(x+140,cy-14),line,36 if w>=870 else 29,INK,550)
        if i<2:
            d.line((x+75,cy+53,x+75,cy+91),fill='#4c7992',width=3)

# Each crop is a public browser recording or frame from one. Source pixels remain intact.
WEB = {
 'wallet': ('wallet',(0,55,725,630),'metamask.io/download'),
 'swap': ('token',(115,367,600,810),'imd.fun/token · Official buy panel'),
 'connect': ('connect',(440,290,950,670),'imd.fun · Wallet picker'),
 'brief': ('brief',(260,85,1150,610),'explorer.imd.fun/launch · Practice brief'),
 'review': ('review',(0,45,850,540),'explorer.imd.fun/launch · Website settings'),
 'result': ('runner-job',(0,40,1080,690),'Explorer · Previously published job'),
}
TAGS = {'intro':'Beginner’s guide', 'wallet':'01 / Wallet setup','fund':'02 / Ethereum Mainnet',
        'swap':'03 / Get IMD','gas':'04 / Network fees','connect':'05 / Connect and Launch',
        'brief':'06 / Write your brief','review':'07 / Check the request',
        'result':'08 / Track and open results','cap':'Project ideas','end':'IMD Swarm'}

def slide(scene,title,sub,portrait,index=0, thumbnail=False):
    im=backdrop(portrait,scene in ('intro','end'))
    d=ImageDraw.Draw(im)
    if scene=='end':
        w,h=im.size
        im=Image.blend(im,Image.new('RGB',im.size,'#070b16'),.53)
        d=ImageDraw.Draw(im)
        logo_size=150 if portrait else 112
        cy=560 if portrait else 305
        with Image.open(BASE/'logo.png') as logo:
            im.paste(logo.resize((logo_size,logo_size),Image.Resampling.LANCZOS),
                     ((w-logo_size)//2,cy-logo_size//2))
        put(d,(w//2,cy+140),'IMD.FUN',137 if portrait else 120,INK,750,'mm')
        put(d,(w//2,cy+251),wrap(sub,32) if portrait else sub,49 if portrait else 47,INK,450,'mm')
        ending='DREAM IT.\nDESCRIBE IT.\nBUILD IT.' if portrait else 'DREAM IT.     DESCRIBE IT.     BUILD IT.'
        put(d,(w//2,cy+425 if portrait else cy+385),ending,55 if portrait else 43,CYAN,650,'mm',18)
        return im, None
    header(im,TAGS[scene],portrait)
    if scene=='intro':
        if thumbnail:
            title='Build with\nthe Swarm.'
            sub='The IMD beginner guide'
        tx,ty=(76,285) if portrait else (100,300)
        put(d,(tx,ty),title,122 if portrait else 151,INK,720,spacing=-6)
        put(d,(tx,ty+(320 if portrait else 380)),wrap(sub,34),44,DIM,480)
        if not portrait:
            pill(d,(tx,ty+500),'WALLET  →  IMD  →  FIRST PROJECT',25)
        return im,None
    if scene=='cap':
        atlas=crop('montage')
        if index==-1:
            if portrait:
                put(d,(76,280),'Start with\nyour own idea.',100,INK,700,spacing=-5)
                tile_x,tile_y,tile_w,tile_h=76,615,446,247
            else:
                put(d,(76,312),'Start with\nyour own idea.',105,INK,700,spacing=-8)
                put(d,(76,604),'Pick a project. Write a brief.',37,DIM,460)
                tile_x,tile_y,tile_w,tile_h=790,190,502,249
            tags=('Sites & apps','Games & contracts','Creative media','Research & tools')
            for i,label in enumerate(tags):
                ax,ay=atlas.width//2,atlas.height//2
                left,top=i%2*ax,i//2*ay
                art=atlas.crop((left+4,top+4,left+ax-4,top+ay-4))
                x=tile_x+i%2*(tile_w+24)
                y=tile_y+i//2*(tile_h+68)
                rounded(im,art,(x,y,tile_w,tile_h),12)
                put(d,(x,y+tile_h+9),label,31,INK,550)
            return im,None
        ax,ay=atlas.width//2,atlas.height//2
        x=(index%2)*ax
        y=(index//2)*ay
        art=atlas.crop((x+4,y+4,x+ax-4,y+ay-4))
        label,details=MONTAGE[index]
        if portrait:
            rounded(im,art,(76,362,928,730),18)
            put(d,(76,1152),label,67,INK,680)
            put(d,(76,1255),wrap(details,34),44,DIM,460)
            pill(d,(76,279),'ILLUSTRATED PROJECT IDEAS',22)
        else:
            rounded(im,art,(844,164,994,662),22)
            pill(d,(76,263),'ILLUSTRATED PROJECT IDEAS')
            put(d,(76,345),wrap(label,15),87,INK,700)
            put(d,(76,575),wrap(details,31),40,DIM,460)
        return im,None

    if portrait:
        put(d,(76,250),title,92,INK,720,spacing=-5)
        rows=title.count('\n')+1
        put(d,(76,285+rows*106),wrap(sub,45),39,DIM,460)
        box=(76,670,928,630)
    else:
        put(d,(76,251),title,102,INK,710,spacing=-8)
        put(d,(76,273+(title.count('\n')+1)*126),wrap(sub,33),42,DIM,460)
        box=(790,173,1055,673)

    motion=None
    if scene in ('fund','gas'):
        diagram(im,box,scene)
    else:
        image,bounds,url=WEB[scene]
        if scene=='review' and index==0:
            image,bounds,url=('website-settings',(260,85,1150,690),'Launch · Task type and optional settings')
        if scene=='result' and index==1:
            image,bounds,url=('runner-result',(94,100,1295,672),'Squeek Runner · Published example')
        x,y,w,h=box
        if scene=='swap':
            x,y,w,h = (170,667,740,598) if portrait else (965,144,725,645)
        if scene=='connect':
            x,y,w,h = (76,680,928,622) if portrait else (857,174,988,655)
        if scene=='brief':
            x,y,w,h = (76,677,928,598) if portrait else (790,199,1055,630)
        if scene=='review':
            x,y,w,h = (76,670,928,558) if portrait else (790,158,1055,650)
        # Preserve frame aspect by fitting the entire crop inside its card.
        source=crop(image,bounds)
        bw,bh=source.size
        scale=min(w/bw,h/bh)
        cw,ch = (int(bw*scale)//2*2,int(bh*scale)//2*2)
        xx,yy=x+(w-cw)//2,y+(h-ch)//2
        d.rounded_rectangle((x-2,y-2,x+w+1,y+h+1),18,fill='#091323',outline='#3c5674',width=2)
        im.paste(source.resize((cw,ch),Image.Resampling.LANCZOS),(xx,yy))
        put(d,(x,y+h+17),url,26,DIM,480)
        if scene=='brief':
            motion=('typing',bounds,xx,yy,cw,ch)
        elif scene=='result':
            motion=('job-scroll' if index==0 else 'runner',bounds,xx,yy,cw,ch)

    if scene=='swap':
        if portrait:
            put(d,(76,1350),'OFFICIAL ETHEREUM CONTRACT',27,CYAN,650)
            put(d,(76,1397),TOKEN[:22]+'\n'+TOKEN[22:],31,INK,550,spacing=9)
        else:
            put(d,(76,729),'OFFICIAL ETHEREUM CONTRACT',25,CYAN,650)
            put(d,(76,772),TOKEN,32,INK,520)
    if scene=='review' and index==1:
        pill(d,(76,1370) if portrait else (76,758),'PRACTICE QUOTE · 0.5 IMD',24)
    if scene=='connect':
        pill(d,(76,1390) if portrait else (76,752),'METAMASK  ·  RABBY  ·  RAINBOW  ·  WALLETCONNECT',21)
    return im,motion

def duration(path):
    return float(subprocess.check_output(['ffprobe','-v','error','-show_entries',
        'format=duration','-of','csv=p=0',str(path)],text=True))

def caption_text(line):
    return line.replace('I M D dot fun','IMD.FUN').replace('I M D','IMD').replace('E T H','ETH').replace('A I','AI')

def captions(line, length, start=.24):
    clean=caption_text(line)
    chunks=textwrap.wrap(clean,65,break_long_words=False)
    # Group into short timed utterances without orphaned words.
    if len(chunks)>1 and len(chunks[-1])<20:
        words=chunks[-2].split()
        chunks[-1]=' '.join(words[-3:])+' '+chunks[-1]
        chunks[-2]=' '.join(words[:-3])
    total=sum(map(len,chunks))
    cues=[]
    at=start
    for chunk in chunks:
        end=at+length*len(chunk)/total
        cues.append((at,end,chunk))
        at=end
    return cues

def stamp(t, ass=False):
    mill=round(t*(100 if ass else 1000))
    unit=100 if ass else 1000
    hours,rem=divmod(mill,3600*unit)
    minutes,rem=divmod(rem,60*unit)
    seconds,sub=divmod(rem,unit)
    return f'{hours}:{minutes:02}:{seconds:02}.{sub:02}' if ass else f'{hours:02}:{minutes:02}:{seconds:02},{sub:03}'

def ass_file(path,cues,portrait):
    w,h=(1080,1920) if portrait else (1920,1080)
    header=f"""[Script Info]
ScriptType: v4.00+
PlayResX: {w}
PlayResY: {h}
WrapStyle: 0
ScaledBorderAndShadow: yes
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Main,Outfit,{46 if portrait else 47},&H00FFFFFF,&H00FFFFFF,&H00110E09,&H00110E09,0,0,0,0,100,100,0,0,3,10,0,2,{100 if portrait else 80},{140 if portrait else 80},{285 if portrait else 72},1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    with path.open('w') as f:
        f.write(header)
        for start,end,txt in cues:
            f.write(f'Dialogue: 0,{stamp(start,True)},{stamp(end,True)},Main,,0,0,0,,{txt}\n')

def segment(image, motion, target, dims, seconds, ass, scene, first=False, last=False):
    w,h=dims
    args=['-filter_complex_threads','2','-framerate',FPS,'-i',image]
    loop=f'loop=loop=-1:size=1:start=0,setpts=N/({FPS}*TB),'
    if motion:
        name,(x1,y1,x2,y2),x,y,cw,ch=motion
        args+=['-i',BASE/(name+'.mp4')]
        filters=(f'[1:v]crop={x2-x1}:{y2-y1}:{x1}:{y1},scale={cw}:{ch}:flags=lanczos,fps={FPS}[rec];'
                 f'[0:v]{loop}null[bg];[bg][rec]overlay={x}:{y}:eof_action=repeat[comp];[comp]')
    else:
        filters='[0:v]'
    if scene in ('intro','end','cap'):
        frames=max(2,round(seconds*FPS))
        filters+=loop+f"zoompan=z='1+0.034*(1-cos(PI*on/{frames}))/2':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s={w}x{h}:fps={FPS},"
    else:
        filters+=f'scale={w}:{h}:flags=lanczos,'
        if not motion:
            filters+=loop
    if first:
        filters+='fade=t=in:d=0.28,'
    if last:
        filters+=f'fade=t=out:st={seconds-.30}:d=0.30,'
    filters+=f'subtitles={ass}:fontsdir=tutorial,setsar=1,format=yuv420p[out]'
    ff(*args,'-filter_complex', filters,'-map','[out]','-frames:v',round(FPS*seconds),
       '-c:v','libx264','-preset','veryfast','-threads','4','-crf','20','-maxrate',
       '4500k' if w==3840 else '2600k','-bufsize','4500k',
       '-g','48','-an',target)

def srt_file(filename,cues):
    with filename.open('w') as f:
        for i,(a,b,line) in enumerate(cues,1):
            f.write(f'{i}\n{stamp(a)} --> {stamp(b)}\n')
            f.write(textwrap.fill(line,42,break_long_words=False)+'\n\n')

def concat_list(path,files):
    path.write_text(''.join(f"file '{p.resolve()}'\n" for p in files))

def export_social(source, filename, work):
    video = ('-c:v', 'libx264', '-preset', 'slow', '-threads', '4',
             '-b:v', '300k', '-pix_fmt', 'yuv420p')
    pass_log = work / 'social'
    ff('-i', source, '-map', '0:v:0', *video, '-pass', '1',
       '-passlogfile', pass_log, '-an', '-f', 'null', os.devnull)
    ff('-i', source, '-map', '0:v:0', '-map', '0:a:0', '-map', '0:s:0',
       *video, '-pass', '2', '-passlogfile', pass_log, '-c:a', 'aac',
       '-b:a', '64k', '-c:s', 'copy', '-movflags', '+faststart', filename)

def render(cut, timeline):
    filename,w,h=OUTPUTS[cut]
    portrait=h>w
    work=TMP/cut
    work.mkdir(parents=True,exist_ok=True)
    elapsed=0
    cues=[]
    audio=[]
    shots=[]
    for scene,seconds,title,support,narration in timeline:
        voice=BASE/'voice'/f'{cut}-{scene}.mp3'
        length=duration(voice)
        speed=max(1,length/(seconds-.55))
        local=captions(narration,length/speed)
        cues.extend((elapsed+a,elapsed+b,line) for a,b,line in local)
        sound=work/f'{scene}.wav'
        ff('-i',voice,'-af',f'atempo={speed:.5f},highpass=f=85,adelay=240,apad',
           '-t',seconds,'-ar','48000','-ac','1',sound)
        audio.append(sound)
        parts=[(seconds,0)]
        if scene=='cap':
            parts=[(seconds/4,i) for i in range(4)] if cut=='main' else [(seconds,-1)]
        if scene=='review':
            parts=[(2.5,0),(seconds-2.5,1)]
        if scene=='result':
            parts=[(seconds-2.5,0),(2.5,1)]
        offset=0
        for span,index in parts:
            image=work/f'{scene}-{index}.png'
            frame,motion=slide(scene,title,support,portrait,index)
            frame.save(image)
            ass=work/f'{scene}-{index}.ass'
            ass_file(ass,[(max(0,a-offset),min(span,b-offset),line)
                         for a,b,line in local if a<offset+span and b>offset],portrait)
            target=work/f'{scene}-{index}.mp4'
            segment(image,motion,target,(w,h),span,ass,scene,scene=='intro',scene=='end')
            print(cut,scene,index,flush=True)
            shots.append(target)
            offset+=span
        elapsed+=seconds
    video_list=work/'shots.txt'
    audio_list=work/'audio.txt'
    concat_list(video_list,shots)
    concat_list(audio_list,audio)
    srt_file(BASE/f'imd-{cut}.en.srt',cues)
    master = filename if cut == 'main' else work / 'social-master.mp4'
    ff('-f','concat','-safe','0','-i',video_list,
       '-f','concat','-safe','0','-i',audio_list,'-i',BASE/'music.m4a',
       '-i',BASE/f'imd-{cut}.en.srt',
       '-filter_complex',f'[1:a]volume=0.92,pan=stereo|c0=c0|c1=c0[n];'
          f'[2:a]volume=0.46,afade=t=in:d=1,afade=t=out:st={elapsed-2}:d=2[m];'
          f'[n][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.92:level=0[a]',
       '-map','0:v','-map','[a]','-map','3:s',
       '-c:v','copy','-c:a','aac','-b:a','160k','-c:s','mov_text','-metadata:s:s:0','language=eng',
       '-disposition:s:0','0','-movflags','+faststart','-t',elapsed,master)
    if cut != 'main':
        export_social(master, filename, work)

def main():
    options=argparse.ArgumentParser()
    options.add_argument('cuts',nargs='*',choices=['main','vertical','promo'],default=['main','vertical','promo'])
    options.add_argument('--previews',action='store_true')
    args=options.parse_args()
    Path('artifacts').mkdir(exist_ok=True)
    TMP.mkdir(parents=True,exist_ok=True)
    if 'main' in args.cuts:
        thumb,_=slide('intro','','',False,thumbnail=True)
        thumb.save(BASE/'imd-thumbnail.jpg',quality=85,optimize=True)
    edits={'main':MAIN,'vertical':VERTICAL,'promo':PROMO}
    if args.previews:
        for cut in args.cuts:
            for scene,_,title,support,_ in edits[cut]:
                frame,_=slide(scene,title,support,cut=='vertical')
                frame.thumbnail((640,640))
                frame.save(TMP/f'{cut}-{scene}.jpg',quality=90)
    else:
        for cut in args.cuts:
            render(cut,edits[cut])

if __name__=='__main__':
    main()
