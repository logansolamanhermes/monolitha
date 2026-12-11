#!/usr/bin/env python3
"""Build the 11 MONOLITHA SVG diagrams. Palette only: Basalt #0D0D0D,
Archival Paper #F2F0EB, Alpine Red #D92B2B, Ash #8C8C8C.
Fonts: Archivo/Neue Haas Grotesk (display, ALL-CAPS, -3% tracking), IBM Plex Mono (technical).
No shadows, no gradients, no rounded container strokes.
The portal icon is the Monolith: a solid vertical rectangle, width 0.22X,
height = cap-height (1.0X); in lockups it sits 0.5X left of the wordmark,
where X = wordmark cap-height."""
import pathlib, math
OUT = pathlib.Path.home() / "workspace/brands/monolitha/assets/img"
OUT.mkdir(parents=True, exist_ok=True)
INK="#0D0D0D"; PAPER="#F2F0EB"; SIGNAL="#D92B2B"; SLATE="#8C8C8C"
MUT="#8C8C8C"; FAINT="#A8A49A"; LINE="#D8D4C6"; GREY="#8F8B80"; GREY2="#C9C5B6"; GREY3="#6E6A60"
DISP="Archivo, 'Neue Haas Grotesk', 'Helvetica Neue', Arial, sans-serif"
MONO="'IBM Plex Mono', ui-monospace, SFMono-Regular, Menlo, monospace"

def svg(w,h,body,bg=PAPER):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">
<rect width="{w}" height="{h}" fill="{bg}"/>
{body}
</svg>
'''

def figlabel(x,y,txt):
    return f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="15" letter-spacing="2.5" fill="{SIGNAL}">{esc(txt)}</text>'

def mono(x,y,s,size=16,fill=INK,anchor="start",ls="1.5",weight="400"):
    return f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="{size}" letter-spacing="{ls}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{esc(s)}</text>'

def disp(x,y,s,size=100,fill=INK,anchor="start",ls="-3",weight="700"):
    return f'<text x="{x}" y="{y}" font-family="{DISP}" font-size="{size}" letter-spacing="{ls}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{esc(s)}</text>'

def esc(s):
    return s.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")

def monolith(x, y, w, h, fill=INK):
    """Solid vertical rectangle portal block. (x,y) = top-left corner."""
    return f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" fill="{fill}"/>'

def redx(cx, cy, r=26, w=6):
    """Alpine Red X mark, centred at (cx,cy), half-size r."""
    return (f'<line x1="{cx-r}" y1="{cy-r}" x2="{cx+r}" y2="{cy+r}" stroke="{SIGNAL}" stroke-width="{w}" stroke-linecap="square"/>'
            f'<line x1="{cx+r}" y1="{cy-r}" x2="{cx-r}" y2="{cy+r}" stroke="{SIGNAL}" stroke-width="{w}" stroke-linecap="square"/>')

# ---- 02.1 monolith-lockup 1600x500 ----
# X = cap-height = 108 (font 150). Monolith w = 0.22X = 24, h = 1.0X = 108, offset 0.5X = 54.
b=[]
b.append(figlabel(64,52,"FIG 02.1 — PRIMARY HORIZONTAL LOCKUP"))
b.append('<rect x="120" y="86" width="1360" height="330" fill="none" stroke="#A8A49A" stroke-width="1" stroke-dasharray="6 5"/>')
b.append(mono(120,78,"CLEAR SPACE — 1 MONOLITH-HEIGHT",13,FAINT))
b.append(monolith(160,197,24,108))
b.append(disp(238,305,"MONOLITHA",150).replace("<text ","<text textLength=\"830\" lengthAdjust=\"spacingAndGlyphs\" "))
b.append(f'<text x="1084" y="225" font-family="{MONO}" font-size="42" fill="{INK}">®</text>')
# 0.5X dimension between monolith right (184) and wordmark left (238)
b.append(f'<line x1="184" y1="345" x2="238" y2="345" stroke="{SIGNAL}" stroke-width="2"/><line x1="184" y1="339" x2="184" y2="351" stroke="{SIGNAL}" stroke-width="2"/><line x1="238" y1="339" x2="238" y2="351" stroke="{SIGNAL}" stroke-width="2"/>')
b.append(mono(211,372,"0.5X",15,SIGNAL,"middle"))
# 1.0X vertical dimension left of monolith (x=120, y 197-305)
b.append(f'<line x1="140" y1="197" x2="140" y2="305" stroke="{SIGNAL}" stroke-width="2"/><line x1="134" y1="197" x2="146" y2="197" stroke="{SIGNAL}" stroke-width="2"/><line x1="134" y1="305" x2="146" y2="305" stroke="{SIGNAL}" stroke-width="2"/>')
b.append(f'<text x="118" y="251" font-family="{MONO}" font-size="15" letter-spacing="1.5" fill="{SIGNAL}" text-anchor="middle" transform="rotate(-90 118 251)">1.0X = MONOLITH HEIGHT</text>')
b.append(mono(64,478,"MONOLITH 0.5X LEFT OF WORDMARK · OPTICALLY CENTRED TO CAP-CENTRE · MIN. 16 PX / 6 MM",13,MUT))
(OUT/"monolith-lockup.svg").write_text(svg(1600,500,"\n".join(b)))

# ---- 02.2 monolith-mantra-lockup 1600x420 ----
# X=68, font 96, monolith w=15, h=68, offset 34
b=[]
b.append(figlabel(64,52,"FIG 02.2 — MANTRA LOCKUP"))
b.append(monolith(120,164,15,68))
b.append(disp(169,232,"MONOLITHA",96).replace("<text ","<text textLength=\"530\" lengthAdjust=\"spacingAndGlyphs\" "))
b.append(f'<text x="712" y="180" font-family="{MONO}" font-size="34" fill="{INK}">®</text>')
# divider: 2pt red, full cap-height (cap top 164, baseline 232), x=762
b.append(f'<rect x="762" y="164" width="3" height="68" fill="{SIGNAL}"/>')
b.append(mono(763,290,"2 PT",13,SIGNAL,"middle"))
# mantra mono +14% tracking, font 40, letter-spacing 5.6
b.append(f'<text x="800" y="224" font-family="{MONO}" font-size="40" letter-spacing="5.6" fill="{INK}">IMMOVABLE.</text>')
b.append(mono(64,380,"DIVIDER FULL CAP-HEIGHT · 0.5X OFFSET · TERMINAL FULL STOP MANDATORY",13,MUT))
(OUT/"monolith-mantra-lockup.svg").write_text(svg(1600,420,"\n".join(b)))

# ---- 02.3 misuse grid 1600x900, 3x2 ----
panels=[
 ("1 · TILT (8°)","tilt"),
 ("2 · HORIZONTAL STRETCH","stretch"),
 ("3 · DROP SHADOW","shadow"),
 ("4 · NEXT TO THE WORD “WARM”","warm"),
 ("5 · USED AS A BULLET POINT","bullet"),
 ("6 · RE-COLOURED ALPINE RED","signal"),
]
b=[figlabel(64,52,"FIG 02.3 — LOCKUP MISUSE · SIX VIOLATIONS · EACH MARKED WITH A RED X")]
pw,ph=480,360; ox,oy=64,88
for i,(cap,kind) in enumerate(panels):
    x=ox+(i%3)*(pw+32); y=oy+(i//3)*(ph+32)
    b.append(f'<rect x="{x}" y="{y}" width="{pw}" height="{ph}" fill="#FBFAF6" stroke="{INK}" stroke-width="1"/>')
    b.append(redx(x+pw-40, y+40, 24, 7))
    cx,cy=x+pw//2, y+150
    if kind=="tilt":
        b.append(f'<g transform="rotate(8 {cx} {cy})">{monolith(cx-110,cy-34,15,68)}<text x="{cx-80}" y="{cy+16}" font-family="{DISP}" font-size="40" letter-spacing="-1.2" font-weight="700" fill="{INK}">MONOLITHA</text></g>')
    elif kind=="stretch":
        b.append(f'<g transform="translate({cx-170} {cy-20}) scale(1.3 1)">{monolith(0,0,15,68)}<text x="30" y="34" font-family="{DISP}" font-size="34" letter-spacing="-1" font-weight="700" fill="{INK}">MONOLITHA</text></g>')
    elif kind=="shadow":
        b.append(monolith(cx-108,cy-26,15,68,GREY2))
        b.append(monolith(cx-110,cy-34,15,68))
        b.append(f'<text x="{cx-80}" y="{cy+16}" font-family="{DISP}" font-size="40" letter-spacing="-1.2" font-weight="700" fill="{INK}">MONOLITHA</text>')
    elif kind=="warm":
        b.append(monolith(cx-200,cy-30,13,60))
        b.append(f'<text x="{cx-175}" y="{cy+14}" font-family="{DISP}" font-size="32" letter-spacing="-1" font-weight="700" fill="{INK}">MONOLITHA</text><text x="{cx+120}" y="{cy+14}" font-family="{DISP}" font-size="32" fill="{MUT}">Warm</text>')
    elif kind=="bullet":
        b.append(monolith(x+84,cy-54,10,28))
        b.append(f'<text x="{x+110}" y="{cy-32}" font-family="{DISP}" font-size="22" fill="{INK}">IMMOVABLE</text>')
        b.append(monolith(x+84,cy-4,10,28))
        b.append(f'<text x="{x+110}" y="{cy+18}" font-family="{DISP}" font-size="22" fill="{INK}">MEASURED</text>')
        b.append(f'<text x="{x+70}" y="{cy+70}" font-family="{MONO}" font-size="13" fill="{MUT}">BULLET USE — PROHIBITED</text>')
    elif kind=="signal":
        b.append(monolith(cx-110,cy-34,15,68,SIGNAL))
        b.append(f'<text x="{cx-80}" y="{cy+16}" font-family="{DISP}" font-size="40" letter-spacing="-1.2" font-weight="700" fill="{SIGNAL}">MONOLITHA</text>')
    b.append(mono(x+16,y+ph-18,cap.lower(),15,INK))
(OUT/"lockup-misuse-grid.svg").write_text(svg(1600,900,"\n".join(b)))

# ---- 03.1 index-anatomy 1600x520 ----
b=[figlabel(64,52,"FIG 03.1 — BROADCAST INDEX BAR · ANATOMY")]
b.append(f'<line x1="300" y1="130" x2="300" y2="202" stroke="{SIGNAL}" stroke-width="3"/>')
b.append(f'<line x1="1180" y1="130" x2="1180" y2="202" stroke="{SIGNAL}" stroke-width="3"/>')
b.append(f'<line x1="300" y1="166" x2="1180" y2="166" stroke="{INK}" stroke-width="1"/>')
b.append(f'<text x="740" y="190" font-family="{MONO}" font-size="40" letter-spacing="7" fill="{INK}" text-anchor="middle">IMMOVABLE</text>')
b.append(mono(300,120,"2 PT",13,SIGNAL,"middle"))
b.append(mono(1180,120,"2 PT",13,SIGNAL,"middle"))
b.append(mono(740,110,"CAP-HEIGHT + 20%",13,MUT,"middle"))
b.append(f'<line x1="312" y1="230" x2="480" y2="230" stroke="{SIGNAL}" stroke-width="1.5"/>')
b.append(mono(396,258,"0.5X MIN PADDING",13,SIGNAL,"middle"))
b.append(f'<rect x="64" y="310" width="1472" height="64" fill="none" stroke="{INK}" stroke-width="1"/>')
b.append(f'<line x1="96" y1="326" x2="96" y2="358" stroke="{SIGNAL}" stroke-width="3"/><line x1="1504" y1="326" x2="1504" y2="358" stroke="{SIGNAL}" stroke-width="3"/>')
b.append(f'<text x="800" y="355" font-family="{MONO}" font-size="28" letter-spacing="5" fill="{INK}" text-anchor="middle">| 4,200 M · −8°C · OVERCAST |</text>')
b.append(mono(64,400,"CORRECT — ONE MEASUREMENT PER CLAIM",13,INK))
b.append(f'<rect x="64" y="424" width="1472" height="64" fill="none" stroke="{FAINT}" stroke-width="1"/>')
b.append(f'<line x1="96" y1="440" x2="96" y2="472" stroke="{SIGNAL}" stroke-width="3"/><line x1="800" y1="440" x2="800" y2="472" stroke="{SIGNAL}" stroke-width="3"/><line x1="1504" y1="440" x2="1504" y2="472" stroke="{SIGNAL}" stroke-width="3"/>')
b.append(f'<text x="800" y="469" font-family="{MONO}" font-size="28" letter-spacing="5" fill="{MUT}" text-anchor="middle">| 4,200 M · −8°C · OVERCAST |</text>')
b.append(f'<line x1="120" y1="456" x2="1480" y2="456" stroke="{SIGNAL}" stroke-width="3"/>')
b.append(mono(64,512,"WRONG — INTRUSIVE TICK-MARK INSIDE THE BAR",13,SIGNAL))
(OUT/"index-anatomy.svg").write_text(svg(1600,520,"\n".join(b)))

# ---- 03.2 topographic-overlay 1600x900 ----
b=[figlabel(64,52,"FIG 03.2 — TOPOGRAPHIC OVERLAY · CONTOUR SPECIMEN")]
for k in range(9):
    y0=180+k*70
    pts=[]
    for x in range(64,1537,64):
        y=y0+38*math.sin((x/220)+k*0.9)+18*math.sin(x/97+k)
        pts.append(f"{x},{y:.0f}")
    d="M "+" L ".join(pts)
    b.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="1" opacity="0.12"/>')
for k in range(5):
    cx,cy=1150,650
    rx=120+k*55; ry=55+k*28
    b.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{INK}" stroke-width="1" opacity="0.12"/>')
# masked clear field upper third: dashed rectangle 180 wide (2 monolith-heights) at (710,210), monolith inside
b.append(f'<rect x="710" y="210" width="180" height="180" fill="{PAPER}" stroke="{INK}" stroke-width="1" stroke-dasharray="5 4"/>')
b.append(monolith(788,240,20,120))
b.append(mono(800,420,"CLEAR FIELD — 1 MONOLITH-HEIGHT",13,INK,"middle"))
b.append(mono(64,860,"0.5 PT BASALT HAIRLINES · 10–14% OPACITY · NO ISLAND SMALLER THAN A MONOLITH-HEIGHT · CONTOURS BEHIND TYPE",13,MUT))
(OUT/"topographic-overlay.svg").write_text(svg(1600,900,"\n".join(b)))

# ---- 04.1 type-specimen 1600x900 ----
rows=[
 ("H1 — 48 PT · −3% · ALL-CAPS","IMMOVABLE AT 4,200 METRES",64,INK),
 ("H2 — 24 PT · −3% · ALL-CAPS","MEASURED TO THE MILLIMETRE",40,INK),
 ("H3 — 14 PT · −1% · ALL-CAPS","FIELD RECORD 014",28,INK),
 ("LEDE — 11 PT · 0 · SENTENCE","To stand immovable against high-altitude weather.",22,MUT),
 ("BODY — 9.5 PT · 0 · SENTENCE","The garment is the block; the seam tape is the proof.",20,MUT),
 ("CAPTION — 7 PT · +2% · SENTENCE","| FIELD RECORD 014 | −8.0°C · 4,200 M · OVERCAST | 06:14",16,MUT),
]
b=[figlabel(64,52,"FIG 04.1 — TYPE SPECIMEN · DISPLAY LADDER")]
y=130
for ann,txt,size,fill in rows:
    b.append(disp(64,y,txt,size,fill))
    b.append(mono(1536,y,ann,13,MUT,"end"))
    y+= 95 if size>=40 else 62
b.append(f'<line x1="64" y1="640" x2="1536" y2="640" stroke="{INK}" stroke-width="1"/>')
b.append(mono(64,680,"PROHIBITED",15,SIGNAL))
prohib=[
 ("Immovable at 4,200 Metres","sentence case"),
 ("IMMOVABLE  AT  4,200 METRES","positive tracking"),
 ("IMMOVABLE AT 4,200 METRES™","wrong trademark"),
]
yy=730
for txt,note in prohib:
    b.append(f'<text x="64" y="{yy}" font-family="{DISP}" font-size="30" letter-spacing="-0.9" font-weight="700" fill="{MUT}">{txt}</text>')
    b.append(f'<line x1="64" y1="{yy-10}" x2="980" y2="{yy-10}" stroke="{SIGNAL}" stroke-width="3"/>')
    b.append(mono(1020,yy,note.upper(),14,SIGNAL))
    yy+=62
b.append(mono(64,880,"DISPLAY: NEUE HAAS GROTESK BOLD · TECHNICAL: IBM PLEX MONO · NUMBERS IN MONO",13,MUT))
(OUT/"type-specimen.svg").write_text(svg(1600,900,"\n".join(b)))

# ---- 05.1 volume-tiers 1600x700 ----
tiers=[
 ("LOW","90% PHOTOGRAPHY / 10% BASALT","LOOKBOOK",[(0.90,GREY),(0.10,INK)]),
 ("MEDIUM","60% ARCHIVAL PAPER / 30% BASALT / 10% ALPINE RED","COMMERCE",[(0.60,PAPER),(0.30,INK),(0.10,SIGNAL)]),
 ("HIGH","80% ALPINE RED / 20% BASALT","ALERT",[(0.80,SIGNAL),(0.20,INK)]),
]
b=[figlabel(64,52,"FIG 05.1 — COLOR & BRAND VOLUME · THREE TIERS")]
y=110
for name,ratio,ctx,segs in tiers:
    b.append(mono(64,y+28,name,20,INK))
    b.append(mono(64,y+58,ratio,14,MUT))
    b.append(mono(1536,y+28,ctx,14,MUT,"end"))
    x=64; bw=1472
    for frac,col in segs:
        w=bw*frac
        stroke = INK if col==PAPER else "none"
        b.append(f'<rect x="{x:.0f}" y="{y+72}" width="{w:.0f}" height="72" fill="{col}" stroke="{stroke}" stroke-width="1"/>')
        x+=w
    x=64
    for frac,col in segs:
        pct=int(round(frac*100))
        tc = PAPER if col in (INK,SIGNAL) else INK
        if frac>=0.10:
            b.append(mono(x+12,y+118,f"{pct}%",16,tc))
        x+=bw*frac
    y+=200
b.append(mono(64,680,"VOLUME ESCALATES, IT DOES NOT BLEND — A HIGH-VOLUME ALERT BECOMES AN ALPINE RED PAGE",13,MUT))
(OUT/"volume-tiers.svg").write_text(svg(1600,700,"\n".join(b)))

# ---- 06.2 zdepth-framing 1600x900 ----
b=[figlabel(64,52,"FIG 06.2 — Z-DEPTH FRAMING · THREE PLANES · RECTANGLE PORTAL")]
b.append(f'<path d="M64 300 L400 240 L700 290 L1000 230 L1300 285 L1536 250 L1536 900 L64 900 Z" fill="#E9E6DC"/>')
b.append(f'<path d="M64 300 L400 240 L700 290 L1000 230 L1300 285 L1536 250" fill="none" stroke="{INK}" stroke-width="2"/>')
b.append(mono(1536,280,"BACKGROUND: GLACIER RIDGE + PAPER SKY",13,MUT,"end"))
b.append(f'<rect x="700" y="330" width="200" height="360" fill="{GREY2}"/>')
b.append(f'<circle cx="800" cy="300" r="42" fill="{GREY2}"/>')
b.append(f'<rect x="730" y="380" width="140" height="180" fill="{GREY}"/>')
b.append(mono(800,620,"MIDGROUND — SUBJECT, SHARP",13,INK,"middle"))
# monolith rectangle portal framing the subject: 40 wide x 260 tall, top-left (780,300)
b.append(monolith(780,300,40,260))
b.append(mono(980,430,"PORTAL — SOLID RECTANGLE",14,INK))
b.append(f'<line x1="830" y1="430" x2="970" y2="430" stroke="{INK}" stroke-width="1"/>')
b.append(f'<path d="M64 700 L300 640 L520 690 L760 630 L1020 690 L1240 640 L1536 700 L1536 900 L64 900 Z" fill="{GREY3}"/>')
b.append(f'<path d="M64 700 L300 640 L520 690 L760 630 L1020 690 L1240 640 L1536 700" fill="none" stroke="{INK}" stroke-width="2"/>')
b.append(mono(64,760,"FOREGROUND — RIDGE, OUT OF FOCUS",13,PAPER))
b.append(mono(64,790,"FOREGROUND ≥ 18% OF FRAME",13,PAPER))
b.append(mono(64,880,"MONOLITH APPLIED IN-CAMERA AS FRAMING REFERENCE, REPLACED IN POST AT 0.5X OFFSET",13,MUT))
(OUT/"zdepth-framing.svg").write_text(svg(1600,900,"\n".join(b)))

# ---- 07.1 storyboard 1600x700 ----
b=[figlabel(64,52,"FIG 07.1 — INDEX GLIDE · STORYBOARD")]
b.append(f'<path d="M120 120 C 400 120, 520 180, 1480 180" fill="none" stroke="{SIGNAL}" stroke-width="2"/>')
b.append(mono(120,100,"CUBIC-BEZIER(.22, .61, .36, 1) — FRICTION, NOT SPRING",13,SIGNAL))
b.append(mono(1536,100,"MIN VELOCITY 4% · NEVER 0",13,INK,"end"))
positions=[40,95,155,200,230,245]
for i,pos in enumerate(positions):
    x=64+i*248
    b.append(f'<rect x="{x}" y="220" width="224" height="280" fill="#FBFAF6" stroke="{INK}" stroke-width="1"/>')
    b.append(f'<line x1="{x+24}" y1="360" x2="{x+200}" y2="360" stroke="{INK}" stroke-width="1"/>')
    tx=x+pos
    b.append(f'<rect x="{tx-2}" y="320" width="4" height="80" fill="{SIGNAL}"/>')
    b.append(mono(x+112,540,f"FRAME {i+1}",14,INK,"middle"))
    b.append(mono(x+112,566,f"X +{pos}",12,MUT,"middle"))
    if i==5:
        b.append(f'<rect x="{x+224}" y="220" width="8" height="280" fill="{SIGNAL}"/>')
        b.append(mono(x+224,200,"LOOP SEAM",12,SIGNAL,"middle"))
b.append(mono(64,640,"X-AXIS ONLY · 2.4 S PER SCREEN WIDTH · SEAMLESS LOOP, NO VISIBLE RESET",13,MUT))
b.append(mono(64,670,"TICK WEIGHT 2 PT, ALPINE RED, NO GLOW",13,MUT))
(OUT/"index-glide-storyboard.svg").write_text(svg(1600,700,"\n".join(b)))

# ---- 08.1 labels-exploded 1600x1100 ----
b=[figlabel(64,52,"FIG 08.1 — APPAREL & LABELING · EXPLODED VIEW")]
# (a) anodized black metal hangtag, top-left panel
b.append(mono(64,100,"(A) ANODIZED BLACK METAL HANGTAG — 68 × 22 MM",15,INK))
b.append(f'<rect x="64" y="120" width="680" height="180" fill="{INK}"/>')
b.append(monolith(120,180,14,60,PAPER))
b.append(f'<text x="150" y="222" font-family="{DISP}" font-size="34" letter-spacing="-1" font-weight="700" fill="{PAPER}">MONOLITHA®</text>')
b.append(f'<text x="120" y="270" font-family="{MONO}" font-size="14" letter-spacing="1.5" fill="{PAPER}">IMMOVABLE. 3-LAYER. TAPED SEAMS.</text>')
b.append(f'<circle cx="700" cy="210" r="10" fill="none" stroke="{PAPER}" stroke-width="2"/>')
b.append(mono(64,330,"LASER-ETCHED · WAXED CORD, BASALT · 3 MM EYELET · DEBURRED EDGES",13,MUT))
# (b) satin neck label, top-right panel
b.append(mono(816,100,"(B) SATIN NECK LABEL — 40 × 18 MM",15,INK))
b.append(f'<rect x="816" y="120" width="720" height="180" fill="{INK}"/>')
b.append(monolith(860,168,12,54,PAPER))
b.append(f'<text x="884" y="206" font-family="{DISP}" font-size="30" letter-spacing="-0.9" font-weight="700" fill="{PAPER}">MONOLITHA®</text>')
b.append(f'<text x="860" y="258" font-family="{MONO}" font-size="15" letter-spacing="1.5" fill="{PAPER}">YOU ARE NOW IMMOVABLE.</text>')
b.append(mono(816,330,"DAMASK 2/2 TWILL · ARCHIVAL PAPER THREAD · BAR-TACK, 6 STITCHES",13,MUT))
# (c) tagless heat-transfer, bottom-left panel
b.append(mono(64,420,"(C) TAGLESS HEAT-TRANSFER",15,INK))
b.append(f'<rect x="64" y="440" width="680" height="240" fill="#FBFAF6" stroke="{INK}" stroke-width="1"/>')
lines=["WASH COLD. DO NOT COMPROMISE THE SEAL.","IMMOVABLE AT 4,200 METRES.","3-LAYER ALPINE SHELL. TAPED SEAMS.","MADE FOR THE GLACIER, NOT THE LOBBY."]
for j,ln in enumerate(lines):
    b.append(f'<text x="84" y="{500+j*44}" font-family="{MONO}" font-size="16" letter-spacing="0.8" fill="{INK}">{esc(ln)}</text>')
b.append(mono(64,720,"6 PT MONO · +4% · 30 MM BELOW COLLAR SEAM · 4 LINES MAX.",13,MUT))
# (d) exterior hem tab, bottom-right panel
b.append(mono(816,420,"(D) EXTERIOR HEM TAB — 12 × 12 MM",15,INK))
b.append(f'<rect x="816" y="440" width="240" height="240" fill="{SIGNAL}"/>')
b.append(monolith(908,500,28,120,PAPER))
b.append(mono(816,720,"ALPINE RED GROUND · 6 MM PAPER MONOLITH",13,MUT))
b.append(mono(816,750,"BOTTOM LEFT HEM · 25 MM FROM SIDE SEAM",13,MUT))
b.append(f'<line x1="64" y1="800" x2="1536" y2="800" stroke="{INK}" stroke-width="1"/>')
b.append(mono(64,840,"STITCH: 12 PER INCH · FLATLOCK AT SEAMS · BARTACK INDICATED BY HAIRLINES",13,MUT))
b.append(mono(64,880,"QUALITY GATE: HANGTAG ETCHED CLEAN · LABEL CENTRED ±1 MM · HEM MONOLITH STRAIGHT, NOT SKEWED · NO THREAD TAIL",13,MUT))
b.append(mono(64,920,"CARE: WASH COLD · LINE DRY · NO SOFTENER",13,MUT))
b.append(mono(64,1040,"GARMENT — 3-LAYER ALPINE SHELL · FULLY TAPED SEAMS · 13 MM SEAM TAPE · MATTE BASALT HARDWARE",13,MUT))
(OUT/"labels-exploded.svg").write_text(svg(1600,1100,"\n".join(b)))

# ---- 09.1 cobrand-lockup 1600x700 ----
b=[figlabel(64,52,"FIG 09.1 — CO-BRAND LOCKUP")]
b.append(mono(64,120,"CORRECT — HORIZONTAL",14,INK))
b.append(monolith(64,154,16,72))
b.append(disp(96,222,"MONOLITHA",96).replace("<text ","<text textLength=\"530\" lengthAdjust=\"spacingAndGlyphs\" "))
b.append(f'<text x="640" y="180" font-family="{MONO}" font-size="28" fill="{INK}">®</text>')
b.append(f'<rect x="688" y="145" width="2" height="90" fill="{INK}"/>')
b.append(mono(689,270,"1 PT · 1 MONOLITH-HEIGHT",12,MUT,"middle"))
b.append(f'<rect x="738" y="160" width="70" height="70" fill="none" stroke="{INK}" stroke-width="2"/>')
b.append(disp(828,215,"PARTNER",64))
b.append(mono(64,320,"MONOLITHA AT 1.2X · PARTNER AT 1.0X · MONOLITHA FIRST, ALWAYS",13,MUT))
# stacked variant (allowed)
b.append(mono(64,380,"STACKED VARIANT — MONOLITHA TOP",14,INK))
b.append(monolith(64,406,11,48))
b.append(disp(88,446,"MONOLITHA",64))
b.append(f'<line x1="64" y1="480" x2="500" y2="480" stroke="{INK}" stroke-width="1"/>')
b.append(f'<rect x="64" y="510" width="48" height="48" fill="none" stroke="{INK}" stroke-width="2"/>')
b.append(disp(130,544,"PARTNER",48))
# equal sizing prohibited
b.append(mono(900,380,"EQUAL SIZING — PROHIBITED",14,SIGNAL))
b.append(monolith(900,406,11,48))
b.append(disp(924,446,"MONOLITHA",48))
b.append(f'<rect x="1300" y="410" width="40" height="40" fill="none" stroke="{INK}" stroke-width="2"/>')
b.append(disp(1350,444,"PARTNER",48))
b.append(f'<line x1="880" y1="400" x2="1536" y2="580" stroke="{SIGNAL}" stroke-width="4"/>')
b.append(mono(900,620,"PROHIBITED — EQUAL SIZING",14,SIGNAL))
b.append(mono(64,680,"MIN. WIDTH 120 PX DIGITAL / 40 MM PRINT · CLEAR SPACE 1 MONOLITH-HEIGHT AROUND COMPOSITE",13,MUT))
(OUT/"cobrand-lockup.svg").write_text(svg(1600,700,"\n".join(b)))

print("wrote", len(list(OUT.glob('*.svg'))), "svgs")
for p in sorted(OUT.glob('*.svg')):
    print(p.name, p.stat().st_size)
