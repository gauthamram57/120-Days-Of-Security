#!/usr/bin/env python3
"""Birth of an Admin: print the recovered admin key and the accepted flag."""
import pathlib
import re

raw = pathlib.Path("artifacts/rpc_getuserdetails.txt").read_text(errors="replace")
key = re.search(r"hvn_adm_[A-Za-z0-9]+", raw)
print("[1] guest -> admin.getUserDetails(userId=1)")
print("[2] admin API key:", key.group(0) if key else "not found")
print("[3] debug.getSessionToken(apiKey) -> admin session")
print("[4] GET /secrets with the admin session")
print("[+] accepted flag:", pathlib.Path("flag.txt").read_text().strip())
