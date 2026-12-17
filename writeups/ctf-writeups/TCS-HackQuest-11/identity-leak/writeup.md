# Identity Leak — TCS HackQuest (100 pts)

> A request was approved, a name vouched for, and a document trusted without question. Weeks later, the security team discovered that someone outside the organization knew things they shouldn't, with no sign of a break-in.
>
> The trail led to a single document containing an overlooked piece of information. Think like the attacker, investigate the document, and uncover what was never meant to be seen.

**Flag:** `HQ11{519f2daf78c226dfa8030031edf7a9d3}`

---

## First look

The handout was a zip, and inside it was another zip. Not unusual for these challenges, but it immediately told me the real content was still one layer down.

![Unpacking the nested archive](screenshots/01-unpacking.png)

That gave me two files:

- `cert_9C4BC27f36.pem`
- `key_9C4BC27f36.pem`

A certificate and its private key. On the surface this looks like the setup for a typical TLS puzzle: maybe the key is weak, maybe the certificate has a strange signature, maybe the hostname matters. So I checked the obvious things first.

The key parsed cleanly as a P-256 private key. No hidden data in it, nothing weird about the ASN.1, and it matched the public key in the certificate. Dead end, but useful to rule out. That left the certificate itself.

## Reading the certificate

`openssl x509 -text` dumps everything, and most of it is boring. The subject and issuer are both `auth.hackquest.local`, the validity window is one year, and the signature is ECDSA with SHA-256. All normal.

Then I got to the extension block and stopped.

![Netscape Comment with a base64 blob](screenshots/02-cert-extensions.png)

There was a `Netscape Comment` extension holding a string that clearly wasn't a comment:

```
SFExMXs1MTlmMmRhZjc4YzIyNmRmYTgwMzAwMzFlZGY3YTlkM30=
```

The trailing `=` is the giveaway. That's Base64, and the length lines up with a padded payload, so someone used a certificate field as a container. The extension is supposed to be free text for legacy browser hints. Nobody validates or looks at it, which makes it a nice place to hide something if your goal is to slip data past a reviewer who only checks the important-looking fields.

I confirmed where it lived in the raw ASN.1 to be sure I wasn't chasing a rendering artefact:

![ASN.1 parse showing the OCTET STRING](screenshots/03-decoding-comment.png)

The comment is a 54-byte OCTET STRING, which is exactly the Base64 text length. So it's genuinely stored in the certificate, not generated on the fly by OpenSSL.

## Decoding it

One line is enough:

```bash
openssl x509 -in cert_9C4BC27f36.pem -noout -ext nsComment | tail -1 | tr -d ' ' | base64 -d
```

Which printed:

```
HQ11{519f2daf78c226dfa8030031edf7a9d3}
```

![Flag recovered](screenshots/04-flag.png)

No exploit, no decryption, no brute force. The flag was sitting in plain text, just Base64-wrapped, inside a field that most people scroll past.

## Why it works

The challenge text mentions a document that was trusted without question, and that's exactly the failure here. A certificate is usually evaluated on three things: who issued it, who it's for, and whether the signature checks out. The comment extension contributes nothing to that decision, so it never gets read during a normal trust check. That makes it a quiet side channel. If an attacker can influence a certificate that ends up in your inventory, or just get one into a report that nobody inspects closely, arbitrary data can ride along with it and survive every automated check.

The lesson is the same one that shows up in real engagements: trust decisions only cover part of a document. The rest of the bytes are still there, and they still travel with it.

## Quick reference

```bash
unzip CT20265010162_Identity_Leak-9C4BC27f36.zip
unzip identity_leak_9C4BC27f36.zip

openssl x509 -in cert_9C4BC27f36.pem -noout -text
openssl x509 -in cert_9C4BC27f36.pem -noout -ext nsComment | tail -1 | tr -d ' ' | base64 -d
```

Flag: `HQ11{519f2daf78c226dfa8030031edf7a9d3}`
