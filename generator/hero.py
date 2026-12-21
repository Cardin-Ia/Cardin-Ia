"""Hero banner: a cloud of particles materialises into the name, solidifies, then dissolves and loops."""
import math, random
from lib import *

W, H = 1200, 440
T = 12  # seconds per cycle
rnd = random.Random(7)

name_y = 236
runs = [('Cardin', 'sans-sb', 138, -2.5), ('Ia', 'serif-i', 158, 0)]
gap = 30
widths = [text_width(t, f, z, tr) for t, f, z, tr in runs]
total = sum(widths) + gap
x = W / 2 - total / 2
x0, x1 = x, x + total
pts, name_parts = [], []
for (t, f, z, tr), w in zip(runs, widths):
    pts += text_points(t, f, z, W, H, x, name_y, anchor='start', step=4.7, jitter=1.3, seed=3, tracking=tr)
    d, _ = text_d(t, f, z, x, name_y, tracking=tr)
    name_parts.append(d)
    x += w + gap
name_d = ''.join(name_parts)
name_w = total
print('particles', len(pts))

parts = []
for (px, py) in pts:
    th = rnd.uniform(0, 2 * math.pi)
    r = rnd.uniform(260, 720)
    sx, sy = r * math.cos(th), r * math.sin(th) * 0.55
    th2 = rnd.uniform(-0.9, 0.9) - math.pi / 2 + (px - W / 2) / 900
    r2 = rnd.uniform(120, 420)
    ex, ey = r2 * math.cos(th2) + rnd.uniform(-40, 40), r2 * math.sin(th2) * 0.8
    d = (px - x0) / (x1 - x0) * 1.0 + rnd.uniform(0, 0.25)
    u = rnd.random()
    cls = 'g' if u < 0.16 else ('b' if u < 0.22 else '')
    rr = rnd.choice([1.1, 1.3, 1.5, 1.7])
    parts.append(
        f'<circle{" class=\"" + cls + "\"" if cls else ""} cx="{f1(px)}" cy="{f1(py)}" r="{rr}" '
        f'style="--x:{int(sx)}px;--y:{int(sy)}px;--a:{int(ex)}px;--b:{int(ey)}px;animation-delay:{f2(d)}s"/>')

# rotating role line
roles = ['CSUA Industry Relations Officer',
         'Building Cardly, used by students at 10+ schools',
         'Cold Mail: 200+ tests passing on CI',
         'Looking for a Summer 2027 SWE, QA or IT internship']
role_paths = []
for i, r in enumerate(roles):
    d, _ = text_d(r, 'sans', 21, W / 2, 334, anchor='middle')
    role_paths.append(f'<path class="role r{i}" style="animation-delay:{2.4 + i * 3}s" d="{d}"/>')

sub_d, _ = text_d('COMPUTER SCIENCE  @  UC BERKELEY', 'mono-m', 14, W / 2, 288, anchor='middle', tracking=3.2)
bar_d, bar_w = text_d('cardin@berkeley:~$ ./portfolio --render 3d', 'mono', 12.5, W / 2, 33, anchor='middle')

# perspective floor
hz, vp = 372, W / 2
floor = []
for i in range(-14, 15):
    xb = vp + i * 110
    floor.append(f'<line x1="{vp}" y1="{hz}" x2="{xb}" y2="{H + 40}"/>')
hlines = ''.join(f'<line class="hl" x1="0" x2="{W}" y1="{hz}" y2="{hz}" style="animation-delay:-{f2(i * 4 / 6)}s"/>' for i in range(6))

# background stars (slow twinkle)
stars = []
for i in range(70):
    sx, sy = rnd.uniform(20, W - 20), rnd.uniform(50, hz - 10)
    stars.append(f'<circle cx="{f1(sx)}" cy="{f1(sy)}" r="{rnd.choice([0.7, 0.9, 1.1])}" style="animation-delay:-{f2(rnd.uniform(0, 5))}s;animation-duration:{f2(rnd.uniform(3, 6))}s"/>')

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Cardin Ia, Computer Science at UC Berkeley">
<title>Cardin Ia · Computer Science @ UC Berkeley</title>
<defs>
  <radialGradient id="gl1" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="{GOLD}" stop-opacity=".22"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient>
  <radialGradient id="gl2" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="{BLUE}" stop-opacity=".22"/><stop offset="1" stop-color="{BLUE}" stop-opacity="0"/></radialGradient>
  <linearGradient id="nameg" x1="0" y1="0" x2="0" y2="1"><stop offset=".15" stop-color="#ffffff"/><stop offset="1" stop-color="{GOLD2}"/></linearGradient>
  <linearGradient id="shine" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".85"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <linearGradient id="floorfade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".55" stop-color="#fff" stop-opacity=".9"/><stop offset="1" stop-color="#fff" stop-opacity=".25"/></linearGradient>
  <mask id="fm"><rect x="0" y="{hz}" width="{W}" height="{H - hz}" fill="url(#floorfade)"/></mask>
  <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="#fff" fill-opacity=".07"/></pattern>
  <clipPath id="card"><rect width="{W}" height="{H}" rx="20"/></clipPath>
  <clipPath id="namec"><path d="{name_d}"/></clipPath>
  <filter id="blur" x="-20%" y="-40%" width="140%" height="180%"><feGaussianBlur stdDeviation="14"/></filter>
</defs>
<style>
  .p circle{{fill:{INK};transform-box:fill-box;transform-origin:center;animation:pa {T}s infinite both}}
  .p .g{{fill:{GOLD}}} .p .b{{fill:{BLUE}}}
  @keyframes pa{{
    0%{{transform:translate(var(--x),var(--y)) scale(.2);opacity:0;animation-timing-function:cubic-bezier(.16,1,.3,1)}}
    4%{{opacity:.95}}
    21%{{transform:translate(0,0) scale(1);opacity:1}}
    30%{{opacity:1}}
    38%{{opacity:.16}}
    76%{{opacity:.16;transform:translate(0,0) scale(1);animation-timing-function:cubic-bezier(.7,0,.84,0)}}
    80%{{opacity:1}}
    96%{{transform:translate(var(--a),var(--b)) scale(.3);opacity:0}}
    100%{{transform:translate(var(--a),var(--b)) scale(.3);opacity:0}}
  }}
  .solid{{opacity:0;animation:solid {T}s infinite}}
  @keyframes solid{{0%,25%{{opacity:0}}37%,77%{{opacity:1}}84%,100%{{opacity:0}}}}
  .shine{{animation:shine {T}s infinite}}
  @keyframes shine{{0%,40%{{transform:translateX(-360px)}}58%,100%{{transform:translateX({int(name_w) + 200}px)}}}}
  .halo{{opacity:0;animation:halo {T}s infinite}}
  @keyframes halo{{0%,25%{{opacity:0}}40%{{opacity:.55}}60%{{opacity:.35}}77%{{opacity:.5}}84%,100%{{opacity:0}}}}
  .in{{opacity:0;animation:in 1.2s cubic-bezier(.16,1,.3,1) both}}
  @keyframes in{{from{{opacity:0;transform:translateY(10px)}}to{{opacity:1;transform:none}}}}
  .role{{fill:{INK2};opacity:0;animation:role 12s infinite both}}
  @keyframes role{{0%{{opacity:0;transform:translateY(12px)}}3%{{opacity:1;transform:none}}22%{{opacity:1;transform:none}}25%,100%{{opacity:0;transform:translateY(-12px)}}}}
  .stars circle{{fill:#fff;animation:tw 4s ease-in-out infinite alternate}}
  @keyframes tw{{from{{opacity:.08}}to{{opacity:.55}}}}
  .floor line{{stroke:{BLUE};stroke-opacity:.35;stroke-width:1}}
  .floor .hl{{stroke:{GOLD};stroke-opacity:.5;animation:hl 4s cubic-bezier(.55,0,1,.45) infinite}}
  @keyframes hl{{from{{transform:translateY(0)}}to{{transform:translateY({H - hz + 4}px)}}}}
  .drift1{{animation:d1 14s ease-in-out infinite alternate}} .drift2{{animation:d2 17s ease-in-out infinite alternate}}
  @keyframes d1{{to{{transform:translate(120px,30px)}}}} @keyframes d2{{to{{transform:translate(-140px,-20px)}}}}
  .caret{{animation:blink 1s steps(1) infinite}} @keyframes blink{{50%{{opacity:0}}}}
  @media (prefers-reduced-motion: reduce){{
    *{{animation:none!important}} .p{{display:none}} .solid,.in,.halo{{opacity:1}} .role{{opacity:0}} .r0{{opacity:1}}
  }}
</style>
<g clip-path="url(#card)">
  <rect width="{W}" height="{H}" fill="{BG}"/>
  <rect width="{W}" height="{H}" fill="url(#dots)"/>
  <ellipse class="drift1" cx="330" cy="170" rx="380" ry="230" fill="url(#gl1)"/>
  <ellipse class="drift2" cx="930" cy="250" rx="420" ry="250" fill="url(#gl2)"/>
  <g class="stars">{''.join(stars)}</g>
  <g class="floor" mask="url(#fm)">{''.join(floor)}{hlines}</g>
  <line x1="0" x2="{W}" y1="{hz}" y2="{hz}" stroke="{GOLD}" stroke-opacity=".35"/>
  <!-- window bar -->
  <rect x="0" y="0" width="{W}" height="54" fill="#fff" fill-opacity=".025"/>
  <line x1="0" x2="{W}" y1="54" y2="54" stroke="#fff" stroke-opacity=".07"/>
  <circle cx="28" cy="27" r="6" fill="#ff5f57"/><circle cx="48" cy="27" r="6" fill="#febc2e"/><circle cx="68" cy="27" r="6" fill="#28c840"/>
  <path d="{bar_d}" fill="{INK3}"/>
  <rect class="caret" x="{W / 2 + bar_w / 2 + 6:.0f}" y="21" width="7" height="13" fill="{GOLD}"/>
  <!-- name -->
  <path class="halo" d="{name_d}" fill="{GOLD}" filter="url(#blur)"/>
  <g class="solid">
    <path d="{name_d}" fill="url(#nameg)"/>
    <g clip-path="url(#namec)"><rect class="shine" x="{int(x0)}" y="80" width="160" height="200" fill="url(#shine)" transform="skewX(-20)"/></g>
  </g>
  <g class="p">{''.join(parts)}</g>
  <path class="in" style="animation-delay:1.6s" d="{sub_d}" fill="{GOLD}"/>
  {''.join(role_paths)}
  <rect width="{W}" height="{H}" rx="20" fill="none" stroke="#fff" stroke-opacity=".09"/>
</g>
</svg>'''
open(OUT + '/hero.svg', 'w').write(svg)
print('bytes', len(svg))
