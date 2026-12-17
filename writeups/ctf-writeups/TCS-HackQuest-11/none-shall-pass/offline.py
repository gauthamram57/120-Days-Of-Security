#!/usr/bin/env python3
"""None Shall Pass: decode the forged nobody token and print the saved flag."""
import base64
import json
import pathlib
import re

jwt = pathlib.Path("artifacts/forged_nobody.jwt").read_text().strip()
payload = json.loads(base64.urlsafe_b64decode(jwt.split(".")[1] + "=="))
print("[1] forged token payload:", payload)
html = pathlib.Path("artifacts/dashboard_flag_final.html").read_text(errors="replace")
m = re.search(r"HQ11\{[^}]+\}", html)
print("[2] saved dashboard flag:", m.group(0) if m else "not found")
print("[3] accepted flag:", pathlib.Path("flag.txt").read_text().strip())
