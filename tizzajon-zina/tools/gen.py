#!/usr/bin/env python3
"""Generates index.html and compositions/*.html for «Тиззажон: зинадан тушиш».

Characters (Тиззажон, Ғайрат ака) are shared SVG snippets, prefixed per scene so
ids stay unique. Timing comes from timing.json (voice placement + caption groups).
Run from the project folder:  python3 tools/gen.py
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = json.load(open(os.path.join(ROOT, "timing.json")))
VO = {v["i"]: v for v in T["vo"]}
TOTAL = 49.5

INK = "#3b2418"
SKIN = "#F7C9A4"

# ---------------------------------------------------------------- characters
def tizzajon(p, muscles=False, cart=False, mus_hidden=False):
    """Тиззажон — a cartoon knee. viewBox includes room above for the thigh muscles."""
    mus = ""
    hid = ' style="opacity:0"' if mus_hidden else ""
    if muscles:
        mus = f"""
    <g id="{p}-musL" class="mus"{hid}>
      <path d="M202 70 L112 78 C92 0 78 -110 72 -225 L202 -225 Z" fill="#E8676B" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>
      <path d="M100 -170 C112 -100 122 -30 140 60 M140 -200 C146 -120 152 -40 166 60" stroke="#B9424A" stroke-width="5" fill="none" stroke-linecap="round"/>
    </g>
    <g id="{p}-musR" class="mus"{hid}>
      <path d="M198 70 L288 78 C308 0 322 -110 328 -225 L198 -225 Z" fill="#E8676B" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>
      <path d="M300 -170 C288 -100 278 -30 260 60 M260 -200 C254 -120 248 -40 234 60" stroke="#B9424A" stroke-width="5" fill="none" stroke-linecap="round"/>
    </g>"""
    cartilage = ""
    if cart:
        cartilage = f"""
    <g id="{p}-cart"><ellipse cx="200" cy="352" rx="128" ry="28" fill="#7EC8F0" stroke="{INK}" stroke-width="7"/>
      <ellipse cx="170" cy="345" rx="40" ry="7" fill="#C9ECFF"/></g>"""
    return f"""
<svg id="{p}-svg" viewBox="0 -230 400 680" width="100%" height="100%" overflow="visible">
  <defs>
    <radialGradient id="{p}-hotg"><stop offset="0" stop-color="#ff2d2d" stop-opacity=".95"/><stop offset="1" stop-color="#ff2d2d" stop-opacity="0"/></radialGradient>
  </defs>
  <ellipse id="{p}-shadow" cx="200" cy="438" rx="125" ry="14" fill="rgba(0,0,0,.13)"/>
  <g id="{p}-legs" stroke="{INK}" stroke-width="8" stroke-linejoin="round">
    <path d="M150 330 L148 405 Q148 420 165 420 L185 420 L188 330 Z" fill="{SKIN}"/>
    <path d="M250 330 L252 405 Q252 420 235 420 L215 420 L212 330 Z" fill="{SKIN}"/>
    <ellipse cx="160" cy="424" rx="34" ry="14" fill="#2f6fd6"/>
    <ellipse cx="240" cy="424" rx="34" ry="14" fill="#2f6fd6"/>
  </g>{cartilage}
  <g id="{p}-armL"><path d="M88 215 Q55 245 42 290" stroke="{INK}" stroke-width="22" fill="none" stroke-linecap="round"/>
    <path d="M88 215 Q55 245 42 290" stroke="{SKIN}" stroke-width="10" fill="none" stroke-linecap="round"/>
    <circle cx="40" cy="296" r="19" fill="{SKIN}" stroke="{INK}" stroke-width="7"/></g>
  <g id="{p}-armR"><path d="M312 215 Q345 245 358 290" stroke="{INK}" stroke-width="22" fill="none" stroke-linecap="round"/>
    <path d="M312 215 Q345 245 358 290" stroke="{SKIN}" stroke-width="10" fill="none" stroke-linecap="round"/>
    <circle cx="360" cy="296" r="19" fill="{SKIN}" stroke="{INK}" stroke-width="7"/></g>{mus}
  <g id="{p}-body">
    <path d="M200 40 C300 40 340 120 335 210 C330 300 290 348 200 348 C110 348 70 300 65 210 C60 120 100 40 200 40Z" fill="{SKIN}" stroke="{INK}" stroke-width="9"/>
    <ellipse cx="200" cy="108" rx="66" ry="42" fill="#FFE6D0"/>
    <path d="M150 96 Q200 70 250 96" stroke="#E9A982" stroke-width="6" fill="none" stroke-linecap="round"/>
    <circle id="{p}-hot" cx="200" cy="170" r="95" fill="url(#{p}-hotg)" opacity="0"/>
    <g id="{p}-crack" fill="none" stroke="#8a2b1f" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" opacity="0">
      <path d="M118 120 L140 150 L128 172 L152 196"/><path d="M286 110 L262 140 L278 160 L256 186"/><path d="M200 300 L190 322 L206 338"/>
    </g>
    <ellipse cx="122" cy="252" rx="22" ry="13" fill="#F59C9C" opacity=".75"/>
    <ellipse cx="278" cy="252" rx="22" ry="13" fill="#F59C9C" opacity=".75"/>
    <g id="{p}-eyes">
      <ellipse cx="160" cy="205" rx="30" ry="36" fill="#fff" stroke="{INK}" stroke-width="6"/>
      <ellipse cx="240" cy="205" rx="30" ry="36" fill="#fff" stroke="{INK}" stroke-width="6"/>
      <g id="{p}-pupils"><circle cx="164" cy="212" r="14" fill="{INK}"/><circle cx="244" cy="212" r="14" fill="{INK}"/>
        <circle cx="169" cy="206" r="5" fill="#fff"/><circle cx="249" cy="206" r="5" fill="#fff"/></g>
    </g>
    <g id="{p}-browN" stroke="{INK}" stroke-width="7" fill="none" stroke-linecap="round"><path d="M135 158 Q160 146 185 156"/><path d="M215 156 Q240 146 265 158"/></g>
    <g id="{p}-browW" stroke="{INK}" stroke-width="7" fill="none" stroke-linecap="round" opacity="0"><path d="M135 150 Q160 160 185 170"/><path d="M215 170 Q240 160 265 150"/></g>
    <path id="{p}-mSmile" d="M168 262 Q200 292 232 262" stroke="{INK}" stroke-width="8" fill="none" stroke-linecap="round"/>
    <path id="{p}-mGrin" d="M160 256 Q200 316 240 256 Z" fill="#7a2e2e" stroke="{INK}" stroke-width="7" stroke-linejoin="round" opacity="0"/>
    <path id="{p}-mPain" d="M162 284 Q200 250 238 284 L230 292 Q200 270 170 292 Z" fill="#7a2e2e" stroke="{INK}" stroke-width="7" stroke-linejoin="round" opacity="0"/>
    <ellipse id="{p}-mO" cx="200" cy="274" rx="17" ry="21" fill="#7a2e2e" stroke="{INK}" stroke-width="6" opacity="0"/>
    <path id="{p}-sweat" d="M318 150 Q332 175 318 186 Q304 175 318 150Z" fill="#7EC8F0" stroke="{INK}" stroke-width="4" opacity="0"/>
  </g>
</svg>"""


def gayrat(p):
    """Ғайрат ака — chubby man in a doppi. Feet at bottom centre of the viewBox."""
    return f"""
<svg id="{p}-svg" viewBox="0 0 300 470" width="100%" height="100%" overflow="visible">
  <defs><radialGradient id="{p}-kg"><stop offset="0" stop-color="#ff2d2d" stop-opacity=".95"/><stop offset="1" stop-color="#ff2d2d" stop-opacity="0"/></radialGradient></defs>
  <g id="{p}-legL" stroke="{INK}" stroke-width="7" stroke-linejoin="round">
    <path d="M95 320 L92 440 L132 440 L140 320 Z" fill="#4b5563"/><ellipse cx="108" cy="448" rx="34" ry="14" fill="#1f2937"/></g>
  <g id="{p}-legR" stroke="{INK}" stroke-width="7" stroke-linejoin="round">
    <path d="M160 320 L168 440 L208 440 L205 320 Z" fill="#4b5563"/><ellipse cx="194" cy="448" rx="34" ry="14" fill="#1f2937"/></g>
  <circle id="{p}-kglow" cx="186" cy="385" r="46" fill="url(#{p}-kg)" opacity="0"/>
  <g id="{p}-armL"><path d="M62 215 Q35 260 40 300" stroke="{INK}" stroke-width="30" fill="none" stroke-linecap="round"/>
    <path d="M62 215 Q35 260 40 300" stroke="#2f6fd6" stroke-width="17" fill="none" stroke-linecap="round"/>
    <circle cx="41" cy="308" r="17" fill="#F2C29B" stroke="{INK}" stroke-width="6"/></g>
  <g id="{p}-armR"><path d="M238 215 Q265 260 260 300" stroke="{INK}" stroke-width="30" fill="none" stroke-linecap="round"/>
    <path d="M238 215 Q265 260 260 300" stroke="#2f6fd6" stroke-width="17" fill="none" stroke-linecap="round"/>
    <circle cx="259" cy="308" r="17" fill="#F2C29B" stroke="{INK}" stroke-width="6"/></g>
  <ellipse cx="150" cy="255" rx="104" ry="98" fill="#2f6fd6" stroke="{INK}" stroke-width="8"/>
  <path d="M60 300 Q150 330 240 300" stroke="#1d4fa3" stroke-width="10" fill="none"/>
  <circle cx="150" cy="215" r="5" fill="#fff"/><circle cx="150" cy="250" r="5" fill="#fff"/>
  <g id="{p}-head">
    <circle cx="150" cy="112" r="62" fill="#F2C29B" stroke="{INK}" stroke-width="8"/>
    <path d="M96 82 L104 36 L196 36 L204 82 Q150 70 96 82Z" fill="#1b1b1b" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>
    <g fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round">
      <path d="M118 66 Q112 52 122 44"/><path d="M150 64 Q144 50 154 42"/><path d="M182 66 Q176 52 186 44"/></g>
    <ellipse cx="112" cy="126" rx="13" ry="8" fill="#F59C9C" opacity=".8"/><ellipse cx="188" cy="126" rx="13" ry="8" fill="#F59C9C" opacity=".8"/>
    <g id="{p}-browN" stroke="{INK}" stroke-width="6" stroke-linecap="round"><path d="M115 92 L138 90"/><path d="M162 90 L185 92"/></g>
    <g id="{p}-browW" stroke="{INK}" stroke-width="6" stroke-linecap="round" opacity="0"><path d="M115 88 L138 98"/><path d="M162 98 L185 88"/></g>
    <circle cx="128" cy="108" r="7" fill="{INK}"/><circle cx="172" cy="108" r="7" fill="{INK}"/>
    <path d="M150 112 Q144 128 152 132" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M112 142 Q130 128 150 140 Q170 128 188 142 Q170 150 150 146 Q130 150 112 142Z" fill="#1b1b1b"/>
    <path id="{p}-mN" d="M135 156 Q150 166 165 156" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <ellipse id="{p}-mPain" cx="150" cy="160" rx="16" ry="11" fill="#7a2e2e" stroke="{INK}" stroke-width="5" opacity="0"/>
  </g>
</svg>"""


def blink(tl_var, sel, times):
    return "".join(
        f'{tl_var}.to("{sel}",{{scaleY:.1,transformOrigin:"50% 55%",duration:.06,yoyo:true,repeat:1}},{t});'
        for t in times)


# ---------------------------------------------------------------- scenes
COMMON_CSS = """
#root{position:absolute;inset:0;overflow:hidden;font-family:"Montserrat",sans-serif;}
.bg{position:absolute;inset:0;background:linear-gradient(180deg,#DFF1FF 0%,#FFF6E5 62%,#FFE9C7 100%);}
.tag{position:absolute;left:0;right:0;text-align:center;font-weight:900;color:#16325c;}
.pill{display:inline-block;padding:18px 40px;border-radius:999px;font-weight:900;font-size:62px;border:6px solid #3b2418;box-shadow:0 10px 0 #3b2418;}
.char{position:absolute;}
.burst{position:absolute;z-index:5;font-weight:900;color:#fff;-webkit-text-stroke:3px #3b2418;}
"""


def scene(sid, dur, css, body, js):
    return f"""<template>
  <style>
{COMMON_CSS.replace('#root', '#root')}
{css}
  </style>
  <div id="root" data-composition-id="{sid}" data-width="1080" data-height="1920">
    <div class="bg"></div>
{body}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{js}
    window.__timelines["{sid}"] = tl;
  </script>
</template>
"""


def stairs_svg():
    # 4 steps descending to the right; step k top at y=900+85k, x from 40+240k
    pts = ["40,900"]
    for k in range(4):
        x0, y = 40 + 240 * k, 900 + 85 * k
        pts += [f"{x0+240},{y}", f"{x0+240},{y+85}"]
    pts += ["1080,1240", "1080,1920", "0,1920", "0,900"]
    edges = "".join(
        f'<line x1="{40+240*k}" y1="{900+85*k}" x2="{280+240*k}" y2="{900+85*k}" stroke="#f3e2c6" stroke-width="10"/>'
        for k in range(4))
    return f"""<svg class="stairs" viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0">
  <polygon points="{' '.join(pts)}" fill="#C98F5B" stroke="#3b2418" stroke-width="9" stroke-linejoin="round"/>{edges}
</svg>"""


scenes = {}

# --- sc1: hook — Ғайрат ака goes down the stairs, knee hurts on each landing
g = "s1g"
# feet centre at x=160+240k, y=760+120k ; char box 300x470 scaled 0.95 -> 285x447
def gpos(k):
    return 160 + 240 * k - 172, 900 + 85 * k - 540
x0, y0 = gpos(0)
moves = ""
for n, (k, t) in enumerate([(1, 0.55), (2, 1.65), (3, 2.75)]):
    dx, dy = 240 * k, 85 * k
    moves += f"""
    tl.to("#s1-man",{{x:{dx-120},y:{dy-130},duration:.22,ease:"power1.out"}},{t});
    tl.to("#s1-man",{{x:{dx},y:{dy},duration:.2,ease:"power2.in"}},{t+.22});
    tl.to("#s1-squash",{{scaleY:.86,scaleX:1.08,duration:.05,transformOrigin:"50% 100%"}},{t+.42});tl.to("#s1-squash",{{scaleY:1,scaleX:1,duration:.32,ease:"back.out(3)"}},{t+.47});
    tl.set("#{g}-kglow",{{opacity:.95,scale:.6,transformOrigin:"50% 50%"}},{t+.42});tl.to("#{g}-kglow",{{opacity:0,scale:1.25,duration:.7,ease:"power2.out"}},{t+.43});"""
scenes["sc1"] = scene("sc1", 4.6, """
#s1-hook{top:280px;left:300px;right:130px;text-align:right;font-size:76px;line-height:1.05;}
#s1-hook .red{color:#d92d20;}
#s1-man{left:%dpx;top:%dpx;width:345px;height:540px;}
#s1-squash{width:100%%;height:100%%;}
#s1-oy1,#s1-oy2{font-size:92px;color:#d92d20;-webkit-text-stroke:0;font-weight:900;}
#s1-oy1{left:300px;top:600px;}#s1-oy2{left:470px;top:620px;}
""" % (x0, y0), f"""
    {stairs_svg()}
    <div id="s1-hook" class="tag clip" data-start="0" data-duration="4.6">Нега <span class="red">тушаётганда</span><br>оғрийди?</div>
    <div id="s1-man" class="char"><div id="s1-squash">{gayrat(g)}</div></div>
    <div id="s1-oy1" class="burst clip" data-start="1.95" data-duration="1.0">Ой!</div>
    <div id="s1-oy2" class="burst clip" data-start="3.05" data-duration="1.5">Вой!</div>
""", f"""
    tl.fromTo("#s1-hook",{{scale:1}},{{scale:1.04,duration:.6,yoyo:true,repeat:5,ease:"sine.inOut"}},0);
    {moves}
    tl.set("#{g}-mN",{{opacity:0}},1.1);tl.set("#{g}-mPain",{{opacity:1}},1.1);
    tl.set("#{g}-browN",{{opacity:0}},1.1);tl.set("#{g}-browW",{{opacity:1}},1.1);
    tl.fromTo("#s1-oy1",{{scale:.3,rotation:-12}},{{scale:1,rotation:-6,duration:.3,ease:"back.out(3)"}},1.95);
    tl.fromTo("#s1-oy2",{{scale:.3,rotation:10}},{{scale:1,rotation:6,duration:.3,ease:"back.out(3)"}},3.05);
    tl.fromTo("#{g}-head",{{rotation:0}},{{rotation:-6,duration:.25,yoyo:true,repeat:3,transformOrigin:"50% 90%"}},3.2);
""")

# --- sc2: Тиззажон — many feel it, few know why
p = "s2t"
scenes["sc2"] = scene("sc2", 3.35, """
#s2-tz{left:300px;top:330px;width:480px;height:816px;}
.q{position:absolute;font-size:150px;font-weight:900;color:#2f6fd6;-webkit-text-stroke:5px #3b2418;}
#s2-q1{left:120px;top:420px;}#s2-q2{left:860px;top:380px;}#s2-q3{left:480px;top:230px;}
""", f"""
    <div id="s2-tz" class="char">{tizzajon(p)}</div>
    <div id="s2-q1" class="q clip" data-start="0.5" data-duration="2.85">?</div>
    <div id="s2-q2" class="q clip" data-start="1.0" data-duration="2.35">?</div>
    <div id="s2-q3" class="q clip" data-start="1.6" data-duration="1.75">?</div>
""", f"""
    tl.fromTo("#s2-tz",{{y:60,scale:.9}},{{y:0,scale:1,duration:.45,ease:"back.out(2)"}},0);
    tl.set("#{p}-browN",{{opacity:0}},0);tl.set("#{p}-browW",{{opacity:1}},0);
    tl.set("#{p}-mSmile",{{opacity:0}},0);tl.set("#{p}-mO",{{opacity:1}},0);
    tl.fromTo("#{p}-pupils",{{x:0}},{{x:-10,duration:.4,ease:"sine.inOut"}},0.6);
    tl.to("#{p}-pupils",{{x:10,duration:.5,ease:"sine.inOut"}},1.4);
    tl.fromTo("#{p}-armR",{{rotation:0}},{{rotation:-110,svgOrigin:"312 215",duration:.4,ease:"back.out(2)"}},0.9);
    tl.to("#{p}-armR",{{rotation:-95,duration:.18,yoyo:true,repeat:5,svgOrigin:"312 215"}},1.3);
    tl.fromTo(".q",{{scale:0,rotation:-20}},{{scale:1,rotation:0,duration:.35,ease:"back.out(3)",stagger:.5}},0.5);
    {blink("tl", f"#{p}-eyes", [2.6])}
""")

# --- sc3: load ×several; hidden disease; thigh muscles hold the knee
p = "s3t"
scenes["sc3"] = scene("sc3", 13.0, """
#s3-tz{left:300px;top:330px;width:480px;height:816px;}
.wt{position:absolute;left:400px;width:280px;height:110px;}
.wt .box{position:absolute;inset:0;background:#4b5563;border:8px solid #3b2418;border-radius:28px 28px 18px 18px;color:#fff;font-weight:900;font-size:44px;display:flex;align-items:center;justify-content:center;}
.wt .hd{position:absolute;left:95px;top:-34px;width:90px;height:44px;border:14px solid #3b2418;border-bottom:none;border-radius:60px 60px 0 0;}
#s3-w1{top:552px;}#s3-w2{top:442px;}#s3-w3{top:332px;}
#s3-lab1{top:186px;}#s3-lab2{top:220px;}#s3-lab3{top:220px;}
#s3-lab1 .pill{background:#FFD24A;font-size:58px;}
#s3-lab2 .pill{background:#c62a1d;color:#fff;}
#s3-lab3 .pill{background:#5BC26A;color:#fff;}
""", f"""
    <div id="s3-tz" class="char">{tizzajon(p, muscles=True, mus_hidden=True)}</div>
    <div id="s3-w1" class="wt clip" data-start="0.5" data-duration="4.7"><div class="hd"></div><div class="box">Вазн</div></div>
    <div id="s3-w2" class="wt clip" data-start="2.3" data-duration="2.9"><div class="hd"></div><div class="box">Вазн</div></div>
    <div id="s3-w3" class="wt clip" data-start="3.1" data-duration="2.1"><div class="hd"></div><div class="box">Вазн</div></div>
    <div id="s3-lab1" class="tag clip" data-start="2.0" data-duration="3.2"><span class="pill">Бир неча баробар!</span></div>
    <div id="s3-lab2" class="tag clip" data-start="5.6" data-duration="4.3"><span class="pill">Яширин касаллик</span></div>
    <div id="s3-lab3" class="tag clip" data-start="10.1" data-duration="2.9"><span class="pill">Сон мушаклари</span></div>
""", f"""
    // A: weights land one by one, the knee squashes more each time
    tl.fromTo("#s3-w1 .box,#s3-w1 .hd",{{y:-700}},{{y:0,duration:.35,ease:"power3.in"}},0.5);
    tl.fromTo("#s3-w2 .box,#s3-w2 .hd",{{y:-700}},{{y:0,duration:.3,ease:"power3.in"}},2.3);
    tl.fromTo("#s3-w3 .box,#s3-w3 .hd",{{y:-700}},{{y:0,duration:.3,ease:"power3.in"}},3.1);
    tl.fromTo("#{p}-svg",{{scaleY:1,scaleX:1}},{{scaleY:.9,scaleX:1.06,transformOrigin:"50% 92%",duration:.2,ease:"power2.out"}},0.85);
    tl.to("#{p}-svg",{{scaleY:.83,scaleX:1.1,duration:.2,ease:"power2.out"}},2.6);
    tl.to("#{p}-svg",{{scaleY:.76,scaleX:1.14,duration:.2,ease:"power2.out"}},3.4);
    tl.set("#{p}-mSmile",{{opacity:0}},0.85);tl.set("#{p}-mO",{{opacity:1}},0.85);
    tl.set("#{p}-browN",{{opacity:0}},0.85);tl.set("#{p}-browW",{{opacity:1}},0.85);
    tl.set("#{p}-mO",{{opacity:0}},2.6);tl.set("#{p}-mPain",{{opacity:1}},2.6);
    tl.fromTo("#{p}-sweat",{{opacity:0,y:0}},{{opacity:1,y:30,duration:.8,repeat:2,ease:"power1.in"}},2.7);
    tl.fromTo("#s3-lab1",{{scale:.4}},{{scale:1,duration:.35,ease:"back.out(3)"}},2.0);
    // weights lift off, knee recovers shape
    tl.to("#s3-w1 .box,#s3-w1 .hd,#s3-w2 .box,#s3-w2 .hd,#s3-w3 .box,#s3-w3 .hd",{{y:-900,duration:.4,ease:"power2.in"}},4.75);
    tl.to("#{p}-svg",{{scaleY:1,scaleX:1,duration:.5,ease:"elastic.out(1,.5)"}},5.0);
    // B: hidden disease — cracks and a hot spot, the knee trembles
    tl.fromTo("#{p}-crack",{{opacity:0}},{{opacity:1,duration:.3}},5.7);
    tl.fromTo("#{p}-hot",{{opacity:0,scale:.7}},{{opacity:.85,scale:1.1,duration:.5,yoyo:true,repeat:5,svgOrigin:"200 170",ease:"sine.inOut"}},5.8);
    tl.fromTo("#s3-tz",{{x:0}},{{x:8,duration:.05,yoyo:true,repeat:39,ease:"none"}},7.4);
    tl.fromTo("#s3-lab2",{{scale:.4}},{{scale:1,duration:.35,ease:"back.out(3)"}},5.6);
    // C: thigh muscles come down and hold the knee — relief
    tl.to("#{p}-hot,#{p}-crack",{{opacity:0,duration:.4}},9.9);
    tl.fromTo("#{p}-musL",{{opacity:0,y:-160}},{{opacity:1,y:0,duration:.5,ease:"back.out(2)",svgOrigin:"200 70"}},10.15);
    tl.fromTo("#{p}-musR",{{opacity:0,y:-160}},{{opacity:1,y:0,duration:.5,ease:"back.out(2)",svgOrigin:"200 70"}},10.3);
    tl.set("#{p}-mPain",{{opacity:0}},10.6);tl.set("#{p}-mGrin",{{opacity:1}},10.6);
    tl.set("#{p}-browW",{{opacity:0}},10.6);tl.set("#{p}-browN",{{opacity:1}},10.6);
    tl.fromTo("#s3-tz",{{y:0}},{{y:-30,duration:.3,yoyo:true,repeat:1,ease:"power2.out"}},10.7);
    tl.fromTo("#s3-lab3",{{scale:.4}},{{scale:1,duration:.35,ease:"back.out(3)"}},10.1);
    {blink("tl", f"#{p}-eyes", [1.6, 11.8])}
""")

# --- sc4: muscles weaken, cartilage wears -> pain right at that moment
p = "s4t"
scenes["sc4"] = scene("sc4", 6.6, """
#s4-tz{left:300px;top:330px;width:480px;height:816px;}
#s4-lab1,#s4-lab2{top:200px;}
#s4-lab1 .pill{background:#ffb648;font-size:56px;}
#s4-lab2 .pill{background:#7EC8F0;font-size:56px;}
#s4-pain{left:660px;top:600px;font-size:120px;color:#d92d20;-webkit-text-stroke:5px #3b2418;}
#s4-star{position:absolute;left:330px;top:630px;width:420px;height:420px;}
.crumb{position:absolute;width:22px;height:22px;border-radius:50%;background:#7EC8F0;border:4px solid #3b2418;top:1020px;}
""", f"""
    <svg id="s4-star" class="clip" data-start="5.0" data-duration="1.6" viewBox="-100 -100 200 200">
      <polygon points="0,-95 22,-30 92,-30 35,10 56,80 0,38 -56,80 -35,10 -92,-30 -22,-30" fill="#ff3b30" stroke="#3b2418" stroke-width="6" opacity=".9"/></svg>
    <div id="s4-tz" class="char">{tizzajon(p, muscles=True, cart=True)}</div>
    <div id="s4-lab1" class="tag clip" data-start="0.3" data-duration="2.8"><span class="pill">Мушак заифлашса</span></div>
    <div id="s4-lab2" class="tag clip" data-start="3.1" data-duration="3.5"><span class="pill">Тоғай ейилса</span></div>
    <div id="s4-c1" class="crumb clip" style="left:380px" data-start="3.5" data-duration="1.6"></div>
    <div id="s4-c2" class="crumb clip" style="left:690px" data-start="3.8" data-duration="1.6"></div>
    <div id="s4-c3" class="crumb clip" style="left:520px" data-start="4.2" data-duration="1.4"></div>
    <div id="s4-pain" class="burst clip" data-start="5.0" data-duration="1.6">Ой!</div>
""", f"""
    tl.fromTo("#s4-lab1",{{scale:.4}},{{scale:1,duration:.35,ease:"back.out(3)"}},0.3);
    tl.fromTo("#{p}-musL",{{scaleX:1}},{{scaleX:.45,svgOrigin:"200 70",duration:1.6,ease:"power2.inOut"}},0.6);
    tl.fromTo("#{p}-musR",{{scaleX:1}},{{scaleX:.45,svgOrigin:"200 70",duration:1.6,ease:"power2.inOut"}},0.75);
    tl.to("#{p}-musL path:first-child,#{p}-musR path:first-child",{{fill:"#F2B3B0",duration:1.4}},0.7);
    tl.set("#{p}-browN",{{opacity:0}},1.2);tl.set("#{p}-browW",{{opacity:1}},1.2);
    tl.set("#{p}-mSmile",{{opacity:0}},1.2);tl.set("#{p}-mO",{{opacity:1}},1.2);
    tl.fromTo("#s4-lab2",{{scale:.4}},{{scale:1,duration:.35,ease:"back.out(3)"}},3.1);
    tl.fromTo("#{p}-cart",{{scaleY:1,scaleX:1}},{{scaleY:.32,scaleX:.85,svgOrigin:"200 352",duration:1.6,ease:"power1.inOut"}},3.3);
    tl.fromTo(".crumb",{{y:0,opacity:1}},{{y:60,opacity:0,duration:1.2,ease:"power1.in",stagger:.3}},3.5);
    tl.to("#{p}-body,#{p}-armL,#{p}-armR,#{p}-musL,#{p}-musR",{{y:16,duration:1.6,ease:"power1.inOut"}},3.3);
    tl.set("#{p}-mO",{{opacity:0}},5.0);tl.set("#{p}-mPain",{{opacity:1}},5.0);
    tl.fromTo("#s4-star",{{scale:.2,rotation:0}},{{scale:1.15,rotation:20,duration:.35,ease:"back.out(3)"}},5.0);
    tl.fromTo("#s4-pain",{{scale:.3,rotation:-15}},{{scale:1,rotation:-6,duration:.3,ease:"back.out(3)"}},5.0);
    tl.fromTo("#s4-tz",{{x:0}},{{x:10,duration:.05,yoyo:true,repeat:11,ease:"none"}},5.05);
""")

# --- sc5: don't ignore it; specialist, physiotherapy, exercises make the knee stronger
p = "s5t"
scenes["sc5"] = scene("sc5", 8.65, """
#s5-warn{position:absolute;left:340px;top:230px;width:400px;height:360px;}
#s5-tz{left:370px;top:560px;width:340px;height:578px;}
.row{position:absolute;left:150px;width:780px;height:110px;background:#fff;border:6px solid #3b2418;border-radius:30px;box-shadow:0 8px 0 #3b2418;display:flex;align-items:center;font-weight:900;font-size:50px;color:#16325c;padding-left:120px;}
.row .ck{position:absolute;left:24px;top:17px;width:64px;height:64px;border-radius:50%;background:#24801f;border:5px solid #3b2418;}
.row .ck svg{position:absolute;inset:8px;}
#s5-r1{top:200px;}#s5-r2{top:330px;}#s5-r3{top:460px;}
.wave{position:absolute;left:330px;top:711px;width:420px;height:420px;border-radius:50%;border:10px solid #24801f;}
""", f"""
    <svg id="s5-warn" class="clip" data-start="0.15" data-duration="2.3" viewBox="0 0 400 360">
      <path d="M200 20 L385 340 L15 340 Z" fill="#FFD24A" stroke="#3b2418" stroke-width="14" stroke-linejoin="round"/>
      <rect x="182" y="110" width="36" height="140" rx="16" fill="#3b2418"/><circle cx="200" cy="295" r="22" fill="#3b2418"/></svg>
    <div id="s5-w1" class="wave clip" data-start="4.6" data-duration="4.05"></div>
    <div id="s5-w2" class="wave clip" data-start="5.2" data-duration="3.45"></div>
    <div id="s5-tz" class="char">{tizzajon(p, muscles=True)}</div>
    <div id="s5-r1" class="row clip" data-start="2.6" data-duration="6.05"><div class="ck"><svg viewBox="0 0 40 40"><path d="M8 21 L17 30 L33 11" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div>Мутахассис кўриги</div>
    <div id="s5-r2" class="row clip" data-start="4.5" data-duration="4.15"><div class="ck"><svg viewBox="0 0 40 40"><path d="M8 21 L17 30 L33 11" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div>Физиотерапия</div>
    <div id="s5-r3" class="row clip" data-start="6.1" data-duration="2.55"><div class="ck"><svg viewBox="0 0 40 40"><path d="M8 21 L17 30 L33 11" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div>Махсус машқлар</div>
""", f"""
    tl.fromTo("#s5-warn",{{scale:.3,rotation:-10}},{{scale:1,rotation:0,duration:.4,ease:"back.out(3)"}},0.15);
    tl.to("#s5-warn",{{rotation:4,duration:.12,yoyo:true,repeat:7,ease:"sine.inOut"}},0.7);
    tl.to("#s5-warn",{{scale:.2,opacity:0,duration:.25,ease:"power2.in"}},2.2);
    tl.set("#{p}-musL,#{p}-musR",{{scaleX:.5}},0);
    tl.set("#{p}-browN",{{opacity:0}},0);tl.set("#{p}-browW",{{opacity:1}},0);
    tl.set("#{p}-mSmile",{{opacity:0}},0);tl.set("#{p}-mO",{{opacity:1}},0);
    tl.fromTo("#s5-r1",{{x:-900}},{{x:0,duration:.45,ease:"power3.out"}},2.6);
    tl.fromTo("#s5-r2",{{x:-900}},{{x:0,duration:.45,ease:"power3.out"}},4.5);
    tl.fromTo("#s5-r3",{{x:-900}},{{x:0,duration:.45,ease:"power3.out"}},6.1);
    tl.fromTo(".wave",{{scale:.6,opacity:.9}},{{scale:1.5,opacity:0,duration:1.2,repeat:2,ease:"power1.out"}},4.6);
    tl.set("#{p}-mO",{{opacity:0}},4.7);tl.set("#{p}-mSmile",{{opacity:1}},4.7);
    tl.set("#{p}-browW",{{opacity:0}},4.7);tl.set("#{p}-browN",{{opacity:1}},4.7);
    tl.to("#{p}-musL",{{scaleX:1.1,svgOrigin:"200 70",duration:1.4,ease:"back.out(2)"}},6.2);
    tl.to("#{p}-musR",{{scaleX:1.1,svgOrigin:"200 70",duration:1.4,ease:"back.out(2)"}},6.35);
    tl.set("#{p}-mSmile",{{opacity:0}},6.6);tl.set("#{p}-mGrin",{{opacity:1}},6.6);
    tl.fromTo("#s5-tz",{{y:0}},{{y:-60,duration:.3,yoyo:true,repeat:3,ease:"power2.out"}},6.6);
    tl.fromTo("#{p}-armL",{{rotation:0}},{{rotation:120,svgOrigin:"88 215",duration:.4,ease:"back.out(2)"}},6.7);
    tl.fromTo("#{p}-armR",{{rotation:0}},{{rotation:-120,svgOrigin:"312 215",duration:.4,ease:"back.out(2)"}},6.8);
    {blink("tl", f"#{p}-eyes", [1.4, 5.5])}
""")

# --- sc6: question to the comments — going up or going down?
p = "s6t"
arrow_up = '<svg viewBox="0 0 100 100" width="120" height="120"><path d="M50 10 L88 52 L64 52 L64 90 L36 90 L36 52 L12 52 Z" fill="#fff" stroke="#3b2418" stroke-width="6" stroke-linejoin="round"/></svg>'
arrow_dn = '<svg viewBox="0 0 100 100" width="120" height="120"><path d="M50 90 L88 48 L64 48 L64 10 L36 10 L36 48 L12 48 Z" fill="#fff" stroke="#3b2418" stroke-width="6" stroke-linejoin="round"/></svg>'
scenes["sc6"] = scene("sc6", 7.75, f"""
#s6-tz{{left:370px;top:330px;width:340px;height:578px;}}
.card{{position:absolute;top:780px;width:430px;height:300px;border:7px solid #3b2418;border-radius:40px;box-shadow:0 12px 0 #3b2418;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;color:#fff;font-weight:900;font-size:60px;}}
#s6-up{{left:70px;background:#2f6fd6;}}#s6-dn{{left:580px;background:#24801f;}}
#s6-com{{position:absolute;left:190px;top:200px;width:700px;height:150px;background:#fff;border:7px solid #3b2418;border-radius:40px;box-shadow:0 10px 0 #3b2418;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:66px;color:#16325c;}}
#s6-com:after{{content:"";position:absolute;left:120px;bottom:-46px;border:22px solid transparent;border-top:28px solid #3b2418;}}
""", f"""
    <div id="s6-tz" class="char">{tizzajon(p)}</div>
    <div id="s6-up" class="card clip" data-start="1.4" data-duration="6.35">{arrow_up}<span>Чиқишда</span></div>
    <div id="s6-dn" class="card clip" data-start="1.6" data-duration="6.15">{arrow_dn}<span>Тушишда</span></div>
    <div id="s6-com" class="clip" data-start="6.1" data-duration="1.65">Изоҳга ёзинг!</div>
""", f"""
    tl.fromTo("#s6-tz",{{y:40,scale:.9}},{{y:0,scale:1,duration:.4,ease:"back.out(2)"}},0);
    tl.fromTo("#{p}-armR",{{rotation:0}},{{rotation:-100,svgOrigin:"312 215",duration:.4,ease:"back.out(2)"}},0.3);
    tl.fromTo("#s6-up",{{y:500}},{{y:0,duration:.45,ease:"back.out(1.6)"}},1.4);
    tl.fromTo("#s6-dn",{{y:500}},{{y:0,duration:.45,ease:"back.out(1.6)"}},1.6);
    tl.fromTo("#s6-up",{{scale:1}},{{scale:1.1,duration:.25,yoyo:true,repeat:1,ease:"power2.out"}},3.7);
    tl.fromTo("#{p}-pupils",{{x:0,y:0}},{{x:-12,y:14,duration:.25}},3.7);
    tl.fromTo("#s6-dn",{{scale:1}},{{scale:1.1,duration:.25,yoyo:true,repeat:1,ease:"power2.out"}},4.6);
    tl.to("#{p}-pupils",{{x:12,y:14,duration:.25}},4.6);
    tl.to("#{p}-armR",{{rotation:0,duration:.3}},5.8);
    tl.set("#{p}-mSmile",{{opacity:0}},5.9);tl.set("#{p}-mGrin",{{opacity:1}},5.9);
    tl.to("#{p}-pupils",{{x:0,y:0,duration:.25}},5.9);
    tl.fromTo("#s6-com",{{scale:.3}},{{scale:1,duration:.35,ease:"back.out(3)"}},6.1);
    {blink("tl", f"#{p}-eyes", [2.4, 5.2])}
""")

# --- sc7: end card — logo, name, slogan, phone
p = "s7t"
scenes["sc7"] = scene("sc7", 5.55, """
#s7-logo{position:absolute;left:290px;top:220px;width:500px;height:500px;object-fit:contain;}
#s7-name{top:760px;font-size:62px;line-height:1.1;}
#s7-slogan{top:930px;font-size:70px;color:#b07b00;font-style:italic;}
#s7-phone{position:absolute;left:140px;top:1050px;width:800px;height:120px;border-radius:60px;background:#24801f;border:6px solid #3b2418;box-shadow:0 8px 0 #3b2418;color:#fff;font-weight:900;font-size:64px;display:flex;align-items:center;justify-content:center;}
#s7-addr{top:1200px;font-size:42px;font-weight:700;color:#3b2418;}
#s7-tz{left:810px;top:260px;width:240px;height:408px;}
""", f"""
    <img id="s7-logo" class="clip" data-start="0" data-duration="5.55" src="assets/brand/logo.png" alt="">
    <div id="s7-name" class="tag clip" data-start="0.3" data-duration="5.25">Ҳабибулло Шамс<br>клиникаси</div>
    <div id="s7-slogan" class="tag clip" data-start="2.3" data-duration="3.25">«Жонга шифо ҳам оро»</div>
    <div id="s7-phone" class="clip" data-start="3.0" data-duration="2.55">+998 93 963 10 95</div>
    <div id="s7-addr" class="tag clip" data-start="3.4" data-duration="2.15">Вобкент, Зиё кўчаси</div>
    <div id="s7-tz" class="char">{tizzajon(p)}</div>
""", f"""
    tl.fromTo("#s7-logo",{{scale:.5,rotation:-10}},{{scale:1,rotation:0,duration:.5,ease:"back.out(2)"}},0);
    tl.fromTo("#s7-name",{{y:40}},{{y:0,duration:.4,ease:"power3.out"}},0.3);
    tl.fromTo("#s7-slogan",{{scale:.5}},{{scale:1,duration:.4,ease:"back.out(2.5)"}},2.3);
    tl.fromTo("#s7-phone",{{y:200}},{{y:0,duration:.4,ease:"back.out(1.6)"}},3.0);
    tl.fromTo("#s7-addr",{{y:30}},{{y:0,duration:.35,ease:"power3.out"}},3.4);
    tl.set("#{p}-mSmile",{{opacity:0}},0);tl.set("#{p}-mGrin",{{opacity:1}},0);
    tl.fromTo("#s7-tz",{{x:300}},{{x:0,duration:.5,ease:"back.out(1.6)"}},1.0);
    tl.fromTo("#{p}-armR",{{rotation:-120}},{{rotation:-150,svgOrigin:"312 215",duration:.25,yoyo:true,repeat:9,ease:"sine.inOut"}},1.5);
    {blink("tl", f"#{p}-eyes", [3.8])}
""")

# --- captions (all groups on one host)
groups = [g_ for g_ in T["groups"] if g_["vo"] != 7]
for k in range(len(groups) - 1):
    groups[k]["end"] = min(groups[k]["end"], groups[k + 1]["start"])
cap_divs, cap_js = "", ""
for k, g_ in enumerate(groups):
    dur = round(g_["end"] - g_["start"], 2)
    cap_divs += f'    <div id="cap{k}" class="cap clip" data-start="{g_["start"]}" data-duration="{dur}"><span>{g_["text"]}</span></div>\n'
    cap_js += (f'tl.fromTo("#cap{k} span",{{y:18,opacity:0}},{{y:0,opacity:1,duration:.16,ease:"power2.out"}},{g_["start"]});'
               f'tl.to("#cap{k} span",{{opacity:0,duration:.1}},{round(g_["end"]-0.1,2)});\n')
scenes["captions"] = f"""<template>
  <style>
#root{{position:absolute;inset:0;font-family:"Montserrat",sans-serif;}}
.cap{{position:absolute;left:0;right:0;top:1180px;text-align:center;}}
.cap span{{display:inline-block;max-width:940px;padding:14px 30px;border-radius:26px;background:rgba(22,50,92,.9);color:#fff;font-weight:800;font-size:54px;line-height:1.18;}}
  </style>
  <div id="root" data-composition-id="captions" data-width="1080" data-height="1920">
{cap_divs}  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{cap_js}    window.__timelines["captions"] = tl;
  </script>
</template>
"""

# ---------------------------------------------------------------- index
slots = [("sc1", 0, 4.6), ("sc2", 4.6, 3.35), ("sc3", 7.95, 13.0), ("sc4", 20.95, 6.6),
         ("sc5", 27.55, 8.65), ("sc6", 36.2, 7.75), ("sc7", 43.95, 5.55)]
hosts = "".join(
    f'      <div id="{s}" data-composition-id="{s}" data-composition-src="compositions/{s}.html" data-start="{a}" data-duration="{d}" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920"></div>\n'
    for s, a, d in slots)
audios = "".join(
    f'      <audio id="vo{v["i"]}" class="clip" src="assets/audio/vo{v["i"]}.mp3" data-start="{v["start"]}" data-duration="{round(v["dur"]-0.06,2)}" data-track-index="3" data-volume="1"></audio>\n'
    for v in T["vo"])
index = f"""<!doctype html>
<html lang="uz">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #FFF6E5; }}
      #root {{ position: relative; width: 1080px; height: 1920px; font-family: "Montserrat", sans-serif; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
{hosts}      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{TOTAL}" data-track-index="2" data-track-kind="captions" data-width="1080" data-height="1920"></div>
{audios}    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""

os.makedirs(os.path.join(ROOT, "compositions"), exist_ok=True)
open(os.path.join(ROOT, "index.html"), "w").write(index)
for sid, html in scenes.items():
    open(os.path.join(ROOT, "compositions", f"{sid}.html"), "w").write(html)
print("wrote index.html and", len(scenes), "compositions")
