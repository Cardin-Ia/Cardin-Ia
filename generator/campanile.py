"""A particle hologram of Sather Tower (the Campanile) spinning in 3D.

Every particle orbits the vertical axis. Seen through a camera tilted down by A,
a point at height y and radius R traces an ellipse on screen:
    X = R cos(wt + phi),   Y = -y cos A + R sin A sin(wt + phi)
Both terms are cosines, so each is one CSS animation (easeInOutSine, alternate)
with a phase given by a negative animation-delay. Depth drives the opacity.
"""
import math, random
from lib import *

rnd = random.Random(11)
W, H = 460, 580
CX, BASE = 230, 478
S = 22.5
A = math.radians(17)
T = 16  # seconds per turn

P = []  # (x, y, z, kind)

def seg(p, q, n, kind='t', jit=0.0):
    for i in range(n + 1):
        u = i / n
        P.append(tuple(p[k] + (q[k] - p[k]) * u + rnd.uniform(-jit, jit) for k in range(3)) + (kind,))

def square(y, h, n, kind='t'):
    c = [(-h, y, -h), (h, y, -h), (h, y, h), (-h, y, h)]
    for i in range(4):
        seg(c[i], c[(i + 1) % 4], n, kind)

def face_pts(fn, n, kind='t'):
    for _ in range(n):
        P.append(fn(rnd.random(), rnd.random()) + (kind,))

def on_faces(local, kind='t'):
    """local(u)->(s, y) on a face, s in [-1,1] across; replicate onto 4 faces at half-width 1.0."""
    for (s, y) in local:
        P.append((s, y, 1.0, kind)); P.append((-s, y, -1.0, kind))
        P.append((1.0, y, -s, kind)); P.append((-1.0, y, s, kind))

# plinth and base
square(0.0, 1.32, 12); square(0.55, 1.32, 12)
for sx, sz in [(-1, -1), (1, -1), (1, 1), (-1, 1)]:
    seg((1.32 * sx, 0, 1.32 * sz), (1.32 * sx, 0.55, 1.32 * sz), 3)
# shaft corners
for sx, sz in [(-1, -1), (1, -1), (1, 1), (-1, 1)]:
    seg((sx, 0.62, sz), (sx, 11.0, sz), 34)
# panel lines + window slits on each face
loc = []
for s in (-0.55, 0.55):
    for i in range(18): loc.append((s, 1.4 + i * (7.6 / 17)))
for i in range(7): loc.append((0, 2.0 + i * 0.9))

on_faces(loc)
# sparse skin
for _ in range(14):
    s, y = rnd.uniform(-1, 1), rnd.uniform(0.7, 11)
    on_faces([(s, y)], 's')
# clock faces
cl = []
for i in range(22):
    t = i / 22 * 2 * math.pi; cl.append((0.48 * math.cos(t), 9.85 + 0.48 * math.sin(t)))
for i in range(5): cl.append((0, 9.85 + i * 0.07))          # hour hand
for i in range(6): cl.append((i * 0.065, 9.85 - i * 0.03))   # minute hand
on_faces(cl, 'c')
# cornice + belfry
square(11.0, 1.12, 10); square(11.18, 1.12, 10)
for sx, sz in [(-1, -1), (1, -1), (1, 1), (-1, 1)]:
    seg((1.05 * sx, 11.18, 1.05 * sz), (1.05 * sx, 13.3, 1.05 * sz), 10)
arch = []
for c in (-0.62, 0.0, 0.62):
    for side in (-0.21, 0.21):
        for i in range(5): arch.append((c + side, 11.45 + i * 0.29))
    for i in range(7):
        t = math.pi * i / 6; arch.append((c + 0.21 * math.cos(t), 12.6 + 0.21 * math.sin(t)))
on_faces([(s * 1.05, y) for s, y in arch])
square(13.3, 1.16, 10); square(13.5, 1.16, 10)
# roof pyramid
apex = (0, 16.9, 0)
for sx, sz in [(-1, -1), (1, -1), (1, 1), (-1, 1)]:
    seg((1.08 * sx, 13.5, 1.08 * sz), apex, 18)
for _ in range(36):
    u, v = rnd.random(), rnd.random()
    h = 1.08 * (1 - v)
    s = rnd.uniform(-h, h); y = 13.5 + v * 3.4
    k = rnd.randrange(4)
    p = [(s, y, h), (-s, y, -h), (h, y, -s), (-h, y, s)][k]
    P.append(p + ('s',))
# lantern + finial
square(16.9, 0.2, 3); square(17.45, 0.2, 3)
for sx, sz in [(-1, -1), (1, -1), (1, 1), (-1, 1)]:
    seg((0.2 * sx, 16.9, 0.2 * sz), (0.2 * sx, 17.45, 0.2 * sz), 3)
seg((0, 17.45, 0), (0, 18.3, 0), 6, 'c')
# floor platform rings (dashed so the spin reads)
for R, n in ((2.4, 54), (3.4, 78), (4.4, 102)):
    for i in range(n):
        t = i / n * 2 * math.pi
        if (i // 6) % 3 == 2: continue
        P.append((R * math.cos(t), 0, R * math.sin(t), 'f'))
for _ in range(60):
    r = 4.4 * math.sqrt(rnd.random()); t = rnd.uniform(0, 2 * math.pi)
    if r > 1.5: P.append((r * math.cos(t), 0, r * math.sin(t), 'f'))
# helix stream around the tower
for i in range(150):
    u = i / 150
    t = u * 2.5 * 2 * math.pi
    if (i // 5) % 4 == 3: continue
    R = 2.7 - u * 0.9
    P.append((R * math.cos(t), 1.2 + u * 14.5, R * math.sin(t), 'h'))

print('particles', len(P))

TWO = 2 * math.pi
els = []
for (x, y, z, kind) in P:
    R = math.hypot(x, z)
    phi = math.atan2(z, x)
    dx = -((phi % TWO) / TWO) * T
    dy = -(((phi - math.pi / 2) % TWO) / TWO) * T
    cy = BASE - y * math.cos(A) * S
    r = {'t': 1.25, 's': 0.9, 'c': 1.35, 'f': 1.05, 'h': 1.4}[kind]
    cls = {'t': '', 's': ' class="s"', 'c': ' class="c"', 'f': ' class="f"', 'h': ' class="h"'}[kind]
    els.append(f'<g transform="translate({CX} {f1(cy)})" style="--r:{f1(R * S)}px;--k:{f1(R * S * math.sin(A))}px;--p:{f2(dx)}s;--q:{f2(dy)}s"><g class="x"><g class="y"><circle{cls} r="{r}"/></g></g></g>\n')

hud_title, _ = text_d('SATHER TOWER', 'mono-m', 11, 24, 36, tracking=2.4)
hud_sub, _ = text_d('307 ft  ·  particle model', 'mono', 10.5, 24, 54)
hud_live, _ = text_d('LIVE', 'mono-m', 10, W - 36, 54, anchor='end', tracking=2)
foot, _ = text_d('UC BERKELEY  ·  EST. 1914', 'mono', 10, 24, H - 24, tracking=1.5)
foot2, _ = text_d('360° / 16 s', 'mono', 10, W - 24, H - 24, anchor='end')

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="A rotating 3D particle model of Sather Tower, the Berkeley Campanile">
<title>Sather Tower, rotating particle model</title>
<defs>
  <radialGradient id="g1" cx="50%" cy="55%" r="55%"><stop offset="0" stop-color="{BLUE}" stop-opacity=".22"/><stop offset=".6" stop-color="{BERK}" stop-opacity=".18"/><stop offset="1" stop-color="{BG}" stop-opacity="0"/></radialGradient>
  <radialGradient id="g2" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="{GOLD}" stop-opacity=".35"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient>
  <linearGradient id="scan" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{GOLD}" stop-opacity="0"/><stop offset="1" stop-color="{GOLD}" stop-opacity=".13"/></linearGradient>
  <pattern id="grid" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0V20" fill="none" stroke="#fff" stroke-opacity=".045"/></pattern>
  <clipPath id="cc"><rect width="{W}" height="{H}" rx="20"/></clipPath>
  <filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>
<style>
  .x{{animation:mx {T / 2}s cubic-bezier(.37,0,.63,1) infinite alternate both;animation-delay:var(--p)}}
  .y{{animation:my {T / 2}s cubic-bezier(.37,0,.63,1) infinite alternate both;animation-delay:var(--q)}}
  .y circle{{fill:#cfe0ff;animation:mo {T / 2}s cubic-bezier(.37,0,.63,1) infinite alternate both;animation-delay:var(--q)}}
  .y .s{{fill:#7f9cd6}} .y .c{{fill:{GOLD}}} .y .f{{fill:{BLUE}}} .y .h{{fill:{GOLD2}}}
  @keyframes mx{{from{{transform:translateX(var(--r))}}to{{transform:translateX(calc(var(--r) * -1))}}}}
  @keyframes my{{from{{transform:translateY(var(--k))}}to{{transform:translateY(calc(var(--k) * -1))}}}}
  @keyframes mo{{from{{opacity:1}}to{{opacity:.13}}}}
  .bob{{animation:bob 6s ease-in-out infinite alternate}}
  @keyframes bob{{from{{transform:translateY(-5px)}}to{{transform:translateY(5px)}}}}
  .scan{{animation:scan 5s cubic-bezier(.65,0,.35,1) infinite}}
  @keyframes scan{{0%{{transform:translateY({BASE + 10}px);opacity:0}}10%{{opacity:1}}85%{{opacity:1}}100%{{transform:translateY(40px);opacity:0}}}}
  .pulse{{animation:pulse 2s ease-in-out infinite}}
  @keyframes pulse{{50%{{opacity:.25}}}}
  .ring{{transform-origin:{CX}px {BASE}px;animation:ring 3s cubic-bezier(.16,1,.3,1) infinite}}
  @keyframes ring{{from{{transform:scale(.2);opacity:.9}}to{{transform:scale(1.4);opacity:0}}}}
  @media (prefers-reduced-motion: reduce){{*{{animation-play-state:paused!important}}}}
</style>
<g clip-path="url(#cc)">
  <rect width="{W}" height="{H}" fill="{BG}"/>
  <rect width="{W}" height="{H}" fill="url(#grid)"/>
  <ellipse cx="{CX}" cy="{H / 2 + 20}" rx="{W * .62}" ry="{H * .5}" fill="url(#g1)"/>
  <ellipse cx="{CX}" cy="{BASE}" rx="150" ry="{150 * math.sin(A) + 10}" fill="url(#g2)"/>
  <ellipse class="ring" cx="{CX}" cy="{BASE}" rx="100" ry="{100 * math.sin(A)}" fill="none" stroke="{GOLD}" stroke-opacity=".6"/>
  <g class="bob" filter="url(#glow)">{''.join(els)}</g>
  <rect class="scan" x="0" y="-40" width="{W}" height="40" fill="url(#scan)"/>
  <rect class="scan" x="0" y="0" width="{W}" height="1" fill="{GOLD}" fill-opacity=".5"/>
  <!-- HUD -->
  <g fill="none" stroke="{GOLD}" stroke-opacity=".7" stroke-width="1.5">
    <path d="M14 30V14H30"/><path d="M{W - 30} 14H{W - 14}V30"/><path d="M14 {H - 30}V{H - 14}H30"/><path d="M{W - 30} {H - 14}H{W - 14}V{H - 30}"/>
  </g>
  <path d="{hud_title}" fill="{GOLD}"/><path d="{hud_sub}" fill="{INK3}"/>
  <path d="{hud_live}" fill="{INK3}"/><circle class="pulse" cx="{W - 26}" cy="50.5" r="3.5" fill="{GREEN}"/>
  <path d="{foot}" fill="{INK3}"/><path d="{foot2}" fill="{INK3}"/>
  <rect width="{W}" height="{H}" rx="20" fill="none" stroke="#fff" stroke-opacity=".09"/>
</g>
</svg>'''
open(OUT + '/campanile.svg', 'w').write(svg)
print('bytes', len(svg))
