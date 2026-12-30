"""Tech stack orbit: brand chips ride a tilted ring in 3D around a spinning particle globe."""
import json, math, random
from lib import *

rnd = random.Random(5)
W, H = 1000, 430
CX, CY = 500, 212
ICONS = json.load(open(os.path.join(HERE, 'icons.json')))
_SK = {'Electron': ('siElectron', '9FEAF9'), 'Playwright': ('devPlaywright', '52CE65'),
       'Python': ('siPython', '3776AB'), 'FastAPI': ('siFastapi', '05A895'), 'JavaScript': ('siJavascript', 'F7DF1E'),
       'TypeScript': ('siTypescript', '3178C6'), 'React': ('siReact', '61DAFB'), 'MapLibre GL': ('siMaplibre', '6E8BE0'),
       'Vite': ('siVite', 'A66BFF'), 'C': ('siC', 'A8B9CC'), 'Java': ('siOpenjdk', 'ED8B00'), 'SQL': ('siPostgresql', '6B8FFF'),
       'HTML': ('siHtml5', 'E34F26'), 'CSS': ('siCss', '9b6ef0'), 'Git': ('siGit', 'F05032'), 'GitHub': ('siGithub', 'FFFFFF'),
       'SQLite': ('siSqlite', '4FA8D8'), 'Gmail API': ('siGmail', 'EA4335'), 'pytest': ('siPytest', '0A9EDC'),
       'Linux': ('siLinux', 'FCC624'), 'Cloudflare Workers': ('siCloudflareworkers', 'F38020'),
       'GitHub Actions': ('siGithubactions', '2088FF'), 'Three.js': ('siThreedotjs', 'E8ECF5'),
       'WebGL': ('siWebgl', 'FF5A78'), 'Canvas': ('apiCanvas', 'FF8A5C'), 'Web Audio API': ('apiWebAudio', 'FF5C8A'),
       'IndexedDB': ('apiIndexedDB', '7FD6A8')}
# two orbits around the globe, so 25 chips have room; wide chips alternate with narrow ones
OUTER = ['Playwright', 'Python', 'Cloudflare Workers', 'C', 'TypeScript', 'Git', 'Web Audio API', 'React', 'GitHub Actions', 'SQL',
         'JavaScript', 'HTML', 'MapLibre GL', 'Java', 'Gmail API']
INNER = ['Electron', 'Canvas', 'Vite', 'Three.js', 'pytest', 'IndexedDB', 'CSS', 'FastAPI', 'Linux', 'WebGL', 'GitHub', 'SQLite']
RING = OUTER + INNER
skills = [(_SK[l][0], l, _SK[l][1]) for l in RING]
TWO = 2 * math.pi

def orbit_style(R, k, phi, T):
    dx = -((phi % TWO) / TWO) * T
    dy = -(((phi - math.pi / 2) % TWO) / TWO) * T
    return f'--r:{f1(R)}px;--k:{f1(k)}px;--p:{f2(dx)}s;--q:{f2(dy)}s'

# ring of chips
TR = 34
ORBITS = [(OUTER, 425, math.radians(21.5), 34, 0.0), (INNER, 268, math.radians(19), 26, 0.35)]   # skills, radius, tilt, seconds, phase
chips = []
for i, (key, label, hexc) in enumerate(skills):
    ring, RX, A, TR, off = ORBITS[0] if label in OUTER else ORBITS[1]
    phi = ring.index(label) / len(ring) * TWO + off
    tw = text_width(label, 'sans-m', 12.5)
    cw = 10 + 15 + 7 + tw + 12
    x0 = -cw / 2
    ld, _ = text_d(label, 'sans-m', 12.5, x0 + 10 + 15 + 7, 4.5)
    icon = ICONS[key]['path']
    s = 15 / 24
    chips.append(
        f'<g transform="translate({CX} {CY})" style="{orbit_style(RX, RX * math.sin(A), phi, TR)};--t:{TR / 2}s"><g class="x"><g class="y"><g class="d">'
        f'<rect x="{f1(x0)}" y="-17" width="{f1(cw)}" height="34" rx="17" fill="#0d121c" stroke="#{hexc}" stroke-opacity=".55"/>'
        f'<path transform="translate({f1(x0 + 10)} -7.5) scale({f2(s)})" fill="#{hexc}" d="{icon}"/>'
        f'<path fill="{INK}" d="{ld}"/></g></g></g></g>')

# particle globe
TS = 14
AS = math.radians(20)
N = 300
glob = []
for i in range(N):
    y = 1 - 2 * (i + 0.5) / N
    r = math.sqrt(1 - y * y)
    th = i * math.pi * (3 - math.sqrt(5))
    x, z = r * math.cos(th), r * math.sin(th)
    Rg = 74
    R, phi = math.hypot(x, z) * Rg, math.atan2(z, x)
    cy = CY - y * Rg * math.cos(AS)
    cls = ' class="g"' if abs(y) < 0.08 or (i % 9 == 0) else ''
    glob.append(f'<g transform="translate({CX} {f1(cy)})" style="{orbit_style(R, R * math.sin(AS), phi, TS)}"><g class="xs"><g class="ys"><circle{cls} r="1.5"/></g></g></g>')

core, _ = text_d('stack', 'serif-i', 30, CX, CY + 9, anchor='middle')

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Skills: {', '.join(l for _, l, _ in skills)}">
<title>Skills: {', '.join(l for _, l, _ in skills)}</title>
<defs>
  <radialGradient id="core" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="{GOLD}" stop-opacity=".28"/><stop offset=".5" stop-color="{BLUE}" stop-opacity=".12"/><stop offset="1" stop-color="{BLUE}" stop-opacity="0"/></radialGradient>
  <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="#fff" fill-opacity=".06"/></pattern>
  <clipPath id="cc"><rect width="{W}" height="{H}" rx="20"/></clipPath>
  <linearGradient id="trk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{BLUE}" stop-opacity=".12"/><stop offset="1" stop-color="{GOLD}" stop-opacity=".55"/></linearGradient>
</defs>
<style>
  .x,.xs{{animation:mx var(--t,17s) cubic-bezier(.37,0,.63,1) infinite alternate both;animation-delay:var(--p)}}
  .y,.ys{{animation:my var(--t,17s) cubic-bezier(.37,0,.63,1) infinite alternate both;animation-delay:var(--q)}}
  .xs,.ys,.ys circle{{animation-duration:{TS / 2}s}}
  .d{{transform-box:fill-box;transform-origin:center;animation:md var(--t,17s) cubic-bezier(.37,0,.63,1) infinite alternate both;animation-delay:var(--q)}}
  .ys circle{{fill:#bcd0ff;animation:mo {TS / 2}s cubic-bezier(.37,0,.63,1) infinite alternate both;animation-delay:var(--q)}}
  .ys .g{{fill:{GOLD}}}
  @keyframes mx{{from{{transform:translateX(var(--r))}}to{{transform:translateX(calc(var(--r) * -1))}}}}
  @keyframes my{{from{{transform:translateY(var(--k))}}to{{transform:translateY(calc(var(--k) * -1))}}}}
  @keyframes mo{{from{{opacity:1}}to{{opacity:.12}}}}
  @keyframes md{{from{{transform:scale(1.06);opacity:1}}to{{transform:scale(.62);opacity:.28}}}}
  .pulse{{transform-box:fill-box;transform-origin:center;animation:pulse 4s ease-in-out infinite}}
  @keyframes pulse{{50%{{transform:scale(1.12);opacity:.7}}}}
  @media (prefers-reduced-motion: reduce){{*{{animation-play-state:paused!important}}}}
</style>
<g clip-path="url(#cc)">
  <rect width="{W}" height="{H}" fill="{BG}"/>
  <rect width="{W}" height="{H}" fill="url(#dots)"/>
  <ellipse class="pulse" cx="{CX}" cy="{CY}" rx="190" ry="150" fill="url(#core)"/>
  {''.join(f'<ellipse cx="{CX}" cy="{CY}" rx="{o[1]}" ry="{f1(o[1] * math.sin(o[2]))}" fill="none" stroke="url(#trk)" stroke-dasharray="2 6"/>' for o in ORBITS)}
  <g>{''.join(glob)}</g>
  <path d="{core}" fill="{INK}" fill-opacity=".9"/>
  <g>{''.join(chips)}</g>
  <rect width="{W}" height="{H}" rx="20" fill="none" stroke="#fff" stroke-opacity=".09"/>
</g>
</svg>'''
open(OUT + '/stack.svg', 'w').write(svg)
print('bytes', len(svg))


# ---------------------------------------------------------------- sorted list of every skill
GROUPS = [('Languages', ['C', 'Java', 'JavaScript', 'Python', 'SQL', 'TypeScript']),
          ('Frontend', ['Canvas', 'CSS', 'HTML', 'MapLibre GL', 'React', 'Three.js', 'Vite', 'Web Audio API', 'WebGL']),
          ('Backend & Data', ['Cloudflare Workers', 'FastAPI', 'Gmail API', 'IndexedDB', 'SQLite']),
          ('Tools & Testing', ['Electron', 'Git', 'GitHub', 'GitHub Actions', 'Linux', 'Playwright', 'pytest'])]
BY = {l: (k, h) for k, l, h in skills}
assert sorted(sum((g[1] for g in GROUPS), [])) == sorted(BY), 'every orbit skill must be listed once'
LW, PAD, GAP = 1000, 30, 14
COLW = (LW - 2 * PAD - 3 * GAP) / 4
ROWH = 40
LH = 70 + max(len(g[1]) for g in GROUPS) * ROWH + 18
cols = []
for gi, (gname, items) in enumerate(GROUPS):
    x = PAD + gi * (COLW + GAP)
    hd, _ = text_d(gname.upper(), 'mono-m', 11, x, 44, tracking=1.4)
    cd, cw = text_d(f'{len(items):02d}', 'mono', 11, x + COLW, 44, anchor='end')
    rows = [f'<path d="{hd}" fill="{GOLD}"/><path d="{cd}" fill="{INK3}"/>'
            f'<line x1="{x}" y1="56" x2="{x + COLW}" y2="56" stroke="#fff" stroke-opacity=".1"/>']
    for ri, label in enumerate(items):
        key, hexc = BY[label]
        y = 70 + ri * ROWH
        ld, _ = text_d(label, 'sans-m', 14, x + 44, y + 21)
        rows.append(
            f'<g class="in" style="animation-delay:{.15 + gi * .12 + ri * .06:.2f}s">'
            f'<rect x="{x}" y="{y}" width="{COLW}" height="32" rx="9" fill="#0d121c" stroke="#{hexc}" stroke-opacity=".35"/>'
            f'<path transform="translate({x + 14} {y + 8}) scale({16 / 24:.4f})" fill="#{hexc}" d="{ICONS[key]["path"]}"/>'
            f'<path d="{ld}" fill="{INK}"/></g>')
    cols.append(''.join(rows))
allsk = ', '.join(f'{g}: ' + ', '.join(i) for g, i in GROUPS).replace('&', '&amp;')
lsvg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {LW} {LH}" width="{LW}" height="{LH}" role="img" aria-label="All skills, sorted. {allsk}">
<title>All skills, sorted</title>
<defs><clipPath id="lc"><rect width="{LW}" height="{LH}" rx="20"/></clipPath>
<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="#fff" fill-opacity=".05"/></pattern></defs>
<style>
  .in{{opacity:0;animation:in .7s cubic-bezier(.16,1,.3,1) forwards}}
  @keyframes in{{from{{opacity:0;transform:translateX(-10px)}}to{{opacity:1;transform:none}}}}
  @media (prefers-reduced-motion: reduce){{*{{animation:none!important}} .in{{opacity:1}}}}
</style>
<g clip-path="url(#lc)">
  <rect width="{LW}" height="{LH}" fill="{BG}"/><rect width="{LW}" height="{LH}" fill="url(#dots)"/>
  {''.join(cols)}
  <rect x=".5" y=".5" width="{LW - 1}" height="{LH - 1}" rx="20" fill="none" stroke="#fff" stroke-opacity=".09"/>
</g>
</svg>'''
open(OUT + '/stack-list.svg', 'w').write(lsvg)
print('list bytes', len(lsvg))
