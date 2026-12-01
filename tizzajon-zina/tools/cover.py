#!/usr/bin/env python3
"""Builds cover.html (Reels cover, 1080x1920) from the same character SVGs as the video,
then screenshots it to cover.png and a 3:4 grid preview."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(ROOT, "tools", "gen.py")).read()
exec(src[:src.index("# ---------------------------------------------------------------- scenes")])
tz = tizzajon("cv")
# pain face + hot spot + sweat, set statically
tz = tz.replace('id="cv-mSmile"', 'id="cv-mSmile" opacity="0"').replace('id="cv-mPain" d=', 'id="cv-mPainX" d=')
tz = re.sub(r'(id="cv-mPainX"[^>]*?) opacity="0"', r'\1', tz)
tz = tz.replace('id="cv-browN"', 'id="cv-browN" opacity="0"')
tz = re.sub(r'(id="cv-browW"[^>]*?) opacity="0"', r'\1', tz)
tz = tz.replace('<circle id="cv-hot" cx="200" cy="170" r="95" fill="url(#cv-hotg)" opacity="0"/>',
                '<circle id="cv-hot" cx="200" cy="170" r="95" fill="url(#cv-hotg)" opacity=".8"/>')
tz = re.sub(r'(id="cv-sweat"[^>]*?) opacity="0"', r'\1', tz)
tz = re.sub(r'(id="cv-crack"[^>]*?) opacity="0"', r'\1', tz)
html = f"""<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@700;800;900&display=swap" rel="stylesheet">
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;overflow:hidden;font-family:Montserrat,sans-serif;
 background:radial-gradient(circle at 50% 46%,#FFF6E5 0 34%,#FFE2B0 60%,#F7C46B 100%);position:relative}}
.rays{{position:absolute;inset:0;background:repeating-conic-gradient(from 0deg at 50% 54%,rgba(255,255,255,.35) 0 6deg,transparent 6deg 18deg)}}
.t1{{position:absolute;top:300px;left:0;right:0;text-align:center;font-weight:900;font-size:92px;line-height:1.02;color:#16325c}}
.t1 .red{{display:inline-block;margin-top:14px;padding:6px 26px 12px;background:#d92d20;color:#fff;border-radius:22px;transform:rotate(-2deg);border:6px solid #3b2418;box-shadow:0 10px 0 #3b2418}}
.tz{{position:absolute;left:310px;top:520px;width:460px;height:782px}}
.oy{{position:absolute;left:720px;top:770px;font-weight:900;font-size:130px;color:#d92d20;-webkit-text-stroke:6px #3b2418;transform:rotate(10deg)}}
.st{{position:absolute;left:90px;top:1200px;width:300px;height:150px}}
.brand{{position:absolute;top:1345px;left:0;right:0;display:flex;align-items:center;justify-content:center;gap:22px}}
.brand img{{width:120px;height:120px;object-fit:contain;border-radius:50%;background:#fff;border:5px solid #3b2418}}
.brand div{{font-weight:900;font-size:46px;color:#16325c;line-height:1.05}}
.brand small{{display:block;font-weight:800;font-size:32px;color:#24801f}}
</style></head><body>
<div class="rays"></div>
<div class="t1">Нега тиззангиз<br><span class="red">ТУШАЁТГАНДА</span><br>оғрийди?</div>
<div class="tz">{tz}</div>
<div class="oy">Ой!</div>
<div class="brand"><img src="../assets/brand/logo.png"><div>Ҳабибулло Шамс<small>физиотерапия клиникаси</small></div></div>
</body></html>"""
out = os.path.join(ROOT, "cover", "cover.html")
os.makedirs(os.path.dirname(out), exist_ok=True)
open(out, "w").write(html)
print(out)
