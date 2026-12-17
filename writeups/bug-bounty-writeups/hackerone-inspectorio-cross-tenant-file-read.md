# HackerOne report — Inspectorio

**Report:** [#4285337](https://hackerone.com/reports/4285337) — Submitted 2026-12-09, New (Open), Private

**Title:** Arbitrary file read via unscoped `getSignedUrl` (cross-tenant object signing on rise-files)

**Weakness:** CWE-862 — Missing Authorization (reported as Arbitrary File Read)

**Severity:** Medium — CVSS 3.1 `AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N` (6.5)

**Asset:** `rise-api.stg.inspectorio.com` (GraphQL API) / `rise-files.stg.inspectorio.com` (file delivery)

---

## Summary

Hello team,

Thank you for the clear scope and for providing test accounts. I'd like to report an authorization flaw in the RISE file-signing service that allows any authenticated user to obtain a valid download URL for **any object** in the shared staging storage bucket, including files belonging to another organization.

The GraphQL query `getSignedUrl(uri: String!)` mints a Google Cloud Storage signed URL for a caller-supplied object key without checking that the key belongs to the caller's organization (or to any file record the caller may access). Because the object keys are tenant-prefixed (`organization_<orgId>/...`), this bypasses the tenant boundary at the storage-signing layer.

I tested with two accounts that I created and own; I did not access any real customer data.

## Steps to reproduce

1. Create two RISE accounts via the program's signup service, in two separate organizations (both owned by me):
   - Account A: `gt57+rise@wearehackerone.com`, org `16b8559b-…` (Altenwerth - Bailey)
   - Account B: `gt57+rise2@wearehackerone.com`, org `50a73f77-…` (Ullrich and Sons)
2. While signed in as **B**, call the RISE GraphQL API:

   ```graphql
   query($u:String!){ getSignedUrl(uri:$u) }
   ```

   with variables:

   ```json
   { "u": "organization_16b8559b-dc31-477a-ba01-8b05f3cecdf6/user-profile/images/631560e5-a40c-4978-aa31-73bac7378732-avatar.png" }
   ```

   (This URI belongs to account A; no relationship exists between A and B.)
3. The API returns a valid signed URL on `rise-files.stg.inspectorio.com`.
4. `GET` that URL — the server returns account A's file with `200 OK`, `content-type: image/png`, `content-length: 405`.

The first request/response pair and the returned image are attached (`cross-tenant-object-B-reads-A.png`, a 120×120 PNG).

## Proof that the signer accepts arbitrary keys

To show this is not limited to object IDs that exist in the database, I signed a key that does not exist:

```graphql
query($u:String!){ getSignedUrl(uri:$u) }
# { "u": "test/a.txt" }
```

Fetching the returned URL produces:

```
HTTP/2 404
<Error><Code>NoSuchKey</Code><Message>The specified key does not exist.</Message>
<Details>No such object: rs-upload-staging/test/a.txt</Details></Error>
```

`NoSuchKey` rather than `SignatureDoesNotMatch` confirms the server generated a **valid signature for an arbitrary, caller-chosen key**. The same primitive applies to any object in the bucket.

## Supporting observations

- `file(id:)` and `files(ids:)` also return another tenant's file metadata (`uri`, `filename`) without an ownership check, which makes the object URI needed for `getSignedUrl` discoverable from a file ID. For example, as B: `file(id: "206c430c-…")` returned A's `uri`/`filename`.
- By contrast, `user(id:)` is correctly scoped and returns `USER_NOT_FOUND` for another tenant's user, which suggests the file/signing path is the unintended exception rather than the intended design.

## Impact

Any authenticated Inspectorio user can read other organizations' uploaded files — profile images, report exports/PDFs, assessment attachments and e-signature documents — once the storage URI or file ID is known. In a multi-tenant compliance platform, those documents can contain confidential audit evidence and personal data, so this is a cross-tenant confidentiality breach rather than a single-object access issue.

## Suggested remediation

- In `getSignedUrl`, authorize the requested object: require the URI to resolve to a `File` record owned by the caller's organization (e.g., enforce the `organization_<orgId>/` prefix and check the record's owner) and reject everything else.
- Do not sign arbitrary or non-existent keys; sign only server-issued file records.
- Scope `file(id:)` / `files(ids:)` to the caller's organization, as `user(id:)` already is.

## A note on scope

I understand the program lists "IDOR vulnerabilities" as out of scope, and I want to be transparent: the primitive is an object-key authorization bypass, which is adjacent to IDOR. I'm reporting it under the "Arbitrary File Read" class because the signing service accepts **arbitrary storage keys** (including keys with no database record) and the impact is reading another tenant's stored documents, not merely accessing an object ID. If your team considers it out of scope, I completely understand — I'd appreciate a brief note either way so I can calibrate future submissions.

Thank you for your time and for running the program. I'm happy to provide full request/response logs, re-test after a fix, or answer any questions.

Best regards,
gt57
