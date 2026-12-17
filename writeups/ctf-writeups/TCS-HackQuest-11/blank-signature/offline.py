#!/usr/bin/env python3
"""Blank Signature: reproduce the alg:none admin token from the saved evidence."""
import pathlib
import re

token = pathlib.Path("artifacts/forged_admin_token.decoded.txt").read_text()
print("[1] forged token header/payload:")
print(token.strip())
html = pathlib.Path("evidence/04-private-admin.html").read_text(errors="replace")
m = re.search(r"HQ11\{[^}]+\}", html)
print("[2] saved admin page flag:", m.group(0) if m else "not found")
print("[3] accepted flag:", pathlib.Path("flag.txt").read_text().strip())
