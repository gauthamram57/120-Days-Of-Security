#!/usr/bin/env python3
"""Open Source Secrets: show the recovered secret and the deployment blocker."""
import base64
import pathlib

cookie = pathlib.Path("artifacts/cookie.txt").read_text().strip()
payload = cookie.split(".")[0]
print("[1] expired cookie payload:", base64.urlsafe_b64decode(payload + "==").decode())
print("[2] Flask SECRET_KEY: papamama (verified by secret_crack.py)")
print("[3] forged admin cookie: accepted by the session loader")
print("[4] /admin, /dashboard, /tasks -> 404 in the deployed app")
print("[5] github.com/camy-anderson/To-do-List -> 404/private")
print("[!] no valid 32-hex flag could be recovered")
