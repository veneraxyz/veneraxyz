#!/usr/bin/env python3
"""Generate pixel-art animated SVGs for the GitHub profile README."""
import random, os

OUT = os.path.expanduser('~/workspace/oss/profile/assets')
os.makedirs(OUT, exist_ok=True)
random.seed(42)

CHARCOAL = '#12141A'
IVORY = '#F5EFE6'
GOLD = '#C9A96A'
GOLD_L = '#E8CF9A'
PINK = '#E8A0B4'
MINT = '#9AD1B8'
SKY = '#8FB8D8'
PURPLE = '#B8A0D8'
NIGHT = '#0D1020'
NIGHT2 = '#1A1E33'

# 5x7 pixel font, rows top to bottom, '#' = filled
FONT = {
 'A': ['.###.','#...#','#...#','#####','#...#','#...#','#...#'],
 'B': ['####.','#...#','#...#','####.','#...#','#...#','####.'],
 'C': ['.####','#....','#....','#....','#....','#....','.####'],
 'D': ['####.','#...#','#...#','#...#','#...#','#...#','####.'],
 'E': ['#####','#....','#....','####.','#....','#....','#####'],
 'F': ['#####','#....','#....','####.','#....','#....','#....'],
 'G': ['.####','#....','#....','#.###','#...#','#...#','.###.'],
 'H': ['#...#','#...#','#...#','#####','#...#','#...#','#...#'],
 'I': ['#####','..#..','..#..','..#..','..#..','..#..','#####'],
 'J': ['..###','...#.','...#.','...#.','...#.','#..#.','.##..'],
 'K': ['#...#','#..#.','#.#..','##...','#.#..','#..#.','#...#'],
 'L': ['#....','#....','#....','#....','#....','#....','#####'],
 'M': ['#...#','##.##','#.#.#','#.#.#','#...#','#...#','#...#'],
 'N': ['#...#','##..#','#.#.#','#..##','#...#','#...#','#...#'],
 'O': ['.###.','#...#','#...#','#...#','#...#','#...#','.###.'],
 'P': ['####.','#...#','#...#','####.','#....','#....','#....'],
 'Q': ['.###.','#...#','#...#','#...#','#.#.#','#..#.','.##.#'],
 'R': ['####.','#...#','#...#','####.','#.#..','#..#.','#...#'],
 'S': ['.####','#....','#....','.###.','....#','....#','####.'],
 'T': ['#####','..#..','..#..','..#..','..#..','..#..','..#..'],
 'U': ['#...#','#...#','#...#','#...#','#...#','#...#','.###.'],
 'V': ['#...#','#...#','#...#','#...#','#...#','.#.#.','..#..'],
 'W': ['#...#','#...#','#...#','#.#.#','#.#.#','##.##','#...#'],
 'X': ['#...#','.#.#.','..#..','..#..','..#..','.#.#.','#...#'],
 'Y': ['#...#','#...#','.#.#.','..#..','..#..','..#..','..#..'],
 'Z': ['#####','....#','...#.','..#..','.#...','#....','#####'],
 ' ': ['.....']*7,
 '.': ['.....','.....','.....','.....','.....','.##..','.##..'],
 '-': ['.....','.....','.....','#####','.....','.....','.....'],
 '>': ['#....','.#...','..#..','...#.','..#..','.#...','#....'],
 '@': ['.###.','#...#','#.#.#','#.#.#','#....','.####','.....'],
 '/': ['....#','....#','...#.','..#..','.#...','#....','#....'],
 ':': ['.....','.##..','.##..','.....','.##..','.##..','.....'],
}

def pixel_text(text, x, y, px, color, shadow=None):
    """Render text as pixel rects. Returns svg string. px = pixel size."""
    out = []
    cx = x
    for ch in text.upper():
        glyph = FONT.get(ch, FONT[' '])
        for row_i, row in enumerate(glyph):
            for col_i, cell in enumerate(row):
                if cell == '#':
                    if shadow:
                        out.append(f'<rect x="{cx+col_i*px+px//2}" y="{y+row_i*px+px//2}" width="{px}" height="{px}" fill="{shadow}"/>')
                    out.append(f'<rect x="{cx+col_i*px}" y="{y+row_i*px}" width="{px}" height="{px}" fill="{color}"/>')
        cx += 6 * px
    return ''.join(out)

def text_width(text, px):
    return len(text) * 6 * px - px

def star(x, y, s, color, dur, delay):
    return (f'<g fill="{color}"><animate attributeName="opacity" values="1;.15;1" '
            f'dur="{dur}s" begin="{delay}s" repeatCount="indefinite"/>'
            f'<rect x="{x}" y="{y-s}" width="{s}" height="{s}"/>'
            f'<rect x="{x-s}" y="{y}" width="{s}" height="{s}"/>'
            f'<rect x="{x}" y="{y}" width="{s}" height="{s}"/>'
            f'<rect x="{x+s}" y="{y}" width="{s}" height="{s}"/>'
            f'<rect x="{x}" y="{y+s}" width="{s}" height="{s}"/></g>')

def heart(x, y, s, color, dur, delay, rise=26):
    pts = [(1,0),(2,0),(4,0),(5,0),(0,1),(1,1),(2,1),(3,1),(4,1),(5,1),(6,1),
           (0,2),(1,2),(2,2),(3,2),(4,2),(5,2),(6,2),(1,3),(2,3),(3,3),(4,3),(5,3),
           (2,4),(3,4),(4,4),(3,5)]
    rects = ''.join(f'<rect x="{x+a*s}" y="{y+b*s}" width="{s}" height="{s}"/>' for a,b in pts)
    return (f'<g fill="{color}"><animateTransform attributeName="transform" type="translate" '
            f'values="0 0;0 -{rise};0 0" dur="{dur}s" begin="{delay}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="0;.95;0" dur="{dur}s" begin="{delay}s" repeatCount="indefinite"/>'
            f'{rects}</g>')

# ---------- BANNER 1200x360 ----------
W, H = 1200, 360
parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" shape-rendering="crispEdges">']
parts.append(f'''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="{NIGHT}"/><stop offset=".65" stop-color="{NIGHT2}"/><stop offset="1" stop-color="#2A2140"/>
</linearGradient>
<clipPath id="frame"><rect x="0" y="0" width="{W}" height="{H}" rx="18"/></clipPath>
</defs>''')
parts.append('<g clip-path="url(#frame)">')
parts.append(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')

# dithered sky bands (pixel dither)
for i in range(260):
    x = random.randrange(0, W, 6); y = random.randrange(0, 200, 6)
    c = random.choice(['#232848', '#2C2A4A', '#1E2440'])
    parts.append(f'<rect x="{x}" y="{y}" width="6" height="6" fill="{c}" opacity=".5"/>')

# twinkling stars
for i in range(46):
    x = random.randrange(20, W-20); y = random.randrange(14, 215)
    s = random.choice([3,3,4,5]); c = random.choice([IVORY, GOLD_L, SKY, PINK])
    parts.append(star(x, y, s, c, round(random.uniform(1.6,3.6),1), round(random.uniform(0,3),1)))
# tiny dot stars
for i in range(90):
    x = random.randrange(0, W); y = random.randrange(0, 235)
    parts.append(f'<rect x="{x}" y="{y}" width="3" height="3" fill="{IVORY}" opacity="{random.choice([.25,.4,.6])}"/>')

# pixel moon top right with glow
mx, my, ms = 1046, 34, 7
moon = ['..#####..','.#######.','#########','####.....','###......','###......','####.....','#########','.#######.','..#####..']
parts.append(f'<circle cx="{mx+4*ms}" cy="{my+5*ms}" r="46" fill="{GOLD}" opacity=".07"/>')
for r, row in enumerate(moon):
    for c, cell in enumerate(row):
        if cell == '#':
            parts.append(f'<rect x="{mx+c*ms}" y="{my+r*ms}" width="{ms}" height="{ms}" fill="{GOLD_L}"/>')

# shooting star
parts.append(f'''<g><animateTransform attributeName="transform" type="translate"
 values="0 0;-520 190;-520 190" keyTimes="0;.28;1" dur="7s" repeatCount="indefinite"/>
 <animate attributeName="opacity" values="0;1;0;0" keyTimes="0;.05;.28;1" dur="7s" repeatCount="indefinite"/>
 <rect x="980" y="30" width="7" height="7" fill="{IVORY}"/>
 <rect x="992" y="24" width="6" height="6" fill="{GOLD_L}" opacity=".8"/>
 <rect x="1004" y="18" width="5" height="5" fill="#B08D4F" opacity=".95"/>
 <rect x="1016" y="12" width="4" height="4" fill="{GOLD}" opacity=".3"/></g>''')

# drifting pixel clouds
def cloud(x, y, s, color, op, dur):
    cells = [(2,0),(3,0),(4,0),(5,0),(1,1),(2,1),(3,1),(4,1),(5,1),(6,1),(0,2),(1,2),(2,2),(3,2),(4,2),(5,2),(6,2),(7,2)]
    rects = ''.join(f'<rect x="{x+a*s}" y="{y+b*s}" width="{s}" height="{s}"/>' for a,b in cells)
    return (f'<g fill="{color}" opacity="{op}"><animateTransform attributeName="transform" type="translate" '
            f'values="-30 0;30 0;-30 0" dur="{dur}s" repeatCount="indefinite"/>{rects}</g>')
parts.append(cloud(90, 52, 9, '#3A3F63', .55, 26))
parts.append(cloud(860, 120, 7, '#343A5E', .45, 32))
parts.append(cloud(300, 26, 6, '#3A3F63', .4, 22))

# pixel mountains (stepped)
def mountain(base_y, peaks, color):
    pts = [(0, H)]
    x = 0
    for px_, py_ in peaks:
        pts.append((px_, py_))
    pts.append((W, H))
    path = 'M' + ' L'.join(f'{a} {b}' for a,b in pts) + ' Z'
    return f'<path d="{path}" fill="{color}"/>'
parts.append(mountain(H, [(0,300),(90,300),(90,272),(150,272),(150,246),(230,246),(230,278),(320,278),(320,258),(420,258),(420,292),(540,292),(540,264),(650,264),(650,296),(780,296),(780,252),(880,252),(880,284),(990,284),(990,262),(1080,262),(1080,294),(1200,294)], '#232038'))
parts.append(mountain(H, [(0,332),(140,332),(140,310),(300,310),(300,326),(470,326),(470,306),(640,306),(640,330),(820,330),(820,312),(980,312),(980,334),(1200,334)], '#17142A'))

# ground pixel strip with grass tufts
parts.append(f'<rect x="0" y="{H-14}" width="{W}" height="14" fill="#0B0D18"/>')
for x in range(8, W, 26):
    hgt = random.choice([6,9,12])
    parts.append(f'<rect x="{x}" y="{H-14-hgt}" width="4" height="{hgt}" fill="{MINT}" opacity=".8"/>')
    parts.append(f'<rect x="{x+7}" y="{H-14-hgt+3}" width="4" height="{hgt-3}" fill="{MINT}" opacity=".55"/>')

# floating hearts and sparkles
parts.append(heart(150, 210, 4, PINK, 5.2, 0))
parts.append(heart(1010, 226, 3, PINK, 6.4, 1.8))
parts.append(heart(930, 180, 3, GOLD, 5.8, 3.1))

# HELLO I AM small pixel
hello = 'HELLO, I AM'
hw = text_width(hello.replace(',',''), 4)
parts.append(pixel_text('HELLO I AM', (W-hw)//2, 66, 4, GOLD))

# Name big pixel letters with gold shadow
name = 'BINTANG FAJAR'
px = 11
nw = text_width(name, px)
parts.append(pixel_text(name, (W-nw)//2, 104, px, IVORY, shadow='#8A6D3B'))

# crossfading subtitles (pixel small)
subs = ['DESIGNER AND BUILDER', 'VIDEO PIPELINES', 'LOCAL AI TOOLING', 'OPEN SOURCE FOR CREATORS']
for i, s in enumerate(subs):
    sw = text_width(s, 4)
    begin = i * 3
    parts.append(f'<g opacity="{1 if i==0 else 0}"><animate attributeName="opacity" values="0;1;1;0;0" '
                 f'keyTimes="0;.04;.21;.25;1" dur="12s" begin="{begin}s" repeatCount="indefinite"/>'
                 + pixel_text(s, (W-sw)//2, 206, 4, SKY) + '</g>')

# pixel waveform bars bouncing
bars = 25; bw = 10; gap = 8
total = bars*bw + (bars-1)*gap
x0 = (W-total)//2; base = 300
colors = [GOLD, PINK, MINT, SKY, PURPLE]
for i in range(bars):
    hmax = 18 + int(38 * abs(((i*37) % 10) / 10 - .2))
    dur = round(0.7 + (i % 5) * 0.13, 2)
    c = colors[i % len(colors)]
    parts.append(f'<rect x="{x0+i*(bw+gap)}" y="{base-hmax}" width="{bw}" height="{hmax}" fill="{c}">'
                 f'<animate attributeName="height" values="{hmax};{max(6,hmax//3)};{hmax}" dur="{dur}s" repeatCount="indefinite"/>'
                 f'<animate attributeName="y" values="{base-hmax};{base-max(6,hmax//3)};{base-hmax}" dur="{dur}s" repeatCount="indefinite"/></rect>')

# blinking pixel cursor bottom center
parts.append(f'<rect x="{W//2-5}" y="{H-34}" width="10" height="14" fill="{GOLD}">'
             f'<animate attributeName="opacity" values="1;0;1" dur="1.1s" repeatCount="indefinite"/></rect>')

parts.append('</g></svg>')
open(f'{OUT}/banner.svg','w').write(''.join(parts))
print('banner', len(''.join(parts)))

# ---------- DIVIDER pixel ground / wave ----------
W2, H2 = 1200, 46
p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W2} {H2}" width="{W2}" height="{H2}" shape-rendering="crispEdges">']
# dotted pixel line with moving sparkle
for x in range(0, W2, 18):
    p.append(f'<rect x="{x}" y="20" width="9" height="6" fill="#B08D4F" opacity=".95"/>')
for i, c in enumerate([PINK, MINT, SKY, GOLD_L, PURPLE]):
    p.append(star(120+i*240, 16, 4, c, round(1.8+i*.4,1), round(i*.5,1)))
p.append(f'<g><animateTransform attributeName="transform" type="translate" values="0 0;{W2-40} 0;0 0" dur="14s" repeatCount="indefinite"/>'
         f'<rect x="10" y="8" width="8" height="8" fill="{IVORY}"/>'
         f'<rect x="2" y="16" width="6" height="6" fill="{GOLD}" opacity=".7"/></g>')
p.append('</svg>')
open(f'{OUT}/divider.svg','w').write(''.join(p))
print('divider', len(''.join(p)))

# ---------- PROJECT CARD pixel 880x300 ----------
W3, H3 = 880, 300
p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W3} {H3}" width="{W3}" height="{H3}" shape-rendering="crispEdges">']
p.append(f'<defs><clipPath id="c"><rect width="{W3}" height="{H3}" rx="16"/></clipPath></defs><g clip-path="url(#c)">')
p.append(f'<rect width="{W3}" height="{H3}" fill="{NIGHT2}"/>')
for i in range(120):
    x = random.randrange(0, W3, 6); y = random.randrange(0, H3, 6)
    p.append(f'<rect x="{x}" y="{y}" width="6" height="6" fill="#232848" opacity=".45"/>')
# pixel border frame
for x in range(0, W3, 16):
    p.append(f'<rect x="{x}" y="0" width="10" height="8" fill="{GOLD}"/>')
    p.append(f'<rect x="{x}" y="{H3-8}" width="10" height="8" fill="{GOLD}"/>')
for y in range(0, H3, 16):
    p.append(f'<rect x="0" y="{y}" width="8" height="10" fill="{GOLD}"/>')
    p.append(f'<rect x="{W3-8}" y="{y}" width="8" height="10" fill="{GOLD}"/>')
for i in range(16):
    p.append(star(random.randrange(30,W3-30), random.randrange(24,H3-24), 3,
                  random.choice([IVORY,GOLD_L,SKY]), round(random.uniform(1.8,3.4),1), round(random.uniform(0,2.5),1)))
title = 'REMOTION-VOXCPM'
tw = text_width(title, 8)
p.append(pixel_text(title, (W3-tw)//2, 62, 8, IVORY, shadow='#8A6D3B'))
sub = 'LOCAL TTS NARRATION FOR REMOTION'
sw = text_width(sub, 4)
p.append(pixel_text(sub, (W3-sw)//2, 140, 4, SKY))
# mini waveform
bars=17; bw=9; gap=7; total=bars*bw+(bars-1)*gap; x0=(W3-total)//2; base=226
for i in range(bars):
    hmax = 12 + int(26*abs(((i*29)%10)/10-.2)); dur=round(.7+(i%5)*.13,2)
    p.append(f'<rect x="{x0+i*(bw+gap)}" y="{base-hmax}" width="{bw}" height="{hmax}" fill="{colors[i%5]}">'
             f'<animate attributeName="height" values="{hmax};{max(5,hmax//3)};{hmax}" dur="{dur}s" repeatCount="indefinite"/>'
             f'<animate attributeName="y" values="{base-hmax};{base-max(5,hmax//3)};{base-hmax}" dur="{dur}s" repeatCount="indefinite"/></rect>')
p.append(heart(70, 200, 3, PINK, 5.4, .6))
p.append(heart(780, 70, 3, PINK, 6.2, 2.2))
p.append('</g></svg>')
open(f'{OUT}/project-card.svg','w').write(''.join(p))
print('card', len(''.join(p)))

# ---------- CONTACT pixel buttons ----------
def button(fname, label, sub, accent):
    W4, H4 = 560, 110
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W4} {H4}" width="{W4}" height="{H4}" shape-rendering="crispEdges">']
    p.append(f'<rect x="4" y="4" width="{W4-8}" height="{H4-8}" rx="14" fill="{NIGHT2}" stroke="{accent}" stroke-width="3"/>')
    # corner pixels
    for cx, cy in [(4,4),(W4-16,4),(4,H4-16),(W4-16,H4-16)]:
        p.append(f'<rect x="{cx}" y="{cy}" width="12" height="12" fill="{accent}"/>')
    # blinking arrow
    p.append(f'<g><animate attributeName="opacity" values="1;.2;1" dur="1.2s" repeatCount="indefinite"/>'
             + pixel_text('>', 34, 40, 5, accent) + '</g>')
    p.append(pixel_text(label, 84, 30, 6, IVORY))
    p.append(pixel_text(sub, 84, 78, 2, SKY))
    p.append(star(W4-52, 34, 4, GOLD_L, 2.2, 0))
    p.append(heart(W4-84, 62, 3, PINK, 5.6, 1.2, rise=14))
    p.append('</svg>')
    open(f'{OUT}/{fname}','w').write(''.join(p))
    print(fname, len(''.join(p)))

button('btn-portfolio.svg', 'PORTFOLIO', 'VENUSTAR-PORTOFOLIO.VERCEL.APP', GOLD)
button('btn-x.svg', 'X', '@BINTANGZBF', SKY)
button('btn-github.svg', 'GITHUB', 'VENERAXYZ', MINT)
