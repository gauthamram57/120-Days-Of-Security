import html, json

def load(name):
    return json.load(open('artifacts/live/%s.json' % name))

disc = load('discovery_unlocked')
methods = load('rpc_list_all_methods')['result']['methods']
admin = load('rpc_admin_user')['result']
sess = load('rpc_session_token')['result']
login = load('login')

internal = {k: v for k, v in methods.items() if v.get('_internal')}

style = """
html,body{margin:0;background:#080b0f;color:#d7e3ee;font-family:Inter,Arial,sans-serif}
.wrap{max-width:1320px;margin:0 auto;padding:30px 44px 26px}
h1{font-size:28px;margin:0 0 6px;color:#7ef0a2}
.sub{color:#9fb3c8;font-size:15px;margin-bottom:20px}
.card{background:#0d1218;border:1px solid #1d2a37;border-radius:10px;overflow:hidden;margin-top:18px}
.card h2{font-size:15px;margin:0;padding:11px 16px;background:#111a23;color:#cfe4ff;border-bottom:1px solid #1d2a37}
pre{margin:0;padding:15px 16px;font:13px/1.55 'JetBrains Mono',Consolas,monospace;white-space:pre-wrap;word-break:break-word;color:#b9f6ca}
table{border-collapse:collapse;width:100%;font-size:13.5px}
th,td{text-align:left;padding:9px 14px;border-bottom:1px solid #17222d;vertical-align:top}
th{color:#9fb3c8;font-weight:600;background:#0f161e}
tr.hot td{background:rgba(126,240,162,.07)}
.badge{display:inline-block;padding:2px 8px;border-radius:999px;font-size:11px;font-weight:700}
.bad{background:#3a1216;color:#ff8a8a}
.good{background:#12351f;color:#7ef0a2}
.mono{font-family:'JetBrains Mono',Consolas,monospace}
.hl{color:#ffe082;font-weight:700}
.note{margin-top:16px;padding:12px 16px;border-radius:9px;background:rgba(126,240,162,.07);border:1px solid rgba(126,240,162,.25);color:#c8f7d8;font-size:14.5px}
.guest{color:#8fd3ff}
"""

# Panel 1: discovery + methods
rows = []
for name, info in internal.items():
    hot = name in ('admin.getUserDetails', 'debug.getSessionToken')
    rows.append(
        '<tr class="%s"><td class="mono">%s</td><td>%s</td><td>%s</td></tr>' % (
            'hot' if hot else '', html.escape(name),
            '<span class="badge bad">yes</span>' if info.get('requiresAdmin') else '<span class="badge good">no</span>',
            html.escape(info.get('description', ''))))
panel1 = """<!doctype html><html><head><meta charset="utf-8"><style>%s</style></head><body><div class="wrap">
<h1>The hidden API is not actually hidden</h1>
<div class="sub">A guest token plus the arithmetic CAPTCHA unlocks the service discovery document. It points at the JSON-RPC endpoint, and the deprecated <span class="mono">system.listAllMethods</span> exposes internal methods.</div>
<div class="card"><h2>GET /_discovery &nbsp;→&nbsp; 200 (after CAPTCHA)</h2><pre>%s</pre></div>
<div class="card"><h2>system.listAllMethods &nbsp;→&nbsp; internal methods</h2>
<table><tr><th>method</th><th>requiresAdmin</th><th>description</th></tr>%s</table></div>
<div class="note"><b>Two internal methods need no admin role:</b> <span class="mono">admin.getUserDetails</span> returns any user's details, and <span class="mono">debug.getSessionToken</span> turns an API key into a live session token.</div>
</div></body></html>""" % (style, html.escape(json.dumps(disc, indent=2)), "".join(rows))

# Panel 2: admin key + session
panel2 = """<!doctype html><html><head><meta charset="utf-8"><style>%s</style></head><body><div class="wrap">
<h1>Guest → admin in two RPC calls</h1>
<div class="sub">The guest session token is enough for both calls. No admin role is checked on the internal methods.</div>
<div class="card"><h2>admin.getUserDetails &nbsp; params: { "userId": 1 }</h2><pre>%s</pre></div>
<div class="card"><h2>debug.getSessionToken &nbsp; params: { "apiKey": "&lt;admin key&gt;" }</h2><pre>%s</pre></div>
<div class="note"><span class="hl">Admin API key:</span> <span class="mono">%s</span><br>
<span class="hl">Admin session token:</span> <span class="mono">%s</span></div>
<div class="note" style="margin-top:10px"><b>Why it works:</b> the internal flag was set on the method registry, but the route only enforced <span class="mono">requiresAuth</span> and ignored <span class="mono">requiresAdmin</span> for these two methods.</div>
</div></body></html>""" % (style, html.escape(json.dumps(admin, indent=2)), html.escape(json.dumps(sess, indent=2)), html.escape(admin['apiKey']), html.escape(sess['sessionToken']))

open('artifacts/panel_methods.html','w').write(panel1)
open('artifacts/panel_admin.html','w').write(panel2)
print('panels written', len(panel1), len(panel2))
