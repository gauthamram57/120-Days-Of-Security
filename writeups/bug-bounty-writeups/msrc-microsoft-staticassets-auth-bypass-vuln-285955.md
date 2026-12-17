# Microsoft .NET Bounty — VULN-285955

**Platform:** MSRC (Microsoft Bug Bounty Program)  
**Case:** [VULN-285955](https://msrc.microsoft.com/report/vulnerability/VULN-285955)  
**Submitted:** 2026-12-06 3:24 PM  
**Status:** Submitted — awaiting MSRC triage (correction posted 2026-12-06 3:42 PM)  
**Product:** .NET 10.0.15 and 11.0.0 (ASP.NET Core `MapStaticAssets` runtime fallback)  
**Known issue:** dotnet/aspnetcore#69754 · fix PR #69960  
**Severity claimed:** High — CVSS 3.1 `AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N` (7.5)

> **Post-submission correction:** the originally submitted report said 11.0.0 applies the
> authorization. That is wrong — 11.0.0 is also vulnerable when the runtime file is created after
> build (the true fallback). See the correction section at the end.

---

> **POST-SUBMISSION CORRECTION:** see `CORRECTION.md`. The "11.0.0 applies the authorization / returns 401" statement below is **wrong**: 11.0.0 is also vulnerable when the runtime file is created after build (the true fallback). Both 10.0.15 and 11.0.0 are affected.

# MapStaticAssets runtime fallback bypasses RequireAuthorization in .NET 10.0.15

**Title:** MapStaticAssets runtime fallback bypasses RequireAuthorization in .NET 10.0.15 (unauthenticated static asset read)

**Product:** .NET / ASP.NET Core
**Version:** 10.0.15 (latest installed 10.0 patch). **Fixed in 11.0.0.**
**Component:** `Microsoft.AspNetCore.StaticAssets` / `MapStaticAssets` runtime fallback
**Class:** CWE-863 Incorrect Authorization / security feature bypass

## Summary

`MapStaticAssets()` registers two endpoint sets over the same web root:

1. endpoints generated from the build-time static assets manifest, and
2. a runtime fallback `{**path:file}` endpoint for files that are not in the manifest
   (enabled by default when running from build output unless
   `DisableStaticAssetNotFoundRuntimeFallback = true`).

On 10.0.15, conventions added to the builder returned by `MapStaticAssets()` — including
`RequireAuthorization()` — are applied only to the manifest endpoints. The runtime fallback never
receives them. A file added to the web root after build is therefore served **without
authentication**, even though the app applied `RequireAuthorization()` to `MapStaticAssets()`.

11.0.0 applies the authorization and returns 401 for the same request.

## Steps to reproduce

1. Minimal app:
   ```csharp
   builder.Services.AddAuthentication("Test").AddScheme<AuthenticationSchemeOptions, TestAuthHandler>("Test", null);
   builder.Services.AddAuthorization();
   var app = builder.Build();
   app.UseAuthentication();
   app.UseAuthorization();
   app.MapStaticAssets().RequireAuthorization();
   app.Run();
   ```
   `wwwroot/app.js` exists at build time (manifest). After build, create `wwwroot/runtime.txt`
   (not in the manifest; this models a runtime-generated/uploaded asset or a new file).
2. `GET /app.js` with no credentials → **401** (manifest endpoint, control).
3. `GET /runtime.txt` with no credentials → **200 `RUNTIME`** (runtime fallback; the bypass).
4. On 11.0.0, `GET /runtime.txt` with no credentials → **401**.

## Impact

An unauthenticated attacker can read a static asset the application intended to protect with
`RequireAuthorization()` — e.g. per-tenant documents, generated reports, uploaded files, internal
assets written to the web root at runtime. The default fallback is enabled, so the only app
prerequisite is that a file not present in the build manifest exists under the web root.

## Evidence

- `evidence/evidence.txt` — raw requests/responses for 10.0.15 and 11.0.0.
- `poc/` — app source and test auth handler.
- Live matrix: `/app.js` 401 both; `/runtime.txt` **200** on 10.0.15, **401** on 11.0.0.

## Known-disclosure

The underlying issue is public: `dotnet/aspnetcore#69754` ("MapStaticAssets: builder conventions
(e.g. RequireAuthorization) are not applied to the runtime fallback endpoint"), fix PR `#69960`.
11.0.0 contains the fix; the latest 10.0 patch still does not. This report is the **10.0.15
servicing-gap** case for a supported LTS runtime, with the unauthenticated-read impact demonstrated.

## CVSS 3.1

`AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N` — 7.5 High (asset content sensitive; no auth required).
If the asset is non-sensitive, `C:L` → 5.3 Moderate.


---

# CORRECTION — VULN-285955 version matrix

**Date:** 2026-12-06
**What was wrong:** the submitted report says "11.0.0 applies the authorization and returns 401".
That is **incorrect**.

## Correct matrix (post-build runtime file = true `{**path:file}` fallback)

Verified with `verify_vuln_285955.py`, which prints the runtime version and creates the runtime file
**after** `dotnet build`:

| Request | .NET 10.0.15 | .NET 11.0.0 |
|---|---|---|
| `GET /app.js` — no auth (manifest) | 401 | 401 |
| `GET /app.js` — `X-Auth: 1` | 200 APPJS | 200 APPJS |
| `GET /runtime.txt` — no auth (fallback) | **200 RUNTIME** | **200 RUNTIME** |
| `GET /runtime.txt` — `X-Auth: 1` | 200 RUNTIME | 200 RUNTIME |

Runtime proof: the app's `/version` endpoint returned `.NET 10.0.15` and `.NET 11.0.0`.

## Why the earlier 11.0.0 test was wrong

A file present **at build time** is included in the static web assets **manifest**, and its endpoint
receives the builder conventions (`RequireAuthorization`) — so it returns 401. The bypass is the
**runtime fallback** for files created **after** the build. The earlier `/work/sftest11` had
`runtime.txt` present before its build, so the 401 was the manifest endpoint, not the fallback.

## Consequence

- `#69754` is **not fixed in 11.0.0**; fix PR `#69960` is still open.
- This is **not** a 10.0-only servicing gap. Both supported versions (10.0.15 and 11.0.0) are affected.
- The live impact is unchanged and broader: an app calling `.RequireAuthorization()` on
  `MapStaticAssets()` serves post-build assets without authentication on either runtime.

## Recommended MSRC action

Post a correction on the case (Activity → Reply) with the corrected matrix, the runtime proof, and
the verifier; keep the case open. No withdrawal is needed — the vulnerability is real and current.

## Posted to MSRC (2026-12-06)

- **Attachments added** (3:41 PM): `verify_vuln_285955.py`, `README-vuln-285955-correction.txt`,
  `VULN-285955-poc-matrix-corrected.png` (plus the original `evidence.txt`, `poc.zip`).
- **Correction message posted** in Activity at **3:42 PM** with the corrected matrix, runtime
  versions, root cause, and the attachment list.
- **Withdraw:** the portal has no withdraw/close action. Withdrawal would require a request to MSRC
  through the case message thread (or support); it was not requested because the vulnerability is
  real and current on both runtimes.
