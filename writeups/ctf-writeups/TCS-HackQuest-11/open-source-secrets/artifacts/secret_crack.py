#!/usr/bin/env python3
"""Verify the expired Flask session cookie against the recovered secret.

The cookie is from the Open Source Secrets landing page. Flask's default
session serializer uses HMAC-SHA1 with salt "cookie-session".
"""
import base64
import hashlib
import hmac

COOKIE = ("eyJ1c2VyX2lkIjoxLCJ1c2VybmFtZSI6ImNhbXktYW5kZXJzb24iLCJyb2xlIjoidXNlciJ9"
          ".aSf_fg.TMLk3uq2JN4I1v2iwjZ9nOY7E4Y")

def verify(secret: str) -> bool:
    payload, ts, sig = COOKIE.split(".")
    value = (payload + "." + ts).encode()
    signing_key = hmac.new(secret.encode(), b"cookie-session", hashlib.sha1).digest()
    calc = base64.urlsafe_b64encode(
        hmac.new(signing_key, value, hashlib.sha1).digest()
    ).rstrip(b"=").decode()
    return calc == sig

if __name__ == "__main__":
    print("papamama:", verify("papamama"))
