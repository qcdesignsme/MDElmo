"""Generates source/page/stage.html: an original pen-and-ink drawing (SVG) of a state licensing
office. A clerk behind the counter hands a new license to a small-business owner, under an
"Occupational & Professional Licensing" sign, with a Maryland flag on an indoor pole. A crab and
an oriole make cameos. Run from the repo root:
    python3 source/animation/office.py && python3 source/page/build.py
Strokes with class "ink" are drawn in order by the hero script; "sk" is the faint sketch layer;
"glass" fills light up; "marble" fills (counter top, sign lettering) fade in."""
import random, math, os
random.seed(11)
G=312  # floor line
out=[]; sk=[]; group=None; groups={}
def f(v): return f"{v:.1f}".rstrip('0').rstrip('.')
def wob(x1,y1,x2,y2,j=0.7):
    mx,my=(x1+x2)/2+random.uniform(-j,j),(y1+y2)/2+random.uniform(-j,j)
    return f"M{f(x1)} {f(y1)}Q{f(mx)} {f(my)} {f(x2)} {f(y2)}"
def emit(s):
    (groups.setdefault(group,[]) if group else out).append(s)
def ink(d,cls='',w=1.0): emit(f'<path class="ink {cls}" data-w="{w}" d="{d}"/>')
def sketch(d): sk.append(f'<path class="sk" d="{d}"/>')
def rectd(x,y,w,h): return f"M{f(x)} {f(y)}H{f(x+w)}V{f(y+h)}H{f(x)}Z"
def circ(cx,cy,r): return f"M{f(cx-r)} {f(cy)}a{f(r)} {f(r)} 0 1 0 {f(2*r)} 0a{f(r)} {f(r)} 0 1 0 {f(-2*r)} 0"
def paint(d,c): emit(f'<path class="marble fill-{c}" d="{d}"/>')
def glass(x,y,w,h,i): emit(f'<rect class="glass" data-i="{i}" x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}"/>')

# ---- room: ceiling, floor, wainscot ----
ink(wob(6,8,654,8,1),'',1)
ink(wob(6,G,654,G,1.2),'',1.2); ink(wob(6,332,654,332,1.2),'',1)
ink(''.join(wob(x,G+3,x-6,329,.3) for x in range(40,650,64)),'',.4)
ink(wob(6,252,104,252,.6)+wob(160,252,176,252,.3)+wob(226,252,244,252,.3)+wob(556,252,654,252,.6),'',.8)
hatch=''.join(wob(x,256+random.uniform(0,3),x+random.uniform(-.6,.6),G-3,.3) for x in list(range(10,108,6))+list(range(170,182,6))+list(range(560,580,6))+list(range(600,652,6)))
ink(hatch,'h red',.25)
sketch(f"M6 {G}H654"); sketch("M6 8H654"); sketch("M6 252H654")

# ---- tall windows on the left wall ----
for i,x in enumerate((20,82)):
    glass(x+2,64,46,124,i)
    ink(rectd(x,62,50,128),'',1)
    ink(wob(x+25,62,x+25,190,.4)+wob(x,126,x+50,126,.4),'',.8)
    ink(wob(x-4,192,x+54,192,.4)+wob(x-2,196,x+52,196,.4),'',.6)
    sketch(rectd(x,62,50,128))

# ---- hanging sign; the oriole lands on its top edge ----
ink(wob(214,8,214,41,.3)+wob(406,8,406,41,.3),'',.6)
paint(rectd(190,41,240,34),'gold'); ink(rectd(190,41,240,34),'',1.1); ink(rectd(194,45,232,26),'red',.5)
sketch(rectd(190,41,240,34))
emit('<text class="marble txt-black" x="310" y="55.5" text-anchor="middle" font-size="8.5" font-weight="700" letter-spacing="1.6" font-family="DM Sans, Arial, sans-serif">OCCUPATIONAL &amp;</text>')
emit('<text class="marble txt-black" x="310" y="68" text-anchor="middle" font-size="11" font-weight="700" letter-spacing="1.4" font-family="DM Sans, Arial, sans-serif">PROFESSIONAL LICENSING</text>')

# ---- pendant lamps ----
for i,x in enumerate((150,480)):
    ink(wob(x,8,x,24,.2),'',.5)
    paint(f"M{x-13} 36Q{x} 18 {x+13} 36Z",'red'); ink(f"M{x-13} 36Q{x} 18 {x+13} 36Z",'',.9)
    emit(f'<ellipse class="glass" data-i="{2+i}" cx="{x}" cy="39" rx="5" ry="3.4"/>')
    ink(f"M{x-5} 39a5 3.4 0 1 0 10 0",'',.5)

# ---- wall clock and "now serving" board ----
paint(circ(530,60,14),'white'); ink(circ(530,60,14),'',1); ink(circ(530,60,16.5),'red',.6)
ink(f"M530 60V49M530 60L538 64",'',.8)
ink(''.join(wob(530+12*math.cos(a),60+12*math.sin(a),530+14*math.cos(a),60+14*math.sin(a),.1) for a in [k*math.pi/6 for k in range(12)]),'',.3)
paint(rectd(456,96,92,28),'black'); ink(rectd(456,96,92,28),'',1); sketch(rectd(456,96,92,28))
emit('<text class="marble" x="502" y="108" text-anchor="middle" font-size="7" font-weight="700" letter-spacing="1.2" font-family="DM Sans, Arial, sans-serif">NOW SERVING</text>')
emit('<text class="glasstxt" x="502" y="120" text-anchor="middle" font-size="10" font-weight="700" letter-spacing="1.5" font-family="DM Sans, Arial, sans-serif">A42</text>')

# ---- the clerk, behind the counter (drawn before the counter so the counter covers the waist) ----
cx=400
ink(circ(cx,138,15),'',1)
paint(f"M385 136Q384 120 {cx} 119Q416 120 415 136Q409 126 397 128Q390 131 385 136Z",'black'); ink(f"M385 136Q384 120 {cx} 119Q416 120 415 136Q409 126 397 128Q390 131 385 136",'',1)
ink(rectd(390.5,132.5,7.5,5.5)+rectd(402,132.5,7.5,5.5)+"M398 135H402",'',.6)
ink("M394 146Q400 150.5 406 146",'',.7)
ink("M396 153V159M404 153V159",'',.7)
paint("M379 171Q381 160 400 159Q419 160 421 171L425 222H375Z",'red'); ink("M379 171Q381 160 400 159Q419 160 421 171L425 222H375Z",'',1)
paint("M392 160L400 176L408 160Z",'white'); ink("M392 160L400 176L408 160",'',.7)
ink("M393 162L400 189L407 162",'',.6); paint(rectd(396,189,8,10),'white'); ink(rectd(396,189,8,10),'',.5)
ink("M421 172Q431 200 425 218",'',.9)
ink("M380 171Q352 186 322 206",'',.9); ink(circ(318.5,207.5,3.5),'',.5)
sketch(rectd(375,119,50,103))

# ---- counter ----
paint(rectd(244,214,312,8),'red'); ink(rectd(244,214,312,8),'',.8)
ink(rectd(250,222,298,90),'',1.2)
for x in range(262,540,58): paint(rectd(x,236,46,64),'gold'); ink(rectd(x,236,46,64),'',.6)
ink(''.join(wob(x+6,242+random.uniform(0,2),x+40,242+random.uniform(0,2),.3)+wob(x+6,294,x+40,294,.3) for x in range(262,540,58)),'h',.25)
sketch(rectd(244,214,312,98))
# monitor (back side), pen cup and desk bell on the counter
paint(rectd(452,176,54,38),'black'); ink(rectd(452,176,54,38)+"M479 214V208M470 214H488",'',.8)
paint("M282 214Q290 200 298 214Z",'gold'); ink("M282 214Q290 200 298 214M290 200V197",'',.7)
ink(rectd(520,200,12,14)+"M523 200L520 190M528 200L531 188",'',.5)

# ---- the applicant, a small-business owner in an apron (own group so she can do a happy bounce) ----
group='applicant'
ink(circ(200,132,15),'',1)
paint("M186 129Q187 114 200 113Q214 114 215 129Q206 120 194 122Q189 124 186 129Z",'black'); ink("M186 129Q187 114 200 113Q214 114 215 129Q206 120 194 122Q189 124 186 129",'',1)
ink("M213 121Q229 127 223 147",'',.8)
ink("M195 131v1.6M205 131v1.6",'',.6)
ink("M195.5 139Q200.5 143.5 205.5 139",'',.7)
ink("M196 147V153M204 147V153",'',.7)
ink("M183 161Q185 153 200 152Q215 153 217 161L221 234H179Z",'',1)
paint("M188 176H212L215 232H185Z",'gold'); ink("M188 176H212L215 232H185ZM190 176L194 154M210 176L206 154"+rectd(194,198,12,10),'',.7)
ink("M184 163Q175 192 179 222",'',.9); ink(circ(179,225,3),'',.5)
ink("M216 163Q234 182 244 200",'',.9); ink(circ(246,203,3.5),'',.5)
ink("M184 234L184 304H198L200 246L202 304H216L216 234",'',1)
ink("M180 304H199V310H178ZM201 304H220L222 310H201Z",'',.7)
group=None
sketch(rectd(178,113,46,197))

# ---- queue stanchions and rope ----
for x in (112,152):
    ink(f"M{x} 266V308"+circ(x,263,3)+f"M{x-8} 311Q{x} 305 {x+8} 311",'',.8)
ink("M115 268Q132 284 149 268",'red thick',.6)

# ---- Maryland flag on an indoor pole at the right ----
FX,FY,FW,FH=588,146,66,44
ink(f"M{FX} {G-2}V{FY-6}",'',1.4); ink(f"M{FX-3} {FY-6}a3 3 0 1 1 6 0a3 3 0 1 1 -6 0",'',.4)
ink(f"M{FX-10} {G}L{FX} {G-12}L{FX+10} {G}",'',.8)
sketch(f"M{FX} {G}V{FY-6}"); sketch(rectd(FX,FY,FW,FH))

def mdflag():
    """State flag of Maryland: Calvert (gold/black paly with a counterchanged bend) and
    Crossland (red/white quarterly with a counterchanged bottony cross) quarters."""
    GOLD,BLK,RED,WHT='#EAAA00','#1B1B1B','#C8102E','#FFFFFF'
    w,h=FW/2,FH/2; s=['<defs>']
    s.append(f'<clipPath id="mdBend"><path d="M0 0L{w*.22} 0L{w} {h*.78}L{w} {h}L{w*.78} {h}L0 {h*.22}Z"/></clipPath>')
    s.append(f'<clipPath id="mdCross"><path d="M{w/2-1.6} 0h3.2v{h/2-1.6}h{w/2-1.6+1.6}v3.2h-{w/2-1.6+1.6}v{h/2-1.6}h-3.2v-{h/2-1.6}h-{w/2-1.6}v-3.2h{w/2-1.6}z"/></clipPath>')
    def pales(a,b): return ''.join(f'<rect x="{i*w/6:.2f}" y="0" width="{w/6+.05:.2f}" height="{h}" fill="{a if i%2==0 else b}"/>' for i in range(6))
    s.append(f'<g id="mdCalvert">{pales(GOLD,BLK)}<g clip-path="url(#mdBend)">{pales(BLK,GOLD)}</g></g>')
    def quarters(a,b): return f'<rect width="{w/2}" height="{h/2}" fill="{a}"/><rect x="{w/2}" width="{w/2}" height="{h/2}" fill="{b}"/><rect y="{h/2}" width="{w/2}" height="{h/2}" fill="{b}"/><rect x="{w/2}" y="{h/2}" width="{w/2}" height="{h/2}" fill="{a}"/>'
    bot=''.join(f'<circle cx="{x}" cy="{y}" r="1.5"/>' for x,y in [(w/2-1.8,1.2),(w/2+1.8,1.2),(w/2-1.8,h-1.2),(w/2+1.8,h-1.2),(1.2,h/2-1.8),(1.2,h/2+1.8),(w-1.2,h/2-1.8),(w-1.2,h/2+1.8)])
    s.append(f'<clipPath id="mdBot">{bot}</clipPath>')
    s.append(f'<g id="mdCrossland">{quarters(WHT,RED)}<g clip-path="url(#mdCross)">{quarters(RED,WHT)}</g><g clip-path="url(#mdBot)">{quarters(RED,WHT)}</g></g>')
    s.append(f'<g id="mdFlag"><use href="#mdCalvert"/><use href="#mdCrossland" x="{w}"/><use href="#mdCrossland" y="{h}"/><use href="#mdCalvert" x="{w}" y="{h}"/><rect width="{FW}" height="{FH}" fill="none" stroke="#fff" stroke-width=".8"/></g>')
    N=15; s.append(''.join(f'<clipPath id="mdS{i}"><rect x="{i*FW/N-.3:.2f}" y="-2" width="{FW/N+.6:.2f}" height="{FH+4}"/></clipPath>' for i in range(N)))
    s.append('</defs>')
    sl=''.join(f'<g class="fslice" data-i="{i}" data-n="{N}"><use href="#mdFlag" clip-path="url(#mdS{i})"/></g>' for i in range(N))
    return ''.join(s)+f'<g id="ldrFlag" transform="translate({FX},{FY}) scale(0,1)">{sl}</g>'

card=f'''<!-- the new license: slides from the clerk's hand to the applicant's, then gets a check mark -->
  <g id="ldrCard" opacity="0" transform="translate(318,203)"><g id="ldrCardBody">
    <rect x="-13" y="-9" width="26" height="18" rx="1.5" fill="#fff" stroke="#212227" stroke-width=".6"/>
    <rect x="-13" y="-9" width="26" height="4.5" rx="1.5" fill="#EAAA00"/>
    <rect x="-10" y="-1.5" width="7" height="8" fill="#C8102E" opacity=".85"/>
    <path d="M-1 -1H9M-1 2H7M-1 5H9" stroke="#71767A" stroke-width=".9"/>
  </g><g id="ldrStamp" transform="scale(0)"><circle cx="11" cy="7" r="5.2" fill="#008817" stroke="#fff" stroke-width=".8"/><path d="M8.6 7.1l1.7 1.7 3.2-3.4" fill="none" stroke="#fff" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/></g></g>'''

art=f'''<svg viewBox="0 0 660 340" focusable="false">
  {mdflag()}
  <g class="sketch" id="ldrSketch">{''.join(sk)}</g>
  <g id="ldrInk">{''.join(out)}<g id="ldrApplicant">{''.join(groups['applicant'])}</g></g>
  {card}
  <!-- blue crab, steamed -->
  <g id="ldrCrab" transform="translate(260,0)"><g id="ldrCrabBody"><g transform="translate(468 323) scale(1.2) translate(-468 -323)">
    <path d="M454 324l-7 4M455 327l-7 5M457 329l-5 6M482 324l7 4M481 327l7 5M479 329l5 6" stroke="#D54309" stroke-width="2" stroke-linecap="round"/>
    <ellipse cx="468" cy="323" rx="14" ry="7.5" fill="#D54309" stroke="#fff" stroke-width="1"/>
    <path d="M463 317v-4M473 317v-4" stroke="#fff" stroke-width="1.2"/><circle cx="463" cy="312" r="1.6" fill="#1B1B1B" stroke="#fff" stroke-width=".7"/><circle cx="473" cy="312" r="1.6" fill="#1B1B1B" stroke="#fff" stroke-width=".7"/>
    <g id="ldrClawL"><path d="M456 320l-8-7" stroke="#D54309" stroke-width="2.4" stroke-linecap="round"/><path d="M448 313c-5-1-6-6-2-8l2 4 2-4c3 3 2 7-2 8z" fill="#D54309" stroke="#fff" stroke-width=".7"/></g>
    <g id="ldrClawR"><path d="M480 320l8-7" stroke="#D54309" stroke-width="2.4" stroke-linecap="round"/><path d="M488 313c5-1 6-6 2-8l-2 4-2-4c-3 3-2 7 2 8z" fill="#D54309" stroke="#fff" stroke-width=".7"/></g>
  </g></g></g>
  <!-- Baltimore oriole, lands on top of the sign -->
  <g id="ldrOriole" transform="translate(340,-80)"><g id="ldrOrioleBody"><g transform="translate(300 40) scale(1.6) translate(-300 -40)">
    <path d="M292 30l-9 5 3-6z" fill="#1B1B1B" stroke="#fff" stroke-width=".7"/>
    <ellipse cx="300" cy="30" rx="9" ry="6" fill="#FF8A1C" stroke="#fff" stroke-width=".8"/>
    <circle cx="308" cy="24" r="4.6" fill="#1B1B1B" stroke="#fff" stroke-width=".8"/>
    <path d="M312 23l5 1.5-5 1.5z" fill="#A9AEB1"/>
    <circle cx="309.5" cy="23" r=".9" fill="#fff"/>
    <path d="M298 36v4M302 36v4" stroke="#fff" stroke-width="1"/>
    <path id="ldrWing" d="M297 28c-6-2-10 1-11 4 5 1 10 0 12-2z" fill="#1B1B1B" stroke="#fff" stroke-width=".8"/>
  </g></g>
  <text id="ldrNote" x="330" y="22" fill="#FFBE2E" font-size="13" opacity="0">♪</text></g>
</svg>'''
here=os.path.dirname(os.path.abspath(__file__))
open(os.path.join(here,'..','page','stage.html'),'w').write(art)
print(len(out)+len(groups['applicant']),'ink paths,',len(art)//1024,'KB')
