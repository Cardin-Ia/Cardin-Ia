"""Tech stack orbit: brand chips ride a tilted ring in 3D around a spinning particle globe."""
import json, math, random
from lib import *

rnd = random.Random(5)
W, H = 1000, 350
CX, CY = 500, 178
ICONS = json.load(open(os.path.join(HERE, 'icons.json')))
skills = [('siPython', 'Python', '3776AB'), ('siFastapi', 'FastAPI', '05A895'), ('siJavascript', 'JavaScript', 'F7DF1E'),
          ('siC', 'C', 'A8B9CC'), ('siOpenjdk', 'Java', 'ED8B00'), ('siPostgresql', 'SQL', '6B8FFF'),
          ('siHtml5', 'HTML', 'E34F26'), ('siCss', 'CSS', '9b6ef0'), ('siGit', 'Git', 'F05032'),
          ('siGithub', 'GitHub', 'FFFFFF'), ('siSqlite', 'SQLite', '4FA8D8'), ('siGmail', 'Gmail API', 'EA4335'),
          ('siPytest', 'pytest', '0A9EDC'), ('siLinux', 'Linux', 'FCC624'), ('siCloudflareworkers', 'Cloudflare Workers', 'F38020'),
          ('siGithubactions', 'GitHub Actions', '2088FF')]
TWO = 2 * math.pi

def orbit_style(R, k, phi, T):
    dx = -((phi % TWO) / TWO) * T
    dy = -(((phi - math.pi / 2) % TWO) / TWO) * T
    return f'--r:{f1(R)}px;--k:{f1(k)}px;--p:{f2(dx)}s;--q:{f2(dy)}s'

# ring of chips
TR = 34
RX, A = 400, math.radians(14.5)
chips = []
for i, (key, label, hexc) in enumerate(skills):
    phi = i / len(skills) * TWO
    tw = text_width(label, 'sans-m', 13.5)
    cw = 12 + 16 + 8 + tw + 14
    x0 = -cw / 2
    ld, _ = text_d(label, 'sans-m', 13.5, x0 + 12 + 16 + 8, 4.8)
    icon = ICONS[key]['path']
    s = 16 / 24
    chips.append(
        f'<g transform="translate({CX} {CY})" style="{orbit_style(RX, RX * math.sin(A), phi, TR)}"><g class="x"><g class="y"><g class="d">'
        f'<rect x="{f1(x0)}" y="-19" width="{f1(cw)}" height="38" rx="19" fill="#0d121c" stroke="#{hexc}" stroke-opacity=".55"/>'
        f'<path transform="translate({f1(x0 + 12)} -8) scale({f2(s)})" fill="#{hexc}" d="{icon}"/>'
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
  .x,.xs{{animation:mx {TR / 2}s cubic-bezier(.37,0,.63,1) infinite alternate both;animation-delay:var(--p)}}
  .y,.ys{{animation:my {TR / 2}s cubic-bezier(.37,0,.63,1) infinite alternate both;animation-delay:var(--q)}}
  .xs,.ys,.ys circle{{animation-duration:{TS / 2}s}}
  .d{{transform-box:fill-box;transform-origin:center;animation:md {TR / 2}s cubic-bezier(.37,0,.63,1) infinite alternate both;animation-delay:var(--q)}}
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
  <ellipse cx="{CX}" cy="{CY}" rx="{RX}" ry="{f1(RX * math.sin(A))}" fill="none" stroke="url(#trk)" stroke-dasharray="2 6"/>
  <g>{''.join(glob)}</g>
  <path d="{core}" fill="{INK}" fill-opacity=".9"/>
  <g>{''.join(chips)}</g>
  <rect width="{W}" height="{H}" rx="20" fill="none" stroke="#fff" stroke-opacity=".09"/>
</g>
</svg>'''
open(OUT + '/stack.svg', 'w').write(svg)
print('bytes', len(svg))
