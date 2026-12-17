# Inspectorio (RISE) — Cross-Tenant Arbitrary File Read

**Program:** Inspectorio (RISE)  
**Platform:** HackerOne  
**Class:** Arbitrary File Read / Cross-Tenant Object Signing (CWE-862)  
**Severity:** Medium  
**Status:** Submitted — new/open (private)

## Summary

A GraphQL file-signing query minted signed download URLs for arbitrary storage object keys without verifying that the key belonged to the caller's organization or to a file record the caller could access. Any authenticated user could therefore obtain a valid download URL for another tenant's uploaded file. File metadata lookups also returned other tenants' file metadata without ownership checks, making object keys discoverable.

Validated with two self-owned test accounts in separate organizations; no real customer data was accessed.

- **Impact:** cross-tenant read of uploaded files such as profile images, report exports/PDFs, assessment attachments and e-signature documents.

> **Redacted:** target hostnames, endpoint paths, query names, object keys, organization/user identifiers, test emails, storage names, request/response evidence, and report ID.
