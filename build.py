from pathlib import Path
from string import ascii_uppercase
import cv2
import numpy as np
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.ttLib import TTFont
import strokes

OUT = Path('fonts')
OUT.mkdir(exist_ok=True)
COPY = 'Copyright 2026 The Midgar Type Project Authors'


def draw(spec, weight, incoming=0, outgoing=0):
    mask = np.zeros((1000, 640), np.uint8)
    for path in spec.split(' / '):
        tokens = path.replace('Q', 'Q ').replace('O', 'O ').split()
        if tokens[0] == 'O':
            x, y, w, h = map(int, tokens[1:])
            cv2.ellipse(mask, (100+10*x, 100+10*y), (10*w, 10*h),
                        0, 0, 360, 255, weight)
            continue
        points = []
        while tokens:
            if tokens[0] == 'Q':
                tokens.pop(0)
                start = np.array(points[-1])
                ctrl = np.array([int(tokens.pop(0)), int(tokens.pop(0))])
                end = np.array([int(tokens.pop(0)), int(tokens.pop(0))])
                for t in np.linspace(0, 1, 37)[1:]:
                    points.append((1-t)**2*start + 2*t*(1-t)*ctrl + t*t*end)
            else:
                points.append((int(tokens.pop(0)), int(tokens.pop(0))))
        cv2.polylines(mask, [np.rint(np.array(points)*10+100).astype('int32')],
                      False, 255, weight)
    x0, _, width, _ = cv2.boundingRect(mask)
    if incoming or outgoing:
        for level, edge, direction in [(incoming,x0,-1),(outgoing,x0+width-1,1)]:
            if not level:
                continue
            y = 100 + level*10
            end = edge + (21 if direction<0 else 22)*direction
            start = edge - direction*32
            mask[y-32:y+33,min(start,end):max(start,end)+1]=255
    paths = cv2.findContours(mask, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)[0]
    return [cv2.approxPolyDP(p, 1.6, True)[:, 0, :][::-1] for p in paths], x0, width


def build(style, family, tag):
    modern = style == 'Modern'
    source = strokes.modern if modern else strokes.ancient
    specs = dict(line.split(' ', 1) for line in source.strip().splitlines())
    if style == 'Ancient I':
        specs['E'] = specs['D'] + ' / 4 12 2 19'
    glyphs, metrics, cmap = {}, {}, {}

    def put(name, shape, side, cap='', blank=0):
        pen = TTGlyphPen(None)
        paths, left, width = shape
        advance = blank or width + 2*side
        for path in paths:
            for idx, (x, y) in enumerate(path):
                (pen.lineTo if idx else pen.moveTo)((int(x-left+side), int(830-y)))
            pen.closePath()
        if cap:
            vertices = [(0, 823), (0, 914), (43, 914), (43, 864),
                        (advance, 864), (advance, 823)]
            if cap == 'join':
                vertices = [(0, 823), (0, 864), (advance, 864), (advance, 823)]
            pen.moveTo(vertices[0])
            for pt in vertices[1:]:
                pen.lineTo(pt)
            pen.closePath()
        glyphs[name] = pen.glyph()
        metrics[name] = (advance, 0 if cap or blank or '.in' in name else side)

    put('.notdef', draw('0 0 32 0 32 80 0 80 0 0 / 0 0 32 80', 34), 50)
    put('space', ([], 0, 0), 0, blank=205)
    cmap[32] = cmap[160] = 'space'
    for c, spec in specs.items():
        letter = c in ascii_uppercase
        name = c.lower() if letter else 'uni%04X' % ord(c)
        shape = draw(spec, (59 if modern else 63) if letter else 45)
        side = (61 if modern else 21) if letter else 49
        put(name, shape, side)
        cmap[ord(c.lower())] = name
        if letter:
            cmap[ord(c)] = c if modern else name
            if modern:
                put(c, shape, side, 'start')
                put(c+'.join', shape, side, 'join')
    if not modern:
        put('blank12', ([], 0, 0), 0, blank=315)
        cmap[ord('⑫')] = 'blank12'
    if not modern:
        # Pick a shared horizontal stroke, preferring the lower rail.
        lower = 'abcdefghijklmopqrstuv'
        upper = 'abcfgijmnopqsuvwy'
        exits = {31:'abcdfgjklmnpstwy',14:'bcfghijlmnopqrvwyz'}
        if style=='Ancient I':
            # The marked E in Ancient I also ends on the lower stroke.
            exits[31]+='e'
        rules, nextforms, prevforms = [], {}, {}
        for level, targets in [(31,lower),(14,upper)]:
            for ch in exits[level]:
                nxt = ch+'.out'+str(level)
                put(nxt,draw(specs[ch.upper()],63,0,level),21)
                nextforms.setdefault(ch,[]).append(nxt)
                prevforms.setdefault(level,[]).append(nxt)
                allowed = ''.join(t for t in targets if level==31 or ch not in exits[31] or t not in lower)
                if allowed:
                    rules.append("sub "+ch+"' ["+' '.join(allowed)+"] by "+nxt+";")
        incoming_rules=[]
        for level, targets in [(31,lower),(14,upper)]:
            pairs=[]
            for ch in targets:
                for base in [ch]+nextforms.get(ch,[]):
                    out=int(base.split('out')[1]) if '.out' in base else 0
                    variant=base+'.in'+str(level)
                    put(variant,draw(specs[ch.upper()],63,level,out),21)
                    if out:
                        prevforms[out].append(variant)
                    pairs.append((base,variant))
            incoming_rules.append((level,pairs))
        feature="lookup Exit { "+' '.join(rules)+" } Exit; lookup Entry { "
        for level,pairs in incoming_rules:
            feature+="@prev%d = ["%level+' '.join(prevforms[level])+"]; "
            feature+="sub @prev%d ["%level+' '.join(a for a,b in pairs)+"]' by ["+' '.join(b for a,b in pairs)+"]; "
        feature+=" } Entry; feature calt { lookup Exit; lookup Entry; } calt;"
    fb = FontBuilder(1000, isTTF=True)
    fb.setupGlyphOrder(list(glyphs))
    fb.setupCharacterMap(cmap)
    fb.setupGlyf(glyphs)
    fb.setupHorizontalMetrics(metrics)
    fb.setupHorizontalHeader(ascent=970, descent=-180)
    fb.setupNameTable(dict(familyName=family, styleName='Regular',
        fullName=family+' Regular', psName=tag+'-Regular',
        uniqueFontIdentifier='0.100;MDGR;'+tag+'-Regular',
        version='Version 0.100', copyright=COPY,
        licenseDescription='SIL Open Font License 1.1',
        licenseInfoURL='https://openfontlicense.org/'))
    fb.setupOS2(sTypoAscender=970, sTypoDescender=-180, usWinAscent=970,
                usWinDescent=180, sxHeight=760, sCapHeight=914)
    fb.setupPost()
    fb.font['head'].fontRevision = 0.1
    if modern:
        caps = ' '.join(ascii_uppercase)
        joined = ' '.join(c+'.join' for c in ascii_uppercase)
        addOpenTypeFeaturesFromString(fb.font, f"""
            languagesystem DFLT dflt;
            languagesystem latn dflt;
            @caps = [{caps}];
            @joins = [{joined}];
            @prev = [{caps} {joined}];
            feature calt {{ sub @prev @caps' by @joins; }} calt;
        """)
    else:
        addOpenTypeFeaturesFromString(fb.font,"languagesystem DFLT dflt; languagesystem latn dflt; "+feature)
    for ext in ('ttf', 'woff2'):
        path = OUT / (tag+'-Regular.'+ext)
        fb.font.flavor = None if ext == 'ttf' else ext
        fb.save(path)
        with TTFont(path) as f:
            assert f.getBestCmap() == cmap
            assert all(f['glyf'][cmap[ord(c)]].numberOfContours > 0
                       for c in ascii_uppercase+'0123456789⑩⑪')
            assert bool(f['glyf'][cmap[ord('⑫')]].numberOfContours) == modern
            print(path, path.stat().st_size)


if __name__ == '__main__':
    for kind in ['Modern', 'Ancient I', 'Ancient II']:
        build(kind, 'Midgar '+kind, 'Midgar'+kind.replace(' ', ''))
