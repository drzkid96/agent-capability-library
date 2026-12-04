"""Build contact sheets from real GIF frames for human visual QA.

A passing duration or frame-count check is not a visual-quality verdict.
Sample actual decoded frames in time order, with timestamps.
"""
from pathlib import Path
import sys
from PIL import Image, ImageDraw, ImageFont
from render import CASES, ROOT

FRAC = (0.02, 0.19, 0.38, 0.53, 0.68, 0.97)
FONT = ImageFont.truetype('DejaVuSansMono.ttf', 19)


def contact(key):
    v = CASES[key]
    path = (ROOT/'capabilities'/key/'media/walkthrough.gif'
            if v['kind']=='Workflow' else ROOT/'visuals'/key/'demo.gif')
    img = Image.open(path)
    times = []
    total = 0
    for j in range(img.n_frames):
        img.seek(j)
        total += img.info.get('duration', 0)
        times.append(total)
    targets = [round(total*f) for f in FRAC]
    chosen = []
    for target in targets:
        idx = next((j for j,ms in enumerate(times) if ms>=target),len(times)-1)
        img.seek(idx)
        chosen.append((idx,img.convert('RGB').resize((720,405)),times[idx]/1000))
    sheet = Image.new('RGB',(1480,1332),'#1d2a32')
    d = ImageDraw.Draw(sheet)
    for n,(idx,frame,seconds) in enumerate(chosen):
        x=10+(n%2)*740;y=10+(n//2)*440
        sheet.paste(frame,(x,y+25))
        d.text((x+6,y+2),f'{key}   FRAME {idx+1}/{img.n_frames}   {seconds:.2f}s',
               fill='#eef4ef',font=FONT)
    target=ROOT/'visuals/review'
    target.mkdir(exist_ok=True)
    sheet.save(target/f'{key}.png', optimize=True)
    return f'{key}: {img.n_frames} frames, {total/1000:.2f}s, review {target/key}.png'


if __name__=='__main__':
    for name in sys.argv[1:]:
        print(contact(name))
