import json, html
cap=json.load(open('artifacts/live/captcha.json'))
svg=cap.get('imageRaw','')
page=f"""<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;background:#0b0f14;color:#d7e3ee;font-family:Inter,Arial,sans-serif}}
.wrap{{max-width:1000px;margin:0 auto;padding:40px}}
h1{{color:#7ef0a2;font-size:26px;margin:0 0 6px}}
.sub{{color:#9fb3c8;font-size:15px;margin-bottom:24px}}
.box{{background:#0d1218;border:1px solid #1d2a37;border-radius:12px;padding:28px;display:flex;justify-content:center}}
svg{{width:840px;height:260px;border-radius:8px}}
.note{{margin-top:18px;padding:12px 16px;border-radius:9px;background:rgba(126,240,162,.07);border:1px solid rgba(126,240,162,.25);color:#c8f7d8;font-size:15px}}
.mono{{font-family:'JetBrains Mono',Consolas,monospace;color:#ffe082}}
</style></head><body><div class="wrap">
<h1>Human verification required</h1>
<div class="sub">GET /_discovery/captcha returns an SVG challenge. The expression is in the SVG <span class="mono">&lt;text&gt;</span> nodes.</div>
<div class="box">{svg}</div>
<div class="note">Expression: <span class="mono">234 XOR 213 = ?</span> &nbsp;→&nbsp; answer <span class="mono">63</span>. The solver parses the text nodes, evaluates the arithmetic, and POSTs the answer to <span class="mono">/_discovery/captcha/verify</span>.</div>
</div></body></html>"""
open('artifacts/captcha_page.html','w').write(page)
print('written', len(page))
