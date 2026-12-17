# Microsoft .NET — MapStaticAssets Authorization Bypass

**Program:** Microsoft .NET / ASP.NET Core StaticAssets  
**Platform:** MSRC  
**Class:** Security Feature Bypass / Unauthenticated Static Asset Read (CWE-863)  
**Status:** Submitted — awaiting triage (post-submission correction posted)  
**Severity claimed:** High (CVSS 7.5)

## Summary

The `MapStaticAssets` runtime fallback did not inherit builder conventions such as `RequireAuthorization()`. A file placed in the web root after build was served without authentication, while a build-time asset correctly returned `401`, demonstrating an authorization bypass for runtime-generated or uploaded files. A post-submission correction noted that both supported releases were affected when the file is created after build.

- **Impact:** unauthenticated read of static assets the application intended to protect (e.g. per-tenant documents, generated reports, uploaded files).

> **Redacted:** exact versions, endpoint paths, code snippets, request/response evidence, case ID, and attachments.
