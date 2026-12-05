import os, sys
OUT = sys.argv[1]
RED="#ff2e55"; VIO="#b05cff"; TEAL="#3fe6c8"; INK="#eee8f6"
BODY="#141118"; SEAM="#332c3d"; LINE="#4a4156"
BODY_PATH="M150,58 L104,70 Q72,80 62,112 L22,296 Q18,314 32,319 L62,327 Q74,329 77,316 L98,196 L100,418 Q100,436 116,436 L284,436 Q300,436 300,418 L302,196 L323,316 Q326,329 338,327 L368,319 Q382,314 378,296 L338,112 Q328,80 296,70 L250,58 Z"

def svg(inner):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 470" width="800" height="940">{inner}</svg>'

def seams_common():
    return (f'<path d="M25,282 Q52,292 81,296" fill="none" stroke="{SEAM}" stroke-width="1.5"/>'
            f'<path d="M375,282 Q348,292 319,296" fill="none" stroke="{SEAM}" stroke-width="1.5"/>'
            f'<path d="M104,70 Q94,130 98,196" fill="none" stroke="{SEAM}" stroke-width="1"/>'
            f'<path d="M296,70 Q306,130 302,196" fill="none" stroke="{SEAM}" stroke-width="1"/>')

def front(prints="", lining_print=""):
    s = f'<path d="{BODY_PATH}" fill="{BODY}" stroke="{LINE}" stroke-width="1.5" stroke-linejoin="round"/>'
    s += seams_common()
    s += f'<path d="M100,410 L196,410 M204,410 L300,410" stroke="{SEAM}" stroke-width="1.5"/>'
    s += f'<path d="M116,296 Q150,292 178,300 L184,404" fill="none" stroke="{SEAM}" stroke-width="1.5"/>'
    s += f'<path d="M284,296 Q250,292 222,300 L216,404" fill="none" stroke="{SEAM}" stroke-width="1.5"/>'
    # hood
    s += f'<path d="M146,62 Q126,98 170,140 L200,150 L230,140 Q274,98 254,62 Q252,30 200,26 Q148,30 146,62 Z" fill="{BODY}" stroke="{LINE}" stroke-width="1.5" stroke-linejoin="round"/>'
    s += f'<path d="M160,64 Q200,42 240,64 Q248,100 214,136 L200,142 L186,136 Q152,100 160,64 Z" fill="#1d0f2c"/>'
    s += lining_print
    s += prints
    # zip
    s += f'<path d="M200,142 L200,434" stroke="#2a2430" stroke-width="6"/>'
    s += f'<path d="M200,142 L200,434" stroke="#6d6578" stroke-width="3" stroke-dasharray="1.5 1.5"/>'
    # drawstrings
    s += f'<path d="M184,130 Q180,160 182,186" fill="none" stroke="#d9d3e3" stroke-width="2.5" stroke-linecap="round"/>'
    s += f'<path d="M216,130 Q220,160 218,186" fill="none" stroke="#d9d3e3" stroke-width="2.5" stroke-linecap="round"/>'
    s += f'<rect x="179.5" y="184" width="5" height="11" rx="1.5" fill="#8a8296"/><rect x="215.5" y="184" width="5" height="11" rx="1.5" fill="#8a8296"/>'
    return s

def zip_pull(kind="plain"):
    if kind=="scope":
        return (f'<circle cx="200" cy="160" r="7" fill="#1a1620" stroke="{INK}" stroke-width="1.6"/>'
                f'<path d="M200,151 L200,169 M191,160 L209,160" stroke="{INK}" stroke-width="1"/><circle cx="200" cy="160" r="1.6" fill="{RED}"/>')
    return f'<rect x="196" y="146" width="8" height="18" rx="3" fill="#bdb6c8"/>'

def back(prints="", hood_print=""):
    s = f'<path d="{BODY_PATH}" fill="{BODY}" stroke="{LINE}" stroke-width="1.5" stroke-linejoin="round"/>'
    s += seams_common()
    s += f'<path d="M100,410 L300,410" stroke="{SEAM}" stroke-width="1.5"/>'
    s += prints
    s += f'<path d="M144,62 Q134,16 200,10 Q266,16 256,62 Q250,116 200,130 Q150,116 144,62 Z" fill="{BODY}" stroke="{LINE}" stroke-width="1.5" stroke-linejoin="round"/>'
    s += f'<path d="M200,12 L200,128" stroke="{SEAM}" stroke-width="1.5"/>'
    s += hood_print
    return s

def drip(x, y1, y2, c=RED, w=2.4):
    return (f'<path d="M{x},{y1} L{x},{y2}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<circle cx="{x}" cy="{y2+1.5}" r="{w*1.05}" fill="{c}"/>')

def crosshair(cx, cy, r, c, w=1.2, gap=0):
    g = gap
    return (f'<path d="M{cx},{cy-r} L{cx},{cy-g} M{cx},{cy+g} L{cx},{cy+r} M{cx-r},{cy} L{cx-g},{cy} M{cx+g},{cy} L{cx+r},{cy}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>')

def bow_skull(cx, cy, k=1.0, sk=INK, bow=VIO):
    # small bow-skull icon centered at cx,cy
    def P(x,y): return f"{cx+x*k:.1f},{cy+y*k:.1f}"
    s = f'<path d="M{P(0,-9)} L{P(-12,-16)} Q{P(-15,-9)} {P(-11,-3)} Z M{P(0,-9)} L{P(12,-16)} Q{P(15,-9)} {P(11,-3)} Z" fill="{bow}" stroke="{sk}" stroke-width="{0.8*k:.2f}" stroke-linejoin="round"/>'
    s += f'<circle cx="{cx:.1f}" cy="{cy-9*k:.1f}" r="{2.4*k:.1f}" fill="{bow}" stroke="{sk}" stroke-width="{0.8*k:.2f}"/>'
    s += f'<path d="M{P(-9,4)} Q{P(-10,-7)} {P(0,-7)} Q{P(10,-7)} {P(9,4)} Q{P(8,8)} {P(5,8)} L{P(5,12)} L{P(-5,12)} L{P(-5,8)} Q{P(-8,8)} {P(-9,4)} Z" fill="none" stroke="{sk}" stroke-width="{1.1*k:.2f}" stroke-linejoin="round"/>'
    s += f'<circle cx="{cx-4*k:.1f}" cy="{cy+1*k:.1f}" r="{2.3*k:.1f}" fill="{sk}"/><circle cx="{cx+4*k:.1f}" cy="{cy+1*k:.1f}" r="{2.3*k:.1f}" fill="{sk}"/>'
    return s

def broken_heart(cx, cy, k, c, w=2):
    def P(x,y): return f"{cx+x*k:.1f},{cy+y*k:.1f}"
    return (f'<path d="M{P(0,-4)} Q{P(-6,-12)} {P(-11,-6)} Q{P(-15,0)} {P(0,12)} Q{P(15,0)} {P(11,-6)} Q{P(6,-12)} {P(0,-4)} Z" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/>'
            f'<path d="M{P(0,-4)} L{P(-2,1)} L{P(2,4)} L{P(-1,9)}" fill="none" stroke="{c}" stroke-width="{w*0.8:.2f}" stroke-linejoin="round"/>')

SKETCH = 'fill="none" stroke-linecap="round"'

# ---------- CONCEPT 1: РАСКОЛ ----------
def c1_front():
    p = '<g transform="translate(0,22)">'
    # hair strands
    for d in ["M136,160 Q150,184 144,206","M152,156 Q166,178 168,200","M166,160 Q176,176 180,190",
              "M222,160 Q226,176 222,192","M236,156 Q246,180 248,200","M254,160 Q264,182 266,206"]:
        p += f'<path d="{d}" {SKETCH} stroke="{INK}" stroke-width="1.1" opacity="0.75"/>'
    # left eye red
    p += f'<path d="M126,214 Q150,194 188,206" {SKETCH} stroke="{RED}" stroke-width="3.2"/>'
    p += f'<path d="M124,212 Q148,198 186,203" {SKETCH} stroke="{RED}" stroke-width="1" opacity="0.6"/>'
    p += f'<path d="M134,222 Q156,232 184,219" {SKETCH} stroke="{RED}" stroke-width="1.2"/>'
    p += f'<circle cx="162" cy="214" r="9.5" fill="#2a0710" stroke="{RED}" stroke-width="1.6"/>'
    p += f'<ellipse cx="162" cy="214" rx="2.2" ry="7" fill="{RED}"/><circle cx="166" cy="210" r="2" fill="{INK}"/>'
    p += drip(150,227,252) + drip(164,229,268) + drip(176,226,241)
    # right eye violet
    p += f'<path d="M212,206 Q250,194 274,214" {SKETCH} stroke="{VIO}" stroke-width="3.2"/>'
    p += f'<path d="M214,202 Q246,190 272,207" {SKETCH} stroke="{TEAL}" stroke-width="1" opacity="0.9"/>'
    p += f'<path d="M216,219 Q244,232 266,222" {SKETCH} stroke="{VIO}" stroke-width="1.2"/>'
    p += f'<circle cx="238" cy="214" r="9.5" fill="#1d0b33" stroke="{VIO}" stroke-width="1.6"/>'
    p += crosshair(238,214,7,VIO,1.2,2) + f'<circle cx="238" cy="214" r="1.3" fill="{INK}"/><circle cx="242" cy="210" r="1.8" fill="{INK}"/>'
    p += bow_skull(282,180,0.9) + '</g>'
    # sleeves
    p += f'<text x="0" y="0" transform="translate(66,262) rotate(-78)" font-family="Arial Black, Arial, sans-serif" font-weight="900" font-size="13" letter-spacing="3" fill="{VIO}">DEK0CS</text>'
    p += drip(334,296,312,RED,1.8) + drip(344,297,322,RED,1.8) + drip(356,296,308,RED,1.8)
    lining = f'<path d="M172,74 Q200,60 228,74" {SKETCH} stroke="{VIO}" stroke-width="1" opacity="0.8"/>' + broken_heart(200,96,0.8,VIO,1.4)
    return svg(front(p, lining) + zip_pull())

def c1_back():
    p = ""
    # sketch rings
    p += f'<ellipse cx="200" cy="262" rx="98" ry="34" transform="rotate(-14 200 262)" {SKETCH} stroke="{VIO}" stroke-width="1.4" opacity="0.7"/>'
    p += f'<ellipse cx="202" cy="258" rx="92" ry="40" transform="rotate(10 202 258)" {SKETCH} stroke="{VIO}" stroke-width="1" opacity="0.5"/>'
    # skull
    p += f'<path d="M152,252 Q148,192 200,188 Q252,192 248,252 Q248,274 234,280 L234,304 L166,304 L166,280 Q152,274 152,252 Z" fill="{BODY}" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>'
    p += f'<path d="M156,246 Q154,200 198,194" {SKETCH} stroke="{INK}" stroke-width="1" opacity="0.6"/>'
    # left socket: red crosshair eye
    p += f'<circle cx="178" cy="250" r="15" fill="#2a0710" stroke="{RED}" stroke-width="2.4"/>'
    p += crosshair(178,250,22,RED,1.4,4) + f'<circle cx="178" cy="250" r="2.2" fill="{RED}"/>'
    # right socket: violet broken heart
    p += f'<circle cx="222" cy="250" r="15" fill="#1d0b33" stroke="{VIO}" stroke-width="2.4"/>'
    p += broken_heart(222,250,0.85,VIO,1.8)
    p += f'<path d="M195,276 L200,266 L205,276 Z" fill="{INK}"/>'
    for x in range(176,228,8):
        p += f'<path d="M{x},286 L{x},304" stroke="{INK}" stroke-width="1.4"/>'
    p += f'<path d="M166,292 L234,292" stroke="{INK}" stroke-width="1.2"/>'
    # bow
    p += f'<path d="M236,198 L210,180 Q203,198 214,210 Z M236,198 L262,178 Q270,198 256,210 Z" fill="{VIO}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>'
    p += f'<circle cx="236" cy="198" r="5.5" fill="{VIO}" stroke="{INK}" stroke-width="1.6"/>'
    # drips
    p += drip(172,304,330) + drip(186,304,352) + drip(214,304,340) + drip(228,304,322)
    p += f'<text x="200" y="168" text-anchor="middle" font-family="Arial Black, Arial, sans-serif" font-weight="900" font-size="26" letter-spacing="4" fill="{INK}">DEKOXEMO</text>'
    p += f'<text x="200" y="390" text-anchor="middle" font-family="DejaVu Sans Mono, Menlo, monospace" font-size="11" letter-spacing="6" fill="{VIO}">deko_O</text>'
    return svg(back(p))

# ---------- CONCEPT 2: ПРИЦЕЛ ----------
def c2_front():
    p = ""
    cx, cy = 252, 214
    p += f'<path d="M{cx-22},{cy+2} Q{cx},{cy-18} {cx+22},{cy-2}" {SKETCH} stroke="{VIO}" stroke-width="2.4"/>'
    p += f'<path d="M{cx-18},{cy+6} Q{cx},{cy+16} {cx+18},{cy+4}" {SKETCH} stroke="{VIO}" stroke-width="1"/>'
    p += f'<circle cx="{cx}" cy="{cy}" r="8" fill="#1d0b33" stroke="{VIO}" stroke-width="1.4"/>'
    p += crosshair(cx,cy,26,INK,0.9,10) + f'<circle cx="{cx}" cy="{cy}" r="1.8" fill="{RED}"/>'
    p += f'<text x="{cx}" y="{cy+40}" text-anchor="middle" font-family="DejaVu Sans Mono, Menlo, monospace" font-size="8" letter-spacing="2" fill="{INK}">deko_O</text>'
    # sleeve ruler (reticle ticks) on viewer-left sleeve
    for i in range(9):
        t = i/8; x = 84 - 34*t; y = 130 + 160*t
        L = 9 if i%4==0 else 5
        p += f'<path d="M{x:.1f},{y:.1f} L{x+L:.1f},{y+2:.1f}" stroke="{INK}" stroke-width="1.2" opacity="0.85"/>'
    p += f'<text transform="translate(338,250) rotate(78)" font-family="DejaVu Sans Mono, Menlo, monospace" font-size="10" letter-spacing="3" fill="{RED}">ONE.TAP</text>'
    lining = crosshair(200,92,22,VIO,1,6) + f'<circle cx="200" cy="92" r="14" fill="none" stroke="{VIO}" stroke-width="1"/>'
    return svg(front(p, lining) + zip_pull("scope"))

def c2_back():
    p = ""
    cx, cy, r = 200, 266, 80
    R = r+12
    p += f'<defs><path id="ring" d="M{cx-R},{cy} A{R},{R} 0 0,1 {cx+R},{cy}"/></defs>'
    p += f'<circle cx="{cx}" cy="{cy}" r="{r+22}" fill="none" stroke="{VIO}" stroke-width="1" opacity="0.6"/>'
    p += f'<text font-family="DejaVu Sans Mono, Menlo, monospace" font-size="10" letter-spacing="1.8" fill="{VIO}" text-anchor="middle"><textPath href="#ring" startOffset="50%">100K В СУМКЕ У ПАПЫ ✦ PREM41K</textPath></text>'
    p += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#08070b" stroke="{INK}" stroke-width="3"/>'
    # eye inside scope
    p += f'<path d="M136,268 Q190,222 262,252" {SKETCH} stroke="{VIO}" stroke-width="4.5"/>'
    p += f'<path d="M140,262 Q190,224 258,246" {SKETCH} stroke="{TEAL}" stroke-width="1.2" opacity="0.9"/>'
    p += f'<path d="M146,282 Q196,304 254,272" {SKETCH} stroke="{VIO}" stroke-width="1.6"/>'
    p += f'<circle cx="{cx}" cy="{cy}" r="22" fill="#1d0b33" stroke="{VIO}" stroke-width="2"/>'
    p += f'<circle cx="{cx+8}" cy="{cy-8}" r="4" fill="{INK}"/>'
    # AWP-style reticle: thick posts + thin center
    p += f'<path d="M{cx-r},{cy} L{cx+r},{cy} M{cx},{cy-r} L{cx},{cy+r}" stroke="{INK}" stroke-width="1"/>'
    p += f'<path d="M{cx-r},{cy} L{cx-r+34},{cy} M{cx+r-34},{cy} L{cx+r},{cy} M{cx},{cy+r} L{cx},{cy+r-34}" stroke="{INK}" stroke-width="5"/>'
    p += f'<circle cx="{cx}" cy="{cy}" r="2.6" fill="{RED}"/>'
    p += drip(186,346,372) + drip(200,347,388) + drip(214,346,364)
    p += f'<text x="200" y="146" text-anchor="middle" font-family="Arial Black, Arial, sans-serif" font-weight="900" font-size="24" letter-spacing="4" fill="{INK}">DEKOXEMO</text>'
    hood = crosshair(200,70,16,VIO,1.2,5) + f'<circle cx="200" cy="70" r="10" fill="none" stroke="{VIO}" stroke-width="1.2"/>'
    return svg(back(p, hood))

# ---------- CONCEPT 3: КОНСОЛЬ ----------
def c3_front():
    p = ""
    # wearer's left chest (viewer right): console prompt
    p += f'<text x="216" y="212" font-family="DejaVu Sans Mono, Menlo, monospace" font-size="11" fill="{VIO}">]</text>'
    p += f'<text x="226" y="212" font-family="DejaVu Sans Mono, Menlo, monospace" font-size="11" fill="{INK}">deko_O</text>'
    p += f'<rect x="273" y="203" width="6" height="11" fill="{VIO}"/>'
    p += f'<text x="216" y="226" font-family="DejaVu Sans Mono, Menlo, monospace" font-size="7" fill="{RED}">input lag: 999ms</text>'
    # viewer left: small generic yogurt bottle (no brand)
    bx, by = 160, 206
    p += f'<rect x="{bx-6}" y="{by-14}" width="12" height="6" rx="1.5" fill="{RED}"/>'
    p += f'<path d="M{bx-6},{by-8} L{bx+6},{by-8} L{bx+6},{by-5} Q{bx+12},{by-1} {bx+12},{by+7} L{bx+12},{by+24} Q{bx+12},{by+28} {bx+8},{by+28} L{bx-8},{by+28} Q{bx-12},{by+28} {bx-12},{by+24} L{bx-12},{by+7} Q{bx-12},{by-1} {bx-6},{by-5} Z" fill="none" stroke="{INK}" stroke-width="1.4" stroke-linejoin="round"/>'
    p += f'<path d="M{bx-12},{by+10} L{bx+12},{by+10} M{bx-12},{by+19} L{bx+12},{by+19}" stroke="{VIO}" stroke-width="1.2"/>'
    p += f'<path d="M{bx-1},{by+12} Q{bx-6},{by+11} {bx-4},{by+15} L{bx},{by+18} L{bx+4},{by+15} Q{bx+6},{by+11} {bx+1},{by+12} Z" fill="{RED}"/>'
    p += f'<text transform="translate(62,268) rotate(-78)" font-family="DejaVu Sans Mono, Menlo, monospace" font-weight="700" font-size="12" letter-spacing="3" fill="{VIO}">PREM41K</text>'
    # killfeed on other sleeve
    p += f'<g transform="translate(332,170) rotate(78)"><rect x="-4" y="-10" width="96" height="14" rx="2" fill="#2a0710" stroke="{RED}" stroke-width="0.8"/>'
    p += f'<text x="0" y="0" font-family="DejaVu Sans Mono, Menlo, monospace" font-size="7.5" fill="{INK}">deko_O</text>'
    p += crosshair(38,-3,4.5,RED,1,1.2) + f'<circle cx="38" cy="-3" r="3" fill="none" stroke="{RED}" stroke-width="0.8"/>'
    p += f'<text x="46" y="0" font-family="DejaVu Sans Mono, Menlo, monospace" font-size="7.5" fill="#c9bfd6">input lag</text></g>'
    lining = ''.join(f'<text x="200" y="{78+i*14}" text-anchor="middle" font-family="DejaVu Sans Mono, Menlo, monospace" font-size="7" letter-spacing="2" fill="{VIO}" opacity="0.8">PREM41K</text>' for i in range(4))
    return svg(front(p, lining) + zip_pull())

def c3_back():
    p = ""
    x0, y0, w, h = 116, 176, 168, 186
    p += f'<text x="200" y="160" text-anchor="middle" font-family="Arial Black, Arial, sans-serif" font-weight="900" font-size="24" letter-spacing="4" fill="{INK}">DEKOXEMO</text>'
    p += f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="4" fill="#08070b" stroke="{VIO}" stroke-width="1.6"/>'
    p += f'<path d="M{x0},{y0+16} L{x0+w},{y0+16}" stroke="{VIO}" stroke-width="1.2"/>'
    p += f'<text x="{x0+8}" y="{y0+11}" font-family="DejaVu Sans Mono, Menlo, monospace" font-size="7.5" fill="{VIO}">console</text>'
    for i,c in enumerate([RED, VIO, INK]):
        p += f'<circle cx="{x0+w-30+i*9}" cy="{y0+8}" r="2.6" fill="{c}"/>'
    lines = [("]", "connect deko_O", INK), (">", "input lag: 999 ms", RED), (">", "ping: ∞", RED),
             (">", "интернета дома нет)))))", INK), (">", "актимель: 1 шт.", INK), (">", "100k в сумке у папы", VIO),
             (">", "PREM41K", VIO), ("]", "quit", INK), ("//", "в п**ду эту игру", "#8d8399")]
    for i,(pr,t,c) in enumerate(lines):
        y = y0+34+i*16
        p += f'<text x="{x0+8}" y="{y}" font-family="DejaVu Sans Mono, Menlo, monospace" font-size="8.6" fill="{VIO if pr!="//" else "#8d8399"}">{pr}</text>'
        p += f'<text x="{x0+24}" y="{y}" font-family="DejaVu Sans Mono, Menlo, monospace" font-size="8.6" fill="{c}">{t}</text>'
    p += f'<rect x="{x0+24}" y="{y0+h-16}" width="6" height="10" fill="{VIO}"/>'
    # killfeed bar under console
    p += f'<rect x="132" y="374" width="136" height="18" rx="2" fill="#2a0710" stroke="{RED}" stroke-width="1"/>'
    p += f'<text x="140" y="387" font-family="DejaVu Sans Mono, Menlo, monospace" font-size="9" fill="{INK}">deko_O</text>'
    p += crosshair(188,383,6,RED,1.2,1.6) + f'<circle cx="188" cy="383" r="4" fill="none" stroke="{RED}" stroke-width="1"/>'
    p += f'<text x="198" y="387" font-family="DejaVu Sans Mono, Menlo, monospace" font-size="9" fill="#c9bfd6">input lag</text>'
    return svg(back(p))

for name, fn in [("c1-front",c1_front),("c1-back",c1_back),("c2-front",c2_front),("c2-back",c2_back),("c3-front",c3_front),("c3-back",c3_back)]:
    open(os.path.join(OUT, name+".svg"),"w").write(fn())
print("ok")
