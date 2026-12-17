# Microsoft .NET — MapStaticAssets Runtime Fallback Authorization Bypass

**Program:** Microsoft .NET / ASP.NET Core StaticAssets  
**Platform:** MSRC  
**Class:** Security Feature Bypass / Unauthenticated Static Asset Read (CWE-863)  
**Status:** In process (MSRC)  
**Severity claimed:** High — CVSS 3.1 7.5 (`AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N`)

---

## Summary

`MapStaticAssets()` registers two sets of endpoints over the web root:

1. endpoints generated from the build-time static assets manifest, and
2. a runtime fallback endpoint (`{**path:file}`) for files that are not in the manifest.

On an affected .NET release, builder conventions added to the return value of `MapStaticAssets()` — including `RequireAuthorization()` — were applied only to the manifest endpoints. The runtime fallback endpoint never received them. A file created in the web root **after the build** was therefore served without authentication even though the application called `MapStaticAssets().RequireAuthorization()`.

A post-submission correction showed that when the test is done correctly (the file is created after build), both the supported .NET 10 and .NET 11 releases were affected — the earlier "11.0.0 returns 401" observation was a build-time asset included in the manifest, not the runtime fallback.

## Background

`MapStaticAssets` is the endpoint-routing-based static asset pipeline introduced in recent ASP.NET Core versions. At build time, a manifest of static web assets is generated and mapped to endpoints. When running from build output, a default fallback endpoint handles files found at runtime that were not part of the manifest (for example files generated/uploaded after build). That fallback is enabled by default unless explicitly disabled.

`RequireAuthorization()` is an endpoint convention used throughout ASP.NET Core to enforce authentication/authorization on mapped endpoints. Users reasonably expect conventions applied to `MapStaticAssets()` to cover all endpoints created by that call.

## Root Cause

Builder conventions (such as authorization metadata) are added to the endpoint builder returned by `MapStaticAssets()`. The implementation attached them only to the manifest-derived endpoints and omitted the runtime fallback endpoint. When a request hits a runtime file, it matches the fallback endpoint, which has no authorization metadata, so the request is served anonymously.

## Reproduction (Minimal App)

```csharp
builder.Services.AddAuthentication("Test")
    .AddScheme<AuthenticationSchemeOptions, TestAuthHandler>("Test", null);
builder.Services.AddAuthorization();

var app = builder.Build();
app.UseAuthentication();
app.UseAuthorization();
app.MapStaticAssets().RequireAuthorization();
app.Run();
```

1. Put a file such as `wwwroot/app.js` in the project so it exists at build time (manifest asset).
2. Build and run the app.
3. After build, create another file in the web root, e.g. `wwwroot/runtime.txt` (models a runtime-generated/uploaded asset).
4. `GET /app.js` without credentials → `401` (manifest endpoint; control).
5. `GET /runtime.txt` without credentials → **`200`** with the file contents (runtime fallback bypass).
6. On a fixed build, `GET /runtime.txt` without credentials → `401`.

The corrected matrix verified with a post-build `runtime.txt`:

| Request | .NET 10.0.15 | .NET 11.0.0 |
|---|---|---|
| Manifest asset `/app.js`, no auth | 401 | 401 |
| Manifest asset `/app.js`, authenticated | 200 | 200 |
| Runtime file `/runtime.txt`, no auth | **200** | **200** |
| Runtime file `/runtime.txt`, authenticated | 200 | 200 |

The app exposed a `/version` endpoint to confirm which runtime was actually running.

## Impact

An unauthenticated attacker can read a static asset that the application intended to protect with `RequireAuthorization()` — for example per-tenant documents, generated reports, uploaded files, or internal assets written under the web root at runtime.

The only prerequisite is that the file is not present in the build-time manifest (i.e. it was created/uploaded after build) and the default runtime fallback remains enabled. Many apps serve user-uploaded or generated content from a web-root-adjacent path via this pipeline.

## Known Disclosure and Correction

The underlying issue was already public in the ASP.NET Core repository (issue about builder conventions not applied to the runtime fallback, with an open fix PR). The report was submitted for the supported servicing gap and demonstration of the unauthenticated read. After submission, the reporter re-tested with a file created strictly after build, discovered the earlier 11.0.0 result was a manifest artifact, and posted a correction with an updated matrix, a verifier script and proof of runtime versions.

## Recommended Fix

- Apply builder conventions (including authorization) to the runtime fallback endpoint as well as manifest endpoints.
- Alternatively, disable the runtime fallback by default when authorization is required, or require explicit opt-in for fallback serving of runtime files.
- Add tests verifying that a post-build file under the web root returns the same auth challenge as a manifest asset when `RequireAuthorization()` is applied.

## Timeline / Status

- Submitted to MSRC with repro app, raw request/response evidence and a version matrix; AI pre-review reported no issues.
- Correction posted after re-testing with runtime-created files.
- Status: **In process** with MSRC.

> **Redacted:** case ID/URL, exact link references, submission metadata and attachment captures.
