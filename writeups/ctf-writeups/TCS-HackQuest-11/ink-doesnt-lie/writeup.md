# Ink Doesn't Lie — TCS HackQuest (400 pts)

> A production cache dump contains encrypted records, including a session belonging to the vault service that holds the real secret. But not every record is genuine. Some were deliberately forged to appear legitimate.
>
> Break the encryption, identify the vault session, and separate the genuine records from the attacker’s forgeries.

**Flag:** `HQ11{a6059966b3d4f2458596cafd69f8e4ba}`

![The challenge](screenshots/01-challenge.png)

---

## 1. The cache dump

`challenge.zip` contains one file:

```text
cache_export_5D40cD11CA.txt   12,947 bytes
```

It is a flat key/value cache:

```text
KEY:   "session:9032b2ff"
VALUE: "seal:v1:GCQPG8X+oXc8r8DBUQUTtR8xlUv6JMX0QiLoXggWLR0l5PP7MBa/..."

KEY:   "keyring:seal"
VALUE: "{\"cipher\":\"xor\",\"key_hex\":\"7d5d45...\"}"

KEY:   "keyring:jwt-hs256"
VALUE: "seal:v1:Bn8uB96b+Dwcpf6qKF076DZ65hr7GaX0F0ONSipfZ2cw4fuSdkr33/9ULm3VaQKJW+k88pZwVv4sLw0tDRDB/fovGofmzVdICvUyeqE="
```

There are **45** `session:*` records and two keyring records.

## 2. Recovering the seal key

`keyring:seal` says the cipher is `xor` and leaks the first three bytes of the key:

```json
{"cipher":"xor","key_hex":"7d5d45..."}
```

The `seal:v1` payload is base64. XORing the first bytes with `7d5d45` gives:

```text
65 79 4a 66 ...  ->  "eyJf..."
```

`eyJ` is the start of a JWT/base64url value — the plaintext is a JWT. The
XOR key is a short repeating key. Because the plaintext is restricted to the
base64url alphabet (`A-Za-z0-9-_` plus `.`), every ciphertext byte gives a
small set of possible key bytes. Intersecting those sets over **all 45 records
and all positions** (grouped by `position % key_length`) leaves one candidate
per key position.

The recovered 29-byte key is:

```text
7d5d4573a7b9c21e73c68a88047f5a845158dc38b34a97c12161a16841
```

Decrypting the records now yields JWTs such as:

```text
eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJ1NjQ1MDgiLCJyb2xlIjoidmlld2VyIiwiaWF0IjoxNzk2NDUzODIzLCJleHAiOjE3OTY0ODI2MjN9.AApXM7MfraC8UWRiDDcQdjcu-rXwTJlZVjebPHIg_-8
```

Header:

```json
{"alg":"HS256","typ":"JWT"}
```

## 3. The JWT HS256 key

`keyring:jwt-hs256` also decrypts with the seal key. Its plaintext is a JWK:

```json
{
  "kty": "oct",
  "alg": "HS256",
  "k": "CFBPh91UwPQ7Q8ZUcZveWQ7_DnppHcfD81iAlES7Pqc"
}
```

The `k` member is the base64url-encoded 32-byte HS256 signing key:

```text
08504f87dd54c0f43b43c654719bde590eff0e7a691dc7c3f358809444bb3ea7
```

## 4. Genuine vs forged

Every decrypted session is a JWT. Verifying the HS256 signature against the
keyring secret gives:

- **41 valid** sessions
- **4 forged** sessions

The four forged records all claim to be the vault service, but their `secret`
uses the fake `HQ!!{...}` prefix and their signatures do **not** verify:

```json
{"sub":"svc-vault","role":"service","secret":"HQ!!{6abd77aa...}"}
{"sub":"svc-vault","role":"service","secret":"HQ!!{9f1644ff...}"}
{"sub":"svc-vault","role":"service","secret":"HQ!!{8539dd55...}"}
{"sub":"svc-vault","role":"service","secret":"HQ!!{7e2b33ee...}"}
```

The genuine vault session is the only `svc-vault` record with a valid
signature:

```text
session:a114f68a
```

Payload:

```json
{
  "sub": "svc-vault",
  "role": "service",
  "secret": "HQ11{a6059966b3d4f2458596cafd69f8e4ba}",
  "iat": 1796436435,
  "exp": 1796465235
}
```

The `secret` claim is the flag.

![Flag accepted](screenshots/02-flag-valid.png)

## Why it works

1. The seal key is only partially redacted; the plaintext's base64url alphabet
   constrains the repeating XOR key enough to recover it from the ciphertexts.
2. The JWT signing key is stored in the same cache, encrypted with the seal key.
3. The forged vault records are distinguishable because their HS256 signatures
   do not verify; only the genuine vault JWT contains the real `HQ11{...}`
   secret.

## Quick reference

```bash
cd "TCS HACQUEST/Ink Doesnt Lie"
python3 solve_ink.py
```

The script parses the cache, decrypts the seal records, verifies each JWT, and
prints the genuine vault session and the flag. Evidence is in `artifacts/` and
the confirmed submission is shown in `screenshots/02-flag-valid.png`.

**Flag:** `HQ11{a6059966b3d4f2458596cafd69f8e4ba}`
