"""Section headers that decode from random glyphs, project cards, the ~/now terminal and the footer wave."""
import base64, io, math, random
from PIL import Image
from lib import *


SITE = os.path.join(os.environ.get('PORTFOLIO_DIR', os.path.join(HERE, '../../Cardin-Ia.github.io')), 'assets')
rnd = random.Random(21)
GLY = '!<>-_\\/[]{}=+*^?#$%&01ABCDEFabcdef'

# ---------------------------------------------------------------- headers
def header(fname, idx, label, note):
    W, H, P = 1000, 64, 9.0     # loop period (s)
    nf, ft = 8, 0.09
    frames = []
    for k in range(nf):
        reveal = int(len(label) * k / nf)
        s = ''.join(c if i < reveal or c in ' ~/' else rnd.choice(GLY) for i, c in enumerate(label))
        d, _ = text_d(s, 'mono-m', 26, 56, 41)
        a, b = k * ft / P * 100, (k + 1) * ft / P * 100
        frames.append((d, a, b))
    final_d, fw = text_d(label, 'mono-m', 26, 56, 41)
    fin = nf * ft / P * 100
    idx_d, _ = text_d(idx, 'mono', 12, 22, 37)
    note_d, nw = text_d(note, 'serif-i', 19, W - 20, 39, anchor='end')
    lx0, lx1 = 56 + fw + 22, W - 20 - nw - 18
    L = lx1 - lx0
    kf = ''.join(f'@keyframes f{k}{{0%,{a:.2f}%{{opacity:0}}{a + .01:.2f}%,{b:.2f}%{{opacity:1}}{b + .01:.2f}%,100%{{opacity:0}}}}.f{k}{{animation:f{k} {P}s infinite}}' for k, (d, a, b) in enumerate(frames))
    paths = ''.join(f'<path class="f{k}" d="{d}"/>' for k, (d, a, b) in enumerate(frames))
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{idx} {label}: {note}">
<title>{label}</title>
<defs><linearGradient id="gl" x1="0" x2="1"><stop offset="0" stop-color="{GOLD}" stop-opacity="0"/><stop offset=".5" stop-color="{GOLD2}"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></linearGradient></defs>
<style>
  path{{fill:{INK}}} .idx{{fill:{GOLD}}} .note{{fill:{INK3}}}
  {kf}
  @keyframes fin{{0%,{fin:.2f}%{{opacity:0}}{fin + .01:.2f}%,100%{{opacity:1}}}} .fin{{animation:fin {P}s infinite}}
  .ln{{stroke-dasharray:{L:.0f};animation:ln {P}s cubic-bezier(.16,1,.3,1) infinite}}
  @keyframes ln{{0%,4%{{stroke-dashoffset:{L:.0f}}}22%,100%{{stroke-dashoffset:0}}}}
  .gl{{animation:gl {P}s cubic-bezier(.65,0,.35,1) infinite}}
  @keyframes gl{{0%,25%{{transform:translateX(0);opacity:0}}30%{{opacity:1}}60%{{transform:translateX({L - 80:.0f}px);opacity:1}}64%,100%{{transform:translateX({L - 80:.0f}px);opacity:0}}}}
  .cur{{fill:{GOLD};animation:bl 1s steps(1) infinite}} @keyframes bl{{50%{{opacity:0}}}}
  @media (prefers-reduced-motion: reduce){{*{{animation:none!important}} [class^=f]{{opacity:0}} .fin{{opacity:1}}}}
</style>
<path class="idx" d="{idx_d}"/>
<rect x="44" y="20" width="1.5" height="26" fill="{GOLD}" fill-opacity=".6"/>
{paths}<path class="fin" d="{final_d}"/>
<rect class="cur" x="{56 + fw + 6:.0f}" y="18" width="10" height="27"/>
<line class="ln" x1="{lx0 + 14:.0f}" y1="32" x2="{lx1:.0f}" y2="32" stroke="#fff" stroke-opacity=".16"/>
<rect class="gl" x="{lx0 + 14:.0f}" y="31" width="80" height="2" fill="url(#gl)"/>
<path class="note" d="{note_d}"/>
</svg>'''
    open(f'{OUT}/{fname}.svg', 'w').write(svg)

for f, i, l, n in [('h-about', '01', '~/about', 'who I am'), ('h-projects', '02', '~/projects', 'what I’ve built'),
                   ('h-stack', '03', '~/stack', 'what I build with'), ('h-now', '04', '~/now', 'what I’m up to'),
                   ('h-contact', '05', '~/contact', 'say hi')]:
    header(f, i, l, n)

# ---------------------------------------------------------------- cards
def wrap(text, font, size, width):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if text_width(t, font, size) > width and cur:
            lines.append(cur); cur = w
        else:
            cur = t
    lines.append(cur)
    return lines

def b64img(path, w, h, q=74):
    im = Image.open(path).convert('RGB').resize((w, h), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, 'JPEG', quality=q)
    return 'data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode()

def card(fname, img, title, badge, badge_col, url, desc, stack, delay=0.0):
    W, H = 600, 480
    iw, ih = 560, 350          # image at 16:10, window crops it
    wx, wy, ww, wh = 20, 20, 560, 300
    bar = 28
    # Keep the four buddies in view throughout the pan.
    offset = 45 if fname == "p-pharos" else 0
    data = b64img(img, iw, ih)
    title_d, tw = text_d(title, 'sans-sb', 27, 24, 372, tracking=-0.5)
    url_d, uw = text_d(url, 'mono', 11, wx + ww / 2, wy + 18.5, anchor='middle')
    bd, bw = text_d(badge, 'mono-m', 10.5, 0, 0, tracking=1.2)
    lines = wrap(desc, 'sans', 14.5, 552)
    desc_d = ''.join(text_d(l, 'sans', 14.5, 24, 402 + i * 21)[0] for i, l in enumerate(lines[:2]))
    chips, cx = [], 24
    for s in stack:
        d, sw = text_d(s, 'mono', 11, cx + 10, 459)
        chips.append(f'<rect x="{cx}" y="443" width="{sw + 20:.1f}" height="23" rx="11.5" fill="#fff" fill-opacity=".04" stroke="#fff" stroke-opacity=".1"/><path d="{d}" fill="{INK2}"/>')
        cx += sw + 28
    # pixel-materialise mask for the screenshot
    cells, cs = [], 20
    for gy in range(0, wh - bar, cs):
        for gx in range(0, ww, cs):
            dl = delay + 0.25 + (gx / ww) * 0.7 + rnd.uniform(0, 0.55)
            cells.append(f'<rect x="{wx + gx}" y="{wy + bar + gy}" width="{cs + .5}" height="{cs + .5}" style="animation-delay:{dl:.2f}s"/>')
    bx = W - 24 - bw - 26
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{title}: {desc}">
<title>{title}</title>
<defs>
  <clipPath id="cc"><rect width="{W}" height="{H}" rx="18"/></clipPath>
  <clipPath id="wc"><rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="10"/></clipPath>
  <linearGradient id="cardg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#121722"/><stop offset="1" stop-color="{BG}"/></linearGradient>
  <linearGradient id="glare" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".16"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <linearGradient id="shade" x1="0" y1="0" x2="0" y2="1"><stop offset=".6" stop-color="{BG}" stop-opacity="0"/><stop offset="1" stop-color="{BG}" stop-opacity=".55"/></linearGradient>
  <mask id="px"><g fill="#fff" class="px">{''.join(cells)}</g></mask>
</defs>
<style>
  .px rect{{opacity:0;transform-box:fill-box;transform-origin:center;animation:px .5s cubic-bezier(.16,1,.3,1) forwards}}
  @keyframes px{{from{{opacity:0;transform:scale(.2)}}to{{opacity:1;transform:none}}}}
  .pan{{animation:pan 11s ease-in-out {delay + 1.6:.1f}s infinite alternate}}
  @keyframes pan{{to{{transform:translateY(-{ih - (wh - bar) - offset}px)}}}}
  .glare{{animation:glare 7s cubic-bezier(.65,0,.35,1) {delay + 1.8:.1f}s infinite}}
  @keyframes glare{{0%{{transform:translateX(-260px) skewX(-18deg)}}35%,100%{{transform:translateX({W + 60}px) skewX(-18deg)}}}}
  .rise{{opacity:0;animation:rise .9s cubic-bezier(.16,1,.3,1) forwards}}
  @keyframes rise{{from{{opacity:0;transform:translateY(14px)}}to{{opacity:1;transform:none}}}}
  .live{{animation:live 2s ease-in-out infinite}} @keyframes live{{50%{{opacity:.3}}}}
  .edge{{stroke-dasharray:2100;stroke-dashoffset:2100;animation:edge 2.2s cubic-bezier(.65,0,.35,1) {delay:.1f}s forwards}}
  @keyframes edge{{to{{stroke-dashoffset:0}}}}
  @media (prefers-reduced-motion: reduce){{*{{animation:none!important}} .px rect,.rise{{opacity:1}} .edge{{stroke-dashoffset:0}}}}
</style>
<g clip-path="url(#cc)">
  <rect width="{W}" height="{H}" fill="url(#cardg)"/>
  <g clip-path="url(#wc)">
    <rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" fill="#0b0f17"/>
    <g mask="url(#px)"><image class="pan" x="{wx}" y="{wy + bar - offset}" width="{iw}" height="{ih}" href="{data}"/></g>
    <rect x="{wx}" y="{wy + bar}" width="{ww}" height="{wh - bar}" fill="url(#shade)"/>
    <rect x="{wx}" y="{wy}" width="{ww}" height="{bar}" fill="#151a24"/>
    <circle cx="{wx + 16}" cy="{wy + 14}" r="4.5" fill="#ff5f57"/><circle cx="{wx + 30}" cy="{wy + 14}" r="4.5" fill="#febc2e"/><circle cx="{wx + 44}" cy="{wy + 14}" r="4.5" fill="#28c840"/>
    <rect x="{wx + ww / 2 - uw / 2 - 14:.1f}" y="{wy + 6}" width="{uw + 28:.1f}" height="17" rx="8.5" fill="#fff" fill-opacity=".05"/>
    <path d="{url_d}" fill="{INK3}"/>
  </g>
  <rect x="{wx + .5}" y="{wy + .5}" width="{ww - 1}" height="{wh - 1}" rx="10" fill="none" stroke="#fff" stroke-opacity=".1"/>
  <g class="rise" style="animation-delay:{delay + .5:.2f}s">
    <path d="{title_d}" fill="{INK}"/>
    <g transform="translate({bx:.1f} 352)"><rect width="{bw + 26:.1f}" height="24" rx="12" fill="{badge_col}" fill-opacity=".12" stroke="{badge_col}" stroke-opacity=".4"/>
      <circle class="live" cx="11" cy="12" r="3.2" fill="{badge_col}"/><path transform="translate(19 16)" d="{bd}" fill="{badge_col}"/></g>
  </g>
  <g class="rise" style="animation-delay:{delay + .7:.2f}s"><path d="{desc_d}" fill="{INK2}"/></g>
  <g class="rise" style="animation-delay:{delay + .9:.2f}s">{''.join(chips)}</g>
  <rect class="glare" x="0" y="0" width="200" height="{H}" fill="url(#glare)"/>
  <rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="18" fill="none" stroke="#fff" stroke-opacity=".09"/>
  <rect class="edge" x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="18" fill="none" stroke="{GOLD}" stroke-opacity=".55"/>
</g>
</svg>'''
    open(f'{OUT}/{fname}.svg', 'w').write(svg)
    print(fname, len(svg))

C = f'{SITE}/projects/clips'
card('p-cardly', f'{C}/cardly-720.webp', 'Cardly', 'LIVE · 10+ SCHOOLS', GREEN, 'cardly.study',
     'Free AP flashcard site: 292 decks for all 40 AP courses, with an AI study tutor running behind my own Cloudflare Worker.',
     ['JavaScript', 'Cloudflare Workers', 'HTML/CSS'], 0)
card('p-coldmail', f'{C}/coldmail-720.webp', 'Cold Mail', 'CI PASSING', GREEN, 'cold-email-tracker.onrender.com',
     'Tracks my daily cold internship emails from Gmail, read-only: replies, bounces and 7-day follow-ups. 200+ pytest tests on CI.',
     ['Python', 'FastAPI', 'SQLite', 'pytest'], 0.3)
card('p-animator', f'{C}/animator-720.webp', 'Animator', 'CS 61A-INSPIRED', GOLD, 'cardin-ia.github.io/animator',
     'A small functional language with a browser interpreter that renders time-based animations. Every drawing is written as code.',
     ['Interpreter', 'Canvas', 'JavaScript'], 0)
card('p-monkeynotes', f'{C}/monkeynotes-720.webp', 'MonkeyNotes', 'TYPING GAME', BLUE, 'cardin-ia.github.io/MonkeyNotes',
     'Like Monkeytype, but for notes: turns slides and lecture transcripts into slide-by-slide typing practice, paced like the lecturer.',
     ['JavaScript', 'HTML/CSS'], 0.3)
card('p-fic', f'{SITE}/projects/fic-720.webp', 'FIC Leaderboard', '60+ MEMBERS', BLUE, 'cardin-ia.github.io/Future-Investors-Club',
     'A live leaderboard for my high school club’s stock competition, pulling standings from a Google Sheet and market news from RSS.',
     ['JavaScript', 'Google Sheets', 'RSS'], 0)
card('p-ecoclean', f'{C}/ecoclean-720.webp', 'Eco Clean', 'LIVE BUSINESS', GREEN, 'ecocleansurfacecare.com',
     'Rebuilt my family’s carpet and tile cleaning business site from scratch, with a booking form that goes straight to my dad’s inbox.',
     ['HTML/CSS', 'JavaScript', 'Forms'], 0.3)
card('p-pharos', os.path.join(HERE, 'shots/pharos-720.webp'), 'Pharos', 'WEB + DESKTOP', GREEN, 'cardin-ia.github.io/pharos',
     'A dashboard for tasks, timers and alerts. Four 3D buddies wake up and carry a clue about what needs your attention.',
     ['TypeScript', 'React', 'Three.js', 'Electron', 'Playwright'], 0)
card('p-airshed', os.path.join(HERE, 'shots/airshed-720.webp'), 'Airshed', 'LIVE · EPA AIRNOW', GREEN, 'airshed.pages.dev',
     'Statewide California air quality map with live EPA AirNow monitor readings, AQI estimates, place search and hourly replay.',
     ['TypeScript', 'React', 'MapLibre GL'], 0)
card('p-calyx', os.path.join(HERE, 'shots/calyx-720.webp'), 'Calyx', 'THREE.JS · WEBGL 2', BLUE, 'cardin-ia.github.io/calyx',
     'A digital herbarium of 17 flowers in particles, ASCII or solid petals, with bouquets and letters that carry your own words.',
     ['TypeScript', 'Three.js', 'WebGL'], 0.3)
card('p-nullverse', os.path.join(HERE, 'shots/nullverse-720.webp'), 'Nullverse', 'LYRIC STUDIO', GOLD, 'cardin-ia.github.io/nullverse',
     'Turns a song into a lyric video written as code: words type out in time as JavaScript, Python or Assembly, then export as MP4.',
     ['JavaScript', 'Canvas', 'Web Audio API', 'IndexedDB'], 0)

# ---------------------------------------------------------------- portfolio feature
def feature():
    W, H = 1000, 300
    data = b64img(f'{SITE}/og.png', 528, 277, q=78)
    t1, _ = text_d('The full version is', 'sans-sb', 30, 36, 92, tracking=-0.6)
    t2, _ = text_d('interactive.', 'serif-i', 40, 36, 136)
    lines = ['A crew of cursors builds the page, projects', 'fly in on a 3D carousel, and a live Campanile', 'follows the real Berkeley sky.']
    dd = ''.join(text_d(l, 'sans', 15, 36, 178 + i * 22)[0] for i, l in enumerate(lines))
    cta, cw = text_d('cardin-ia.github.io', 'mono-m', 13, 54, 263)
    cw += 22
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Open my interactive portfolio at cardin-ia.github.io">
<title>Open the interactive portfolio</title>
<defs>
  <clipPath id="cc"><rect width="{W}" height="{H}" rx="20"/></clipPath>
  <clipPath id="ic"><rect x="440" y="12" width="528" height="277" rx="12"/></clipPath>
  <radialGradient id="g" cx="20%" cy="30%" r="70%"><stop offset="0" stop-color="{GOLD}" stop-opacity=".14"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient>
  <linearGradient id="glare" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".18"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <linearGradient id="btn" x1="0" x2="1"><stop offset="0" stop-color="{GOLD}"/><stop offset="1" stop-color="{GOLD2}"/></linearGradient>
</defs>
<style>
  .tilt{{transform-origin:704px 150px;animation:tilt 8s ease-in-out infinite alternate}}
  @keyframes tilt{{from{{transform:perspective(900px) rotateY(-9deg) rotateX(3deg)}}to{{transform:perspective(900px) rotateY(5deg) rotateX(-2deg)}}}}
  .glare{{animation:glare 6s cubic-bezier(.65,0,.35,1) infinite}}
  @keyframes glare{{0%{{transform:translateX(300px) skewX(-18deg)}}40%,100%{{transform:translateX({W + 40}px) skewX(-18deg)}}}}
  .fill{{animation:fill 6s cubic-bezier(.65,0,.35,1) infinite}}
  @keyframes fill{{0%,30%{{transform:scaleX(0)}}45%,80%{{transform:scaleX(1)}}95%,100%{{transform:scaleX(0);transform-origin:right}}}}
  .arrow{{animation:nudge 1.6s ease-in-out infinite}} @keyframes nudge{{50%{{transform:translate(3px,-3px)}}}}
  @media (prefers-reduced-motion: reduce){{*{{animation:none!important}}}}
</style>
<g clip-path="url(#cc)">
  <rect width="{W}" height="{H}" fill="{BG}"/><rect width="{W}" height="{H}" fill="url(#g)"/>
  <path d="{t1}" fill="{INK}"/><path d="{t2}" fill="{GOLD}"/><path d="{dd}" fill="{INK2}"/>
  <rect x="36" y="238" width="{cw + 36:.0f}" height="38" rx="19" fill="#fff" fill-opacity=".05" stroke="{GOLD}" stroke-opacity=".6"/>
  <path d="{cta}" fill="{GOLD}"/>
  <g class="arrow"><path d="M{54 + cw - 14:.0f} 263L{54 + cw - 5:.0f} 254M{54 + cw - 12:.0f} 254H{54 + cw - 5:.0f}V{261}" fill="none" stroke="{GOLD}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></g>
  <g class="tilt">
    <g clip-path="url(#ic)"><image x="440" y="12" width="528" height="277" href="{data}"/>
      <rect class="glare" x="0" y="0" width="160" height="{H}" fill="url(#glare)"/></g>
    <rect x="440.5" y="12.5" width="527" height="276" rx="12" fill="none" stroke="#fff" stroke-opacity=".14"/>
  </g>
  <rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="20" fill="none" stroke="#fff" stroke-opacity=".09"/>
</g>
</svg>'''
s = feature(); open(f'{OUT}/portfolio.svg', 'w').write(s); print('portfolio', len(s))

# ---------------------------------------------------------------- ~/now terminal
def terminal():
    W, P = 1000, 16.0
    K, S_, F, N, C_, D = '#ff7b9c', '#ffd36b', '#7fb0ff', '#2bc48a', '#6b7385', INK
    lines = [
        [('$ ', N), ('python3 ', D), ('-c ', C_), ('"from cardin import now; print(now())"', S_)],
        [('class ', K), ('Cardin', F), (':', D)],
        [('    school   ', D), ('= ', K), ('"UC Berkeley"', S_)],
        [('    major    ', D), ('= ', K), ('"Computer Science"', S_)],
        [('    role     ', D), ('= ', K), ('"CSUA Industry Relations Officer"', S_)],
        [('    building ', D), ('= ', K), ('[', D), ('"Pharos"', S_), (', ', D), ('"Cardly"', S_), (', ', D), ('"Cold Mail"', S_), (', ', D), ('"Animator"', S_), (']', D)],
        [('    seeking  ', D), ('= ', K), ('"SWE, QA or IT internship, summer 2027"', S_), ('  # open to chat', C_)],
    ]
    fs, lh, top = 15, 27, 78
    cw = text_width('m', 'mono', fs)
    H = top + lh * len(lines) + 26
    out, clips, t = [], [], 0.6
    css = []
    for i, ln in enumerate(lines):
        x = 30; y = top + i * lh
        n = sum(len(s) for s, _ in ln)
        for s, col in ln:
            d, w = text_d(s, 'mono', fs, x, y)
            out.append(f'<path clip-path="url(#l{i})" d="{d}" fill="{col}"/>')
            x += w
        dur = 0.35 if i else 1.2
        a, b = t / P * 100, (t + dur) / P * 100
        clips.append(f'<clipPath id="l{i}"><rect class="c{i}" x="30" y="{y - 17}" width="{n * cw + 2:.1f}" height="{lh}"/></clipPath>')
        css.append(f'.c{i}{{transform:scaleX(0);animation:c{i} {P}s steps({max(n, 1)}) infinite}}'
                   f'@keyframes c{i}{{0%,{a:.2f}%{{transform:scaleX(0)}}{b:.2f}%,94%{{transform:scaleX(1)}}97%,100%{{transform:scaleX(0)}}}}')
        t += dur + (0.5 if i == 0 else 0.12)
    title, _ = text_d('cardin@berkeley: ~/now', 'mono', 12, W / 2, 27, anchor='middle')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Now: UC Berkeley Computer Science, CSUA Industry Relations Officer, building Pharos, Cardly, Cold Mail and Animator, seeking a summer 2027 SWE internship">
<title>~/now</title>
<defs>{''.join(clips)}<clipPath id="cc"><rect width="{W}" height="{H}" rx="16"/></clipPath>
<pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#fff" fill-opacity=".018"/></pattern></defs>
<style>
  [class^=c]{{transform-box:fill-box;transform-origin:left}}
  {''.join(css)}
  .cur{{animation:bl 1s steps(1) infinite}} @keyframes bl{{50%{{opacity:0}}}}
  @media (prefers-reduced-motion: reduce){{*{{animation:none!important}} [class^=c]{{transform:none!important}}}}
</style>
<g clip-path="url(#cc)">
  <rect width="{W}" height="{H}" fill="#0b0f17"/>
  <rect width="{W}" height="42" fill="#121722"/><line x1="0" x2="{W}" y1="42" y2="42" stroke="#fff" stroke-opacity=".07"/>
  <circle cx="24" cy="21" r="6" fill="#ff5f57"/><circle cx="44" cy="21" r="6" fill="#febc2e"/><circle cx="64" cy="21" r="6" fill="#28c840"/>
  <path d="{title}" fill="{INK3}"/>
  {''.join(out)}
  <rect class="cur" x="30" y="{top + lh * len(lines) - 17}" width="9" height="18" fill="{GOLD}"/>
  <rect width="{W}" height="{H}" fill="url(#scan)"/>
  <rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="16" fill="none" stroke="#fff" stroke-opacity=".09"/>
</g>
</svg>'''
s = terminal(); open(f'{OUT}/now.svg', 'w').write(s); print('now', len(s))

# ---------------------------------------------------------------- footer wave
def footer():
    W, H = 1000, 210
    rows, cols, P = 9, 64, 5.0
    dots = []
    for r in range(rows):
        z = r / (rows - 1)                    # 0 far .. 1 near
        y = 92 + z ** 1.4 * 104
        spread = 0.55 + z * 0.75
        amp = 3 + z * 9
        rad = 0.7 + z * 1.4
        for c in range(cols):
            u = c / (cols - 1) - 0.5
            x = W / 2 + u * W * spread
            if x < -10 or x > W + 10: continue
            dl = -((c / cols * 2.2 + r * 0.18) % P)
            col = GOLD if (c + r * 3) % 11 == 0 else (BLUE if z < .5 else '#9fb6ff')
            dots.append(f'<circle cx="{f1(x)}" cy="{f1(y)}" r="{f2(rad)}" fill="{col}" style="--a:{f1(amp)}px;animation-delay:{f2(dl)}s;opacity:{f2(.25 + z * .7)}"/>')
    t1, _ = text_d('Thanks for scrolling.', 'serif-i', 34, W / 2, 52, anchor='middle')
    t2, _ = text_d('HAND-BUILT SVG  ·  GENERATED WITH PYTHON  ·  NO JS', 'mono', 10.5, W / 2, 76, anchor='middle', tracking=1.6)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Thanks for scrolling">
<title>Thanks for scrolling</title>
<defs><clipPath id="cc"><rect width="{W}" height="{H}" rx="20"/></clipPath>
<radialGradient id="g" cx="50%" cy="100%" r="70%"><stop offset="0" stop-color="{BLUE}" stop-opacity=".25"/><stop offset="1" stop-color="{BLUE}" stop-opacity="0"/></radialGradient></defs>
<style>
  .w circle{{animation:w {P / 2}s cubic-bezier(.37,0,.63,1) infinite alternate both}}
  @keyframes w{{from{{transform:translateY(var(--a))}}to{{transform:translateY(calc(var(--a) * -1))}}}}
  @media (prefers-reduced-motion: reduce){{*{{animation:none!important}}}}
</style>
<g clip-path="url(#cc)">
  <rect width="{W}" height="{H}" fill="{BG}"/><rect width="{W}" height="{H}" fill="url(#g)"/>
  <g class="w">{''.join(dots)}</g>
  <path d="{t1}" fill="{INK}"/><path d="{t2}" fill="{INK3}"/>
  <rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="20" fill="none" stroke="#fff" stroke-opacity=".09"/>
</g>
</svg>'''
s = footer(); open(f'{OUT}/footer.svg', 'w').write(s); print('footer', len(s))
