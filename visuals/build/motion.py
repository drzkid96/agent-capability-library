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


def base_frame(key, case, engine, after=False, paint_art=True):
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

    if paint_art:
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


def change_frame(key, case, engine, before, after, t, diff_mask, bounds,
                 clean=None):
    """Animate the actual SVG transform for rotations, not translucent copies."""
    if t >= 1:
        return after.copy()

    angles = {
        'CPLAN': (1, 'rotate(-28 200 120)', -28*(1-t), '200 120', False),
        'RROT': (2, 'rotate(-32 100 170)', -32*t, '100 170', True),
        'RTAX': (2, 'rotate(-28.6 222 128)', -28.6*t, '222 128', True),
        'DYNROTBLOCK': (2, 'rotate(-40 270 120)', -40*t, '270 120', True),
    }
    if key in angles and clean is not None:
        ix, old, angle, center, output = angles[key]
        parts = engine.ART[key]
        original = parts[ix]
        if old not in original:
            raise ValueError(f'{key}: expected source rotation transform missing')
        parts[ix] = original.replace(old, f'rotate({angle:.3f} {center})')
        try:
            art = engine.native_art(key, output, (PLOT_W, PLOT_H))
        finally:
            parts[ix] = original
        frame = clean.copy()
        frame.paste(art, (PLOT_X, PLOT_Y), art)
        return frame

    # Xref statuses and printed fixture reports must remain readable: do not
    # interpolate different strings as overlapping/transparent letterforms.
    if key in ('XRL','XRLA','XRESETLAYERS') or case['kind'] == 'Workflow':
        return before.copy() if t < .50 else after.copy()

    group = case.get('group','').lower()
    constructing = 'construct' in group or 'split, join' in group
    if constructing and bounds:
        x0,y0,x1,y1 = bounds
        edge = round(x0 + (x1-x0)*t)
        sweep = Image.new('L', before.size, 0)
        ImageDraw.Draw(sweep).rectangle((x0,y0,edge,y1), fill=255)
        mask = ImageChops.multiply(sweep, diff_mask)
        return Image.composite(after, before, mask)

    # A discrete CAD state change is clearer than two overlapping sets of
    # text, blocks, or linework. Only known geometry and transforms animate
    # continuously; all other source-guided states switch without ghosting.
    return before.copy() if t < 0.5 else after.copy()


def feedback(key, case):
    if case['kind']=='Workflow':
        return '$ [scan complete]' if key == 'xref-handoff' else '$ [step complete]'
    known = {
        'CPLAN': 'UCS aligned / view restored',
        'BQSEL': 'matching block references selected',
        'RCURVE': 'reverse curve drawn',
        'RROT': 'selection rotated',
        'RTAX': 'text rotated to line direction',
        'XRL': 'xref reload completed',
        'VPL': 'viewport locked',
    }
    if key in known:
        return 'Command:  [' + known[key] + ']'
    group = case.get('group','').lower()
    return ('Command:  [selection updated]' if
            ('select' in group or 'find text' in group)
            else 'Command:  [operation applied]')


def comparison(key, case, engine):
    """Large before/after drafting fixture, cropped to readable model space."""
    width = engine.W
    model_top, model_bottom = 80, MODEL_BOTTOM
    art_height = model_bottom-model_top
    header, pad = 52, 12
    output = Image.new('RGB',(width, 2*(art_height+header)+pad),'#111e25')
    d = ImageDraw.Draw(output)
    for i, (stage, changed) in enumerate((('BEFORE  /  ORIGINAL',False),
                                           ('AFTER  /  COMMAND RESULT',True))):
        y = pad+i*(art_height+header)
        d.rectangle((0,y,width,y+header),fill='#263942')
        engine.txt(d,(23,y+11),stage,24,engine.MINT,True)
        engine.txt(d,(1000,y+13),'SOURCE-GUIDED EXAMPLE',15,engine.SOFT,
                   mono=True)
        frame = base_frame(key,case,engine,changed)
        output.paste(frame.crop((0,model_top,width,model_bottom)),
                     (0,y+header))
    return output


def gif(key, case, dest, engine):
    before = base_frame(key, case, engine, False)
    after = base_frame(key, case, engine, True)
    clean = (base_frame(key, case, engine, False, paint_art=False)
             if key in ('CPLAN','RROT','RTAX','DYNROTBLOCK') else None)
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

        status = feedback(key, case)
        for j in range(1,15):
            t=j/14
            frame=change_frame(key,case,engine,before,after,t,diff_mask,bounds,clean)
            cursor = old_cursor if (j<=3 and targets) else None
            emit(command_text(engine,frame,previous,status,
                              'APPLY CHANGE',cursor=cursor), 75)

        # The result stays on screen long enough to compare with the start.
        result = command_text(engine,after.copy(),previous,
                              status, 'RESULT')
        emit(result, 950)
        fp.write(b';')
