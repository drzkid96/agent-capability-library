"""Render SDS command plates and source-guided walkthroughs. Run from any directory."""
from pathlib import Path
from functools import lru_cache
from io import BytesIO
from html import escape
import argparse, csv, gzip, json, math, re
import cairosvg
from PIL import Image, ImageDraw, ImageFont, ImageChops, GifImagePlugin

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
NATIVE = json.loads((HERE/'commands.json').read_text())
WORK = json.loads((HERE/'workflows.json').read_text())
ART = json.loads(gzip.decompress((HERE/'geometry.json.gz').read_bytes()))
FEATURE = dict(EASYANNO='DTAPER', EASYCREATE='RCURVE', EASYEDIT='DYNROTBLOCK',
               EASYLAYER='FLAYRENAME', EASYSELECT='BQSEL', EASYTEXT='RTAX',
               EASYTRANSFORM='RROT', EASYWORKFLOW='CPLAN')
# Use a command actually present in the respective suite.
for suite, name in list(FEATURE.items()):
    if NATIVE[name]['suite'] != suite:
        FEATURE[suite] = next(n for n,v in NATIVE.items() if v['suite']==suite)
SUITES = {s:dict(NATIVE[n], kind='Suite', title=s, source=f'autolisp/suites/{s}.lsp',
                 description=f'Load {s}.lsp. This example runs {n}. '+NATIVE[n]['description'])
          for s,n in FEATURE.items()}
CASES = {**NATIVE, **WORK, **SUITES}
BG='#10232b'; PANEL='#0c3035'; INK='#eff4e8'; MINT='#a5e7ad'; GOLD='#f4c05c'
SOFT='#adc0bd'; RULE='#355055'; DARK='#081c22'; GRID='#20363e'
W,H=1440,810

@lru_cache(None)
def font(size,bold=False,mono=False):
    face=ImageFont.truetype('DejaVuSansMono.ttf' if mono else str(HERE/'AlbertSans.ttf'),size)
    if not mono: face.set_variation_by_axes([700 if bold else 450])
    return face

def txt(d,xy,s,size=23,color=INK,bold=False,mono=False):
    d.text(xy,str(s),font=font(size,bold,mono),fill=color,anchor='lt')

def wrap(d,s,width,size,bold=False):
    lines=[]; row=''
    for word in s.split():
        trial=(row+' '+word).strip()
        if row and d.textlength(trial,font=font(size,bold))>width:
            lines.append(row); row=word
        else: row=trial
    return lines+[row]

def lines(d,xy,s,width,size,step,color=INK,bold=False):
    x,y=xy
    for line in wrap(d,s,width,size,bold):
        txt(d,(x,y),line,size,color,bold);y+=step
    return y

@lru_cache(None)
def logo(width):
    raw=cairosvg.svg2png(url=str(HERE/'wordmark.svg'),output_width=width)
    return Image.open(BytesIO(raw)).convert('RGBA')

def paste_logo(im,x,y,w):
    lg=logo(w);im.paste(lg,(x,y),lg)

def grid(im,box,step=32):
    d=ImageDraw.Draw(im); x,y,r,b=box
    for xx in range(x,r,step): d.line((xx,y,xx,b),fill=GRID)
    for yy in range(y,b,step): d.line((x,yy,r,yy),fill=GRID)

def native_art(name,after,size):
    parts=ART[name]
    data=parts[0]+parts[2 if after else 1]+parts[4]
    colors={'#00242e':'#dbe9e5','#00574a':'#a5e7ad','#5f7f2e':'#bccf87','#6e7b80':'#94a9b0',
        '#4a5a60':'#b1c2c7','#1b795a':'#85dfa8','#c8463d':'#fa8f76','#b0527f':'#e79fc1',
        '#3f6fa8':'#9bc4ed','#d9a21b':'#f4c05c','#7c8a8e':'#abc0be','#ffffff':'#234048',
        '#f7f6f2':'#10232b','#eeede8':'#18343c','#e4ebe6':'#1a3c3d','#d9f1d6':'#264b41',
        '#dce9f5':'#223e52','#e3f3e1':'#244439','#fbefd0':'#443d2c','#e7e8e8':'#22363d',
        '#f6e6ef':'#403340','#e3f1e8':'#274039','#0f3640':'#345760'}
    data=re.sub(r'#[\da-fA-F]{6}',lambda m:colors.get(m[0].lower(),m[0]),data)
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 226" font-family="DejaVu Sans">{data}</svg>'
    return raster(svg,size)

def raster(svg,size):
    return Image.open(BytesIO(cairosvg.svg2png(bytestring=svg.encode(),output_width=size[0],output_height=size[1]))).convert('RGBA')

def wf_art(key,after,size):
    mint=MINT if after else SOFT
    def line(d,c=SOFT,w=1.5):return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"/>'
    def label(x,y,s,c=INK,z=8):return f'<text x="{x}" y="{y}" fill="{c}" font-size="{z}" font-family="DejaVu Sans">{escape(s)}</text>'
    def box(x,y,w,h,c=RULE):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="{BG}" stroke="{c}"/>'
    def dot(x,y,r=3,c=GOLD):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
    if key=='plan-curve-kernel':
        z=line('M20 166h95 M285 86h95',RULE)+line('M80 166 A200 200 0 0 0 200 126 A200 200 0 0 1 320 86',mint,3) if after else line('M20 166h95 M285 86h95',SOFT)
        z+=dot(80,166)+dot(320,86)+label(74,184,'(0, 0)')+label(304,75,'(12, 4)')
        if after:z+=dot(200,126)+label(175,150,'PRC (6, 2)')
    elif key=='dynamic-grip-lab':
        z=line('M100 175h190',SOFT,3)+dot(100,175)+label(110,192,'Base (0, 0)')+label(275,192,'(8, 0)')
        if after:z+=line('M100 175V32 M245 175 A145 145 0 0 0 100 30',MINT,2)+dot(100,32)+label(110,38,'90° witness')
    elif key=='ai-sketch-dxf':
        z=line('M40 175H316V28',mint,3)+line('M90 175V137',GOLD)+dot(90,137,3)+label(200,191,'EDGE-1')+label(99,139,'POST-1')+label(43,154,'TIE-1')
    elif key=='block-takeoff':
        z=''
        for i,(x,y) in enumerate([(50,100),(150,80),(245,80),(150,146),(245,146)]):
            z+=box(x-8,y-8,16,16,mint)+line(f'M{x-12} {y}h24 M{x} {y-12}v24',mint)+label(x+14,y+3,'P1' if after else 'POST')
        z+=label(39,187,'1 INSERT   +   2 × 2 MINSERT',GOLD,10)
    elif key=='polyline-quantity-check':
        z=line('M50 151h90',mint,3)+line('M172 151a49 49 0 0 1 98 0',mint,3)+line('M290 151q15 -75 55 -35',GOLD,2)
        z+=label(50,179,'LINE')+label(170,179,'BULGED SEGMENT')+label(285,179,'UNMEASURED',GOLD)
    elif key=='viewport-plot-check':
        z=box(36,27,329,167,SOFT)+box(52,47,154,99,mint)+box(226,66,119,78,GOLD)
        z+=line('M55 98l100 -47 M56 107l109 -55 M228 120l75 -52 M232 127l83 -58',RULE)
        z+=label(50,172,'Layout1')+label(61,62,'VP 2')+label(235,80,'VP 3')
        if after:z+=label(90,135,'0.20  ·  locked',MINT)+label(238,135,'review',GOLD)
    elif key=='asset-placement-review':
        z=line('M23 65h351 M23 122h351 M120 12v45 M180 12v45 M120 131v75 M180 131v75',SOFT,2)
        z+=line('M23 93h350 M150 15v190',RULE)
        for x,y,k in [(83,57,'A01'),(197,131,'A02'),(260,56,'A03')]:z+=dot(x,y,4,MINT if k=='A01' and after else GOLD)+label(x+7,y-4,k)
        if after:z+=label(196,158,'FIELD VISIT',GOLD)+label(39,43,'GIS CANDIDATE',MINT)
    elif key=='xref-handoff':
        z=box(18,86,90,39)+label(28,109,'HOST DXF')
        for i,(nm,state) in enumerate([('GRID','relative-match'),('SURFACE','missing'),('BASE','ambiguous')]):
            y=34+62*i;c=MINT if i==0 else GOLD
            z+=line(f'M108 106H152V{y+13}H178',RULE)+box(178,y,187,30,c if after else RULE)+label(188,y+19,nm)
            if after:z+=label(250,y+19,state,c)
    elif key=='text-redline-replay':
        z=box(38,38,320,70)+box(38,119,320,70)+label(52,58,'MODEL  /  2F',SOFT)+label(52,139,'LAYOUT1  /  30',SOFT)+label(53,87,'CHECK DIMENSION',INK,15)+label(53,168,'VERIFY CLEARANCE' if after else 'CHECK DIMENSION',mint,15)
    elif key=='symbol-library-check':
        z=box(41,39,311,144)+box(84,74,222,75,mint)+label(53,56,'SAMPLE')+label(96,91,'INNER')+line('M123 131l137 -29','#fa8f76',3)+dot(42,182)+label(50,202,'Base (2, 3, 0)')
        if after:z+=label(177,171,'Fixed layer + color',GOLD)
    elif key=='pdf-redline-queue':
        z=box(67,21,223,178,SOFT)+line('M84 44h180 M87 112l62 -35 80 52 M87 121l62 -35 80 52',RULE)+dot(114,65,5,GOLD)+label(124,65,'p1-1')
        if after:z+=box(145,144,214,37,MINT)+label(154,166,'Confirm clearance at the fixture.')
    elif key=='autolisp-workbench':
        z=box(30,42,337,127)+label(46,67,'hello.lsp',SOFT)+label(46,97,'(defun c:AWHELLO ( / )',INK,12)+label(54,120,'(princ "Revision 1 loaded."))',MINT,11)
        if after:z+=label(47,153,'Build 35de97426876d3dd',GOLD)
    else:
        z=line('M43 140l72 -66',SOFT,2)+line('M137 144a30 30 0 0 1 60 0',mint,2)+dot(236,92,18,SOFT)+box(288,121,31,31,mint)+line('M54 173q52 -30 91 -7t84 0',mint,2)
        z+=label(43,199,'Five model-space entities  /  R2000 fixture')
    return raster(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 226">{z}</svg>',size)

def scene(key,v,after,size):
    return wf_art(key,after,size) if v['kind']=='Workflow' else native_art(v['command'],after,size)

def banner(key,v):
    im=Image.new('RGB',(1600,508),DARK);d=ImageDraw.Draw(im)
    d.rectangle((0,0,14,508),fill=MINT);paste_logo(im,65,45,240)
    d.line((65,130,681,130),fill=RULE)
    txt(d,(66,158),v['kind'].upper()+'   /   '+('FIELD GUIDE' if v['kind']=='Workflow' else 'COMMAND ATLAS'),19,MINT,True)
    name=key if v['kind']!='Workflow' else v['title']
    s=76
    while max((d.textlength(w,font=font(s,True)) for w in name.split()),default=0)>665:s-=2
    end=lines(d,(61,203),name,680,s,s+4,INK,True)
    sub=(v['title'] if v['kind']=='AutoLISP' else ('Featured command   /   '+v['command'] if v['kind']=='Suite' else v['group']))
    lines(d,(66,end+15),sub,655,31,37,SOFT)
    d.rectangle((759,0,1599,508),fill=BG);grid(im,(760,0,1600,508),37)
    art=scene(key,v,True,(785,442));im.paste(art,(778,27),art)
    d.line((760,0,760,508),fill=RULE,width=2)
    for x,y,k in [(782,24,1),(1575,483,-1)]:
        d.line((x,y,x+20*k,y),fill=GOLD,width=2);d.line((x,y,x,y+20*k),fill=GOLD,width=2)
    txt(d,(65,463),'STREETDESIGNSTUDIO.GITHUB.IO',15,SOFT,mono=True)
    return im

def summary_output(run):
    out=run['output']
    if not out:return ''
    try:
        obj=json.loads(out)
        if isinstance(obj,dict):
            ks=[k for k in ('status','match','radius','objects','definition') if k in obj]
            if ks:
                k=ks[0];return f'"{k}": '+json.dumps(obj[k])
    except ValueError:pass
    rows=out.splitlines()
    if len(rows)>1 and ',' in rows[0]:
        # Retain the row verbatim; long rows are shown in the transcript below the GIF.
        return rows[1] if len(rows[1])<100 else ''
    return rows[0][:105]

def steps(key,v):
    if v['kind']=='Workflow':
        result=[]
        for run in v['runs']:
            result.append(('$ ',run['command'],False))
            ans=summary_output(run)
            if ans:result.append(('',ans,True))
        return result+v.get('native',[])
    cmds=[('Command: ',v['command'],False)]
    if v['kind']=='Suite':cmds.insert(0,('Command: ',f'(load "{key}")',False))
    for i,prompt in enumerate(v['prompts']):
        cmds.append(('',prompt,True))
        answers=v.get('answers',[])
        if i<len(answers):
            cmds.append((prompt+' ',answers[i],False))
    return cmds

def base_frame(key,v,after):
    im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
    d.rectangle((0,0,W,62),fill=DARK);paste_logo(im,23,13,166)
    txt(d,(224,22),('CAD WORKBENCH' if v['kind']=='Workflow' else 'MODEL SPACE')+'   /   '+key,19,INK,True)
    txt(d,(1161,23),'ILLUSTRATED WALKTHROUGH',15,SOFT,True)
    d.rectangle((0,62,W,101),fill='#293a42')
    for x,t in [(24,'Model'),(120,'Layers'),(226,'Annotation'),(373,'View'),(458,'Properties')]:txt(d,(x,73),t,17,INK,x==24)
    d.line((22,99,78,99),fill=MINT,width=3)
    grid(im,(0,103,1024,640),40)
    txt(d,(24,121),'[ Top ]   [ 2D Wireframe ]' if v['kind']!='Workflow' else '[ Example ]   [ Drawing / data view ]',16,SOFT,mono=True)
    pict=scene(key,v,after,(842,476));im.paste(pict,(92,150),pict)
    d.line((28,606,66,606),fill='#f19986',width=2);d.line((28,606,28,567),fill=MINT,width=2)
    txt(d,(71,600),'X',14,SOFT);txt(d,(23,549),'Y',14,SOFT)
    d.rectangle((1025,103,W,640),fill=PANEL);d.line((1025,103,1025,640),fill=RULE)
    txt(d,(1056,133),v['kind'].upper()+'   /   '+('RESULT' if after else 'EXAMPLE'),16,MINT,True)
    title=v['command'] if v['kind']!='Workflow' else v['title']
    size=44
    while any(d.textlength(w,font=font(size,True))>354 for w in title.split()):size-=1
    y=lines(d,(1053,179),title,354,size,size+6,INK,True)
    y=lines(d,(1057,y+16),v['group'],342,21,26,SOFT)
    y+=31;d.line((1057,y,1408,y),fill=RULE)
    lines(d,(1056,y+22),v['description'],344,22,29,INK)
    d.rectangle((0,640,W,772),fill='#172a32');d.line((0,640,W,640),fill='#6c898b')
    txt(d,(25,654),'TERMINAL' if v['kind']=='Workflow' else 'COMMAND LINE',14,MINT,True)
    d.rectangle((0,772,W,H),fill=DARK)
    txt(d,(22,784),'MODEL     /     '+('FIXTURE OUTPUT' if v['kind']=='Workflow' else 'UCS'),15,SOFT,True)
    txt(d,(1122,784),'SDS    /    CAD FIELD GUIDE',15,SOFT,True)
    return im

def gif(key,v,dest):
    before,after=[base_frame(key,v,x) for x in (False,True)]
    items=steps(key,v)
    # Single palette per clip prevents flashing between otherwise identical CAD frames.
    sample=Image.new('RGB',(720,810));sample.paste(before.resize((720,405)),(0,0));sample.paste(after.resize((720,405)),(0,405))
    palette=sample.quantize(colors=232,method=Image.Quantize.MEDIANCUT)
    pal=palette.getpalette(); from PIL import ImageColor
    additions=[GOLD,MINT,INK,SOFT,BG,RULE,DARK]
    for i,c in enumerate(additions):pal[(232+i)*3:(233+i)*3]=list(ImageColor.getrgb(c))
    palette.putpalette(pal);last=None
    with dest.open('wb') as fp:
        def emit(frame,delay):
            nonlocal last
            im=frame.quantize(palette=palette,dither=Image.Dither.NONE)
            if last is None:
                for chunk in GifImagePlugin.getheader(im,info={'loop':0})[0]:fp.write(chunk)
                bounds=(0,0,W,H)
            else:
                # Compare *indices*, irrespective of equal-luminance CAD colors.
                bounds=ImageChops.difference(Image.frombytes('L',last.size,last.tobytes()),Image.frombytes('L',im.size,im.tobytes())).getbbox() or (0,0,1,1)
            for chunk in GifImagePlugin.getdata(im.crop(bounds),offset=bounds[:2],duration=delay,disposal=1):fp.write(chunk)
            last=im
        history=''; prev=(782,431)
        pts=v.get('points',[])
        native_phase=False
        for j,(prefix,msg,system) in enumerate(items):
            if v['kind']=='Workflow' and prefix=='Command: ':
                native_phase=True
            if j and pts:
                px,py=pts[min(j-1,len(pts)-1)];target=(int(92+842*px/400),int(150+476*py/226))
            else:target=prev
            total=14 if system else max(16,min(36,len(msg)))
            for i in range(total+1):
                t=i/total;smooth=t*t*(3-2*t)
                frame=before.copy();d=ImageDraw.Draw(frame)
                if native_phase:
                    d.rectangle((0,641,510,678),fill='#172a32')
                    txt(d,(25,654),'AUTOCAD COMMAND LINE   /   ILLUSTRATED HOST STEP',14,MINT,True)
                txt(d,(25,680),history[:103],19,SOFT,mono=True)
                active=prefix+(msg if system else msg[:math.ceil(t*len(msg))])
                fs=min(27,max(16,int(2250/max(1,len(prefix+msg)))))
                txt(d,(25,719),active,fs,INK,mono=True)
                x=25+int(d.textlength(active,font=font(fs,mono=True)))+4
                d.line((x,718,x,743),fill=MINT,width=2)
                if pts and j and v['kind']!='Workflow':
                    cx=round(prev[0]+(target[0]-prev[0])*smooth);cy=round(prev[1]+(target[1]-prev[1])*smooth)
                    d.line((cx-20,cy,cx+20,cy),fill=MINT);d.line((cx,cy-20,cx,cy+20),fill=MINT);d.rectangle((cx-4,cy-4,cx+4,cy+4),outline=INK)
                emit(frame,1000 if i==total else 50)
            history=prefix+msg;prev=target
        # Wipe the overlay across the same extent, so changes can be tracked in place.
        for i in range(1,19):
            t=i/18;s=t*t*(3-2*t);edge=round(s*1025);frame=after.copy()
            if v.get('command')=='CPLAN' and i<18:
                frame.paste(before.crop((0,103,1025,640)),(0,103))
                model=Image.new('RGB',(842,476),BG);grid(model,(0,0,842,476),40)
                parts=ART['CPLAN']
                svg=parts[1].replace('rotate(-28 200 120)',f'rotate({-28*(1-s):.4f} 200 120)')
                saved=parts[1];parts[1]=svg
                art=native_art('CPLAN',False,(842,476));parts[1]=saved
                model.paste(art,(0,0),art);frame.paste(model,(92,150))
            elif edge<1025:frame.paste(before.crop((edge,102,1025,639)),(edge,102))
            d=ImageDraw.Draw(frame)
            if i<18 and v.get('command')!='CPLAN':d.line((edge,145,edge,625),fill=MINT,width=2)
            txt(d,(25,680),history[:108],18,SOFT,mono=True)
            if native_phase:
                d.rectangle((0,641,510,678),fill='#172a32')
                txt(d,(25,654),'AUTOCAD COMMAND LINE   /   ILLUSTRATED HOST STEP',14,MINT,True)
            txt(d,(25,719),'$' if v['kind']=='Workflow' and not native_phase else 'Command:',26,INK,mono=True)
            emit(frame,2200 if i==18 else 50)
        fp.write(b';')

def folder(key):
    return ROOT/'visuals'/key

def build(key):
    v=CASES[key];dest=folder(key);dest.mkdir(exist_ok=True)
    if key in WORK:
        dest=ROOT/'capabilities'/key/'media'
        poster,animation=dest/'header.png',dest/'walkthrough.gif'
    else:
        poster,animation=dest/'banner.png',dest/'demo.gif'
    b=banner(key,v);b.save(poster,optimize=True)
    gif(key,v,animation)
    return key

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('cases',nargs='*');p.add_argument('--jobs',type=int,default=2);a=p.parse_args()
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(max_workers=a.jobs) as pool:
        for k in pool.map(build,a.cases or sorted(CASES)): print(k,flush=True)
