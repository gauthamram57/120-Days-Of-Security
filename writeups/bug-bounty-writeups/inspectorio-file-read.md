# Inspectorio (RISE) — Cross-Tenant Arbitrary File Read via Unscoped Signing

**Program:** Inspectorio (RISE)  
**Platform:** HackerOne  
**Class:** Arbitrary File Read / Cross-Tenant Object Signing (CWE-862)  
**Severity:** Medium — CVSS 3.1 6.5 (`AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N`)  
**Status:** Duplicate

---

## Summary

The RISE GraphQL API exposes a `getSignedUrl(uri: String!)` query that mints a valid Google Cloud Storage signed URL for **any** object key in the shared storage bucket. The resolver did not verify that the requested object belonged to the caller's organization or corresponded to a file record the caller could access.

Any authenticated user could therefore obtain a working download URL for another tenant's uploaded file and read its contents. The file metadata queries behaved the same way and returned other tenants' file metadata (including object URI and filename) for arbitrary file IDs, making the keys needed for `getSignedUrl` discoverable.

By contrast, `user(id:)` was correctly scoped and returned `USER_NOT_FOUND` for another tenant's user id, showing the file/signing path was the unintended outlier.

## Background

Inspectorio RISE is a multi-tenant compliance/assessment platform. Uploaded files live in a shared GCS bucket with keys prefixed by the owning organization (e.g. `organization_<orgId>/...`). Clients obtain temporary signed URLs through a GraphQL query and then fetch the object from the file delivery host.

Signed URLs are a capability: whoever holds a valid signed URL can download the object until it expires. Therefore the signing service is an authorization boundary and must only sign objects the caller is authorized to read.

## Root Cause

- `getSignedUrl(uri)` took a raw object key from the caller and signed it without resolving it to a `File` record or checking the organization prefix against the caller's organization.
- `file(id:)` and `files(ids:)` returned file metadata for arbitrary IDs without filtering by the caller's organization.
- `user(id:)` was properly tenant-scoped, confirming the platform generally relies on tenant isolation but missed it on the file subsystem.

## How It Was Found

1. Reviewed the GraphQL schema and identified file-related queries and the signing query used by the file upload/delivery flow.
2. Registered two self-owned RISE accounts in two separate organizations via the program's own signup flow (Account A = victim tenant, Account B = attacker tenant).
3. As B, requested a signed URL for a random/non-existent key to test whether the signer signed arbitrary keys.
4. Fetched the returned URL: the storage returned `NoSuchKey` (not `SignatureDoesNotMatch`), proving the server produced a genuinely valid signature for a caller-chosen key.
5. Using B's session, fetched A's file ID via `file(id:)`, which returned A's object URI and filename.
6. Requested `getSignedUrl` for A's object URI as B, then fetched the signed URL — the object was returned with `200 OK`.
7. Confirmed `user(id:)` for A as B returned `USER_NOT_FOUND` as a control.
8. Cleaned up/used only the two self-owned test tenants; no real customer data was accessed.

## Reproduction (Redacted)

Both accounts were self-created through the program's signup, in two different organizations.

### 1. Arbitrary key signing

As B:

```graphql
query($u: String!) { getSignedUrl(uri: $u) }
# variables: {"u": "test/a.txt"}
```

Response: valid signed URL for the shared delivery host. Fetching it returned:

```
HTTP/2 404
<Error><Code>NoSuchKey</Code><Message>The specified key does not exist.</Message></Error>
```

`NoSuchKey` rather than `SignatureDoesNotMatch` proves the signature was valid for an arbitrary, caller-chosen object key.

### 2. Cross-tenant metadata and file read

As B:

```graphql
query($id: UUID!) { file(id: $id) { id uri filename } }
# variables: {"id": "<A's file id>"}
```

Response included A's organization-prefixed `uri` and filename.

Then as B:

```graphql
query($u: String!) { getSignedUrl(uri: $u) }
# variables: {"u": "<A's object URI>"}
```

Fetching the signed URL returned `200 OK` with A's file (content type/image, expected length).

### 3. Control

As B, querying A's user id via `user(id:)` returned `User not found` / `USER_NOT_FOUND`, confirming user objects were correctly tenant-scoped.

## Why This Is Arbitrary File Read (Not Just an IDOR)

- The signing primitive accepts **any** object key, including a non-existent key with no database record — it is a signing oracle for the bucket, not just access to an object ID the caller guessed.
- The metadata query makes any file ID convertible into the storage URI, so file IDs from shared links, exports, emails or support threads become downloadable documents.
- Cross-tenant read was demonstrated with two owned organizations.

The program listed "IDOR vulnerabilities" as out of scope but pays for "Arbitrary File Read"; the report was framed around the storage-signing authorization flaw and cross-tenant document confidentiality. Triage marked it duplicate.

## Impact

Any authenticated Inspectorio user could read other organizations' uploaded files — profile images, report exports/PDFs, assessment attachments and e-signature documents — once the object URI or a file ID was known. In a multi-tenant compliance platform those documents can contain confidential audit evidence and personal data, making this a cross-tenant confidentiality breach rather than a single-object access issue.

## Recommended Fix

- In `getSignedUrl`, authorize the requested object: require the URI to resolve to a `File` record owned by the caller's organization (enforce the organization prefix and the record owner) and reject everything else.
- Do not sign arbitrary or non-existent keys; sign only server-issued file records.
- Scope `file(id:)` and `files(ids:)` to the caller's organization, as `user(id:)` already is.
- Consider per-tenant buckets or prefix-scoped credentials/signing policies so a signing bug cannot cross tenant boundaries.

## Lessons / Defensive Notes

- When a service mints signed URLs, the signing endpoint is an authorization boundary; test whether it accepts arbitrary keys and use `NoSuchKey` vs `SignatureDoesNotMatch` to distinguish signing from storage errors.
- Check metadata endpoints for the same tenant-isolation gaps as file content endpoints.
- Self-owned multi-tenant test accounts are the clean way to prove cross-tenant issues.

> **Redacted:** exact hostnames, bucket name, organization/user identifiers, test emails, file keys/filenames, request/response evidence and report metadata. Status: duplicate.
