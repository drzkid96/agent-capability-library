"""Operation-first, source-guided CAD GIF renderer.

These are illustrative walkthroughs, not recordings of AutoCAD. The command
transcript remains in each guide. The GIF depicts the operation, not typing.
"""
from PIL import Image, ImageDraw, ImageChops, ImageColor, GifImagePlugin

# Keep the drawing large. The command line belongs below model space.
PLOT_X, PLOT_Y = 215, 92
PLOT_W, PLOT_H = 1010, 570
MODEL_BOTTOM = 673
COLOR_BG = '#101d24'
COLOR_TOP = '#243038'
COLOR_CMD = '#1a2c34'
COLOR_BLUE = '#59b8f3'


def base_frame(key, case, engine, after=False):
    w, h = engine.W, engine.H
    im = Image.new('RGB', (w, h), COLOR_BG)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, w, 42), fill='#17242b')
    engine.paste_logo(im, 17, 8, 110)
    engine.txt(d, (154, 12),
               ('fixture.dxf  |  REVIEW' if case['kind']=='Workflow'
                else 'Drawing1.dwg  |  MODEL'), 17, engine.INK, mono=True)
    engine.txt(d, (1100, 13), 'CAD ILLUSTRATION  /  NOT A CAPTURE', 14,
               engine.SOFT, mono=True)
    d.rectangle((0, 42, w, 79), fill=COLOR_TOP)
    engine.txt(d, (18, 51), 'Fixture' if case['kind']=='Workflow' else 'Model',
               19, engine.INK, True)
    engine.txt(d, (119, 52), 'Layout1', 17, engine.SOFT)
    engine.txt(d, (246, 52), 'Top  |  2D Wireframe', 16, engine.SOFT, mono=True)
    d.line((12, 77, 86, 77), fill=engine.MINT, width=2)
    engine.grid(im, (0, 80, w, MODEL_BOTTOM), step=40)

    art = engine.scene(key, case, after, (PLOT_W, PLOT_H))
    im.paste(art, (PLOT_X, PLOT_Y), art)
    # UCS icon and familiar, subdued model-space chrome.
    d.line((34, 624, 34, 588), fill='#7ace98', width=2)
    d.line((34, 624, 72, 624), fill='#eaa96d', width=2)
    engine.txt(d, (25, 570), 'Y', 13, engine.SOFT, mono=True)
    engine.txt(d, (75, 618), 'X', 13, engine.SOFT, mono=True)

    d.rectangle((0, 674, w, 777), fill=COLOR_CMD)
    d.line((0, 674, w, 674), fill='#42555d', width=2)
    engine.txt(d, (20, 682), 'COMMAND LINE', 13, engine.SOFT, True)
    d.rectangle((0, 777, w, h), fill='#1a252e')
    engine.txt(d, (18, 784), 'FIXTURE' if case['kind']=='Workflow' else 'MODEL',
               15, engine.INK, True, mono=True)
    engine.txt(d, (175, 784), 'GRID   SNAP   ORTHO   OSNAP', 14,
               engine.SOFT, mono=True)
    engine.txt(d, (1125, 784), key + '  /  SOURCE-GUIDED', 13,
               engine.SOFT, mono=True)
    return im


def command_text(engine, im, previous, active, phase, cursor=None, selection=None):
    d = ImageDraw.Draw(im)
    # The console is unambiguously a command line, not a second infographic.
    d.rectangle((0, 698, engine.W, 774), fill=COLOR_CMD)
    engine.txt(d, (21, 701), previous[-112:], 17, engine.SOFT, mono=True)
    line = active if len(active) <= 108 else active[:105] + '...'
    engine.txt(d, (21, 731), line, 21, engine.INK, mono=True)
    d.rectangle((0, 80, 205, 111), fill=COLOR_BG)
    engine.txt(d, (17, 84), phase, 16, engine.MINT, True)
    if selection is not None:
        x0, y0, x1, y1 = selection
        x0, y0 = max(5, x0-7), max(111, y0-7)
        x1, y1 = min(engine.W-6, x1+7), min(MODEL_BOTTOM-8, y1+7)
        if x0 < x1 and y0 < y1:
            d.rectangle((x0, y0, x1, y1), outline=COLOR_BLUE, width=2)
            for x, y in ((x0,y0),(x0,y1),(x1,y0),(x1,y1)):
                d.rectangle((x-4,y-4,x+4,y+4), fill=COLOR_BLUE)
    if cursor:
        x, y = cursor
        x, y = int(x), int(y)
        d.line((x-19,y,x-5,y), fill=engine.INK, width=1)
        d.line((x+5,y,x+19,y), fill=engine.INK, width=1)
        d.line((x,y-19,x,y-5), fill=engine.INK, width=1)
        d.line((x,y+5,x,y+19), fill=engine.INK, width=1)
        d.rectangle((x-4,y-4,x+4,y+4), outline=COLOR_BLUE, width=2)
    return im


def prompt_cards(key, case, engine):
    """Two informative interactions, drawn from the full documented transcript."""
    items = engine.steps(key, case)
    if case['kind'] == 'Workflow':
        cmds = [(p + msg).strip() for p,msg,system in items if not system]
        if len(cmds) > 2:
            return [cmds[0], cmds[-1]]
        return cmds
    pairs = [(p + msg).strip() for p,msg,system in items
             if not system and not p.startswith('Command: ')]
    if pairs:
        return pairs[:2]
    prompts = [msg for p,msg,system in items if system]
    return prompts[:2]


def point_targets(case):
    pts = case.get('points', [])
    results = []
    for pair in pts[:2]:
        if (isinstance(pair, list) and len(pair) == 2
                and all(isinstance(n,(int,float)) for n in pair)):
            results.append((PLOT_X + PLOT_W*pair[0]/400,
                            PLOT_Y + PLOT_H*pair[1]/226))
    return results


def change_frame(key, case, engine, before, after, t, diff_mask, bounds):
    """Reveal only changed drafting entities; never wipe the entire viewport."""
    if t >= 1:
        return after.copy()
    if case.get('command') == 'CPLAN':
        parts = engine.ART['CPLAN']
        original = parts[1]
        if 'rotate(-28 200 120)' in original:
            parts[1] = original.replace('rotate(-28 200 120)',
                                        f'rotate({-28*(1-t):.3f} 200 120)')
            try:
                art = engine.native_art('CPLAN', False, (PLOT_W, PLOT_H))
            finally:
                parts[1] = original
            frame = before.copy()
            d = ImageDraw.Draw(frame)
            d.rectangle((PLOT_X,PLOT_Y,PLOT_X+PLOT_W,PLOT_Y+PLOT_H),
                        fill=COLOR_BG)
            engine.grid(frame, (PLOT_X,PLOT_Y,PLOT_X+PLOT_W,PLOT_Y+PLOT_H),
                        step=40)
            frame.paste(art, (PLOT_X,PLOT_Y), art)
            return frame
    group = case.get('group','').lower()
    # A line created across the model should visibly grow from its first
    # changed point; moved/rotated/selected entities instead cross-fade.
    constructing = 'construct' in group or 'split, join' in group
    if constructing and bounds:
        x0,y0,x1,y1 = bounds
        edge = round(x0 + (x1-x0)*t)
        sweep = Image.new('L', before.size, 0)
        ImageDraw.Draw(sweep).rectangle((x0,y0,edge,y1), fill=255)
        mask = ImageChops.multiply(sweep, diff_mask)
        return Image.composite(after, before, mask)
    return Image.blend(before, after, t)


def gif(key, case, dest, engine):
    before = base_frame(key, case, engine, False)
    after = base_frame(key, case, engine, True)
    w, h = before.size
    sample = Image.new('RGB', (720,810))
    sample.paste(before.resize((720,405)), (0,0))
    sample.paste(after.resize((720,405)), (0,405))
    palette = sample.quantize(colors=234, method=Image.Quantize.MEDIANCUT)
    colors = palette.getpalette()
    for i, c in enumerate((engine.GOLD,engine.MINT,engine.INK,engine.SOFT,
                           COLOR_BLUE,COLOR_BG,COLOR_CMD)):
        colors[(234+i)*3:(235+i)*3] = list(ImageColor.getrgb(c))
    palette.putpalette(colors)

    delta = ImageChops.difference(before, after).convert('L')
    diff_mask = delta.point(lambda q: 255 if q >= 13 else 0)
    bounds = diff_mask.getbbox()
    prompts = prompt_cards(key, case, engine)
    targets = point_targets(case)
    transcript = engine.steps(key, case)
    start = (transcript[0][0] + transcript[0][1]) if transcript else 'Command: '+key
    if case['kind'] == 'Suite':
        start = 'Command: ' + case['command']
    previous = ''
    old_cursor = targets[0] if targets else None

    last = None
    with dest.open('wb') as fp:
        def emit(frame, millis):
            nonlocal last
            indexed = frame.quantize(palette=palette, dither=Image.Dither.NONE)
            if last is None:
                for block in GifImagePlugin.getheader(indexed, info={'loop':0})[0]:
                    fp.write(block)
                crop = (0,0,w,h)
            else:
                a = Image.frombytes('L', last.size, last.tobytes())
                b = Image.frombytes('L', indexed.size, indexed.tobytes())
                crop = ImageChops.difference(a,b).getbbox() or (0,0,1,1)
            for block in GifImagePlugin.getdata(indexed.crop(crop),
                     offset=crop[:2], duration=millis, disposal=1):
                fp.write(block)
            last = indexed

        # Show the real first executable command immediately; no empty intro.
        emit(command_text(engine,before.copy(),'',start,'BEFORE / RUN'), 560)
        if case['kind'] == 'Suite':
            current = 'Command: ' + case['command']
            emit(command_text(engine,before.copy(),start,current,
                              'RUN FEATURED COMMAND'), 380)
            previous = current
        else:
            previous = start

        for i, card in enumerate(prompts):
            target = targets[min(i,len(targets)-1)] if targets else None
            if target and old_cursor:
                for j in range(1,5):
                    t = j/4
                    pos=(old_cursor[0]+(target[0]-old_cursor[0])*t,
                         old_cursor[1]+(target[1]-old_cursor[1])*t)
                    emit(command_text(engine,before.copy(),previous,card,
                                      'PICK / INPUT',cursor=pos), 75)
            else:
                emit(command_text(engine,before.copy(),previous,card,
                                  'PICK / INPUT',cursor=target), 270)
            emit(command_text(engine,before.copy(),previous,card,
                              'PICK / INPUT',cursor=target), 190)
            old_cursor = target
            previous = card

        select = ('select' in case.get('group','').lower() or
                  'find text' in case.get('group','').lower())
        for j in range(1,15):
            t=j/14
            frame=change_frame(key,case,engine,before,after,t,diff_mask,bounds)
            mark = bounds if select and j<=5 else None
            cursor = old_cursor if (j<=3 and targets) else None
            emit(command_text(engine,frame,previous,
                              ('$  [fixture updated]' if case['kind']=='Workflow'
                               else 'Command:  [drawing updated]'),
                              'APPLY CHANGE',cursor=cursor,selection=mark), 75)

        # The result stays on screen long enough to compare with the start.
        result = command_text(engine,after.copy(),previous,
                              ('$  [complete]' if case['kind']=='Workflow' else
                               'Command:  [complete]'), 'RESULT')
        emit(result, 950)
        fp.write(b';')
