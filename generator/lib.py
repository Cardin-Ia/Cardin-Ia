"""Shared helpers: fonts -> SVG paths (shaped with HarfBuzz), point sampling, colours."""
import math, os, random
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'assets')
FS = os.path.join(HERE, 'node_modules/@fontsource')
FONTS = {
    'serif': f'{FS}/instrument-serif/files/instrument-serif-latin-400-normal.woff2',
    'serif-i': f'{FS}/instrument-serif/files/instrument-serif-latin-400-italic.woff2',
    'sans': f'{FS}/geist-sans/files/geist-sans-latin-400-normal.woff2',
    'sans-m': f'{FS}/geist-sans/files/geist-sans-latin-500-normal.woff2',
    'sans-sb': f'{FS}/geist-sans/files/geist-sans-latin-600-normal.woff2',
    'mono': f'{FS}/geist-mono/files/geist-mono-latin-400-normal.woff2',
    'mono-m': f'{FS}/geist-mono/files/geist-mono-latin-500-normal.woff2',
}

BG = '#06080d'; BG2 = '#0a0d14'; INK = '#eef1f7'; INK2 = '#aab2c4'; INK3 = '#848da1'
GOLD = '#fdb515'; GOLD2 = '#ffd36b'; BLUE = '#5b8cff'; GREEN = '#2bc48a'; BERK = '#003262'

_cache = {}


def _font(name):
    if name not in _cache:
        tt = TTFont(FONTS[name])
        tt.flavor = None
        import io
        buf = io.BytesIO(); tt.save(buf)
        data = buf.getvalue()
        face = hb.Face(data)
        f = hb.Font(face)
        _cache[name] = (tt, f, tt['head'].unitsPerEm)
    return _cache[name]


def shape(text, name):
    tt, f, upem = _font(name)
    buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
    hb.shape(f, buf, {'kern': True, 'liga': True})
    order = tt.getGlyphOrder()
    out, x = [], 0
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        out.append((order[info.codepoint], x + pos.x_offset, pos.y_offset))
        x += pos.x_advance
    return out, x


def text_width(text, name, size, tracking=0):
    _, adv = shape(text, name)
    upem = _font(name)[2]
    return adv * size / upem + tracking * max(len(text) - 1, 0)


def text_d(text, name, size, x=0, y=0, anchor='start', tracking=0, decimals=1):
    """SVG path data for text with baseline at y."""
    tt, f, upem = _font(name)
    glyphs, adv = shape(text, name)
    s = size / upem
    w = adv * s + tracking * max(len(text) - 1, 0)
    if anchor == 'middle': x -= w / 2
    elif anchor == 'end': x -= w
    gs = tt.getGlyphSet()
    parts = []
    for i, (g, gx, gy) in enumerate(glyphs):
        pen = SVGPathPen(gs, ntos=lambda v: (f'{v:.{decimals}f}').rstrip('0').rstrip('.') or '0')
        tp = TransformPen(pen, (s, 0, 0, -s, x + gx * s + tracking * i, y - gy * s))
        gs[g].draw(tp)
        parts.append(pen.getCommands())
    return ''.join(parts), w


def text_points(text, name, size, W, H, x, y, anchor='middle', step=4.0, jitter=1.2, seed=1, tracking=0):
    """Sample points inside the text fill (raster mask, jittered grid)."""
    import cairocffi as cairo
    from fontTools.pens.cairoPen import CairoPen
    tt, f, upem = _font(name)
    glyphs, adv = shape(text, name)
    s = size / upem
    w = adv * s + tracking * max(len(text) - 1, 0)
    if anchor == 'middle': x -= w / 2
    surf = cairo.ImageSurface(cairo.FORMAT_A8, W, H)
    ctx = cairo.Context(surf)
    gs = tt.getGlyphSet()
    for i, (g, gx, gy) in enumerate(glyphs):
        ctx.save()
        ctx.translate(x + gx * s + tracking * i, y - gy * s)
        ctx.scale(s, -s)
        gs[g].draw(CairoPen(gs, ctx))
        ctx.restore()
    ctx.fill()
    surf.flush()
    stride = surf.get_stride(); data = bytes(surf.get_data())
    rnd = random.Random(seed)
    pts = []
    yy = 0.0
    while yy < H:
        xx = (yy / step % 2) * step / 2
        while xx < W:
            px = xx + rnd.uniform(-jitter, jitter); py = yy + rnd.uniform(-jitter, jitter)
            ix, iy = int(px), int(py)
            if 0 <= ix < W and 0 <= iy < H and data[iy * stride + ix] > 127:
                pts.append((px, py))
            xx += step
        yy += step * 0.866
    return pts


def f1(v):
    s = f'{v:.1f}'
    return s[:-2] if s.endswith('.0') else s


def f2(v):
    s = f'{v:.2f}'.rstrip('0').rstrip('.')
    return s if s not in ('', '-0') else '0'
