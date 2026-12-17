import html
priv = open('artifacts/private_key.pem').read().strip()
pub = open('artifacts/key_response.txt').read().strip()
page = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Key origin</title>
<style>
  html,body{{margin:0;background:#080b0f;color:#d7e3ee;font-family:Inter,Arial,sans-serif}}
  .wrap{{max-width:1300px;margin:0 auto;padding:34px 46px 28px}}
  h1{{font-size:30px;margin:0 0 6px;color:#7ef0a2;letter-spacing:.2px}}
  .sub{{color:#9fb3c8;font-size:15px;margin-bottom:22px}}
  .url{{font-family:monospace;color:#6ec1ff;font-size:14px;word-break:break-all}}
  .grid{{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:22px}}
  .card{{background:#0d1218;border:1px solid #1d2a37;border-radius:10px;overflow:hidden}}
  .card h2{{font-size:15px;margin:0;padding:12px 16px;background:#111a23;color:#cfe4ff;border-bottom:1px solid #1d2a37;font-weight:600}}
  pre{{margin:0;padding:16px;font:12.5px/1.55 'JetBrains Mono',Consolas,monospace;white-space:pre-wrap;word-break:break-all;color:#b9f6ca}}
  .pub pre{{color:#ffe082}}
  .note{{margin-top:22px;padding:14px 18px;border-radius:10px;background:rgba(126,240,162,.07);border:1px solid rgba(126,240,162,.25);color:#c8f7d8;font-size:15px}}
  .tag{{display:inline-block;padding:3px 9px;border-radius:999px;background:#12351f;color:#7ef0a2;font-size:12px;font-weight:700;margin-right:8px}}
  .small{{color:#8aa0b5;font-size:13px;margin-top:8px}}
</style></head><body><div class="wrap">
  <h1>Where the signing key came from</h1>
  <div class="sub">The challenge server copied the RSA demo keypair from the PyJWT documentation.</div>
  <div class="url">https://pyjwt.readthedocs.io/en/stable/usage.html &nbsp;→&nbsp; Encoding &amp; Decoding Tokens with RS256 (RSA)</div>
  <div class="grid">
    <div class="card"><h2>Private key — published in the docs</h2><pre>{html.escape(priv)}</pre></div>
    <div class="card pub"><h2>Server /key — the matching public key</h2><pre>{html.escape(pub)}</pre>
      <div class="note"><span class="tag">MATCH</span>public modulus = <span style="font-family:monospace">c21bea08…8127017</span></div>
      <div class="small" style="padding:0 16px 16px">The private key above reproduces this public key exactly, so it can sign tokens the server accepts as RS256.</div>
    </div>
  </div>
  <div class="note" style="margin-top:18px"><b>The flaw in one line:</b> the server trusted a demo keypair whose private half is printed in public documentation, so anyone can mint a valid admin/nobody token.</div>
</div></body></html>"""
open('artifacts/key_origin.html','w').write(page)
print('written', len(page))
