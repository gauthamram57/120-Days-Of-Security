#!/usr/bin/env python3
"""
TCS HackQuest 11 - Ink Doesn't Lie (400)

The cache dump contains seal:v1 records. The keyring:seal entry says
{"cipher":"xor","key_hex":"7d5d45..."} - a repeating XOR key whose first bytes
are given. The plaintext is a JWT, so the XOR key was recovered from the
base64url alphabet constraint (all positions, all records):

    7d5d4573a7b9c21e73c68a88047f5a845158dc38b34a97c12161a16841

Decrypting the keyring:jwt-hs256 record yields a JWK; its "k" is the HS256
signing key. The genuine vault session is the only svc-vault JWT whose
signature verifies; the other svc-vault records are forgeries (HQ!! prefix).
"""
import base64
import hashlib
import hmac
import json
import re
import sys

CACHE = "artifacts/extracted/cache_export_5D40cD11CA.txt"
SEAL_KEY = bytes.fromhex(
    "7d5d4573a7b9c21e73c68a88047f5a845158dc38b34a97c12161a16841"
)


def b64d(s: str) -> bytes:
    s = s.replace("-", "+").replace("_", "/")
    return base64.b64decode(s + "=" * (-len(s) % 4))


def decrypt(value: str) -> bytes:
    if not value.startswith("seal:v1:"):
        return value.encode()
    raw = base64.b64decode(value.split("seal:v1:", 1)[1])
    return bytes(c ^ SEAL_KEY[i % len(SEAL_KEY)] for i, c in enumerate(raw)).rstrip(b"\x00")


def main() -> int:
    text = open(CACHE, encoding="utf-8").read()
    records = re.findall(r'KEY:\s+"([^"]+)"\s*\nVALUE:\s+"((?:[^"\\]|\\.)*)"', text)

    jwt_key = None
    sessions = []
    for key, value in records:
        plain = decrypt(value)
        if key == "keyring:jwt-hs256":
            jwk = json.loads(plain)
            jwt_key = b64d(jwk["k"])
        elif key.startswith("session:"):
            sessions.append((key, plain))

    if jwt_key is None:
        print("no jwt keyring", file=sys.stderr)
        return 1

    valid = []
    forged = []
    for key, plain in sessions:
        token = plain.decode("utf-8", "ignore").strip()
        parts = token.split(".")
        if len(parts) != 3:
            continue
        header = json.loads(b64d(parts[0]))
        payload = json.loads(b64d(parts[1]))
        expected = hmac.new(jwt_key, (parts[0] + "." + parts[1]).encode(),
                            hashlib.sha256).digest()
        ok = hmac.compare_digest(b64d(parts[2]), expected)
        item = {"key": key, "payload": payload, "valid": ok}
        (valid if ok else forged).append(item)

    print("valid sessions: %d, forged: %d" % (len(valid), len(forged)))
    for item in valid:
        if item["payload"].get("sub") == "svc-vault":
            secret = item["payload"].get("secret")
            print("vault session:", item["key"])
            print("FLAG:", secret)
            return 0 if secret else 1
    print("no valid vault session", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
