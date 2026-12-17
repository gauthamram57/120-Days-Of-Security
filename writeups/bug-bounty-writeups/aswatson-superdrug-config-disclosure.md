# AS Watson (Superdrug / Savers) — Unauthenticated Configuration Disclosure

**Program:** AS Watson (Superdrug / Savers)  
**Platform:** Intigriti  
**Class:** Broken Access Control / Unauthenticated Configuration Disclosure  
**Status:** Submitted — Duplicate

---

## Summary

An API configuration endpoint documented in the public OpenAPI specification as requiring OAuth2 responded to unauthenticated requests with `200` and returned the full site configuration. The response contained hundreds of configuration keys, including third-party payment/review/maps credentials, internal and cross-brand infrastructure hostnames, and environment details.

The rest of the API was protected — control endpoints returned `401 AuthorizationDeniedError` — showing this endpoint was the authorization outlier rather than a globally open API.

## Background

The mobile/web storefront runs on a SAP Commerce Cloud (Hybris OCC) style API. The API documentation is intentionally public and linked from the program scope, so discovering endpoints from it was within normal testing.

The configuration endpoint is documented as protected by OAuth2 (`oauth2_client_credentials` with extended scope, or authorization-code flow). However, the gateway did not enforce those requirements for the configurations resource.

## How It Was Found

1. Downloaded/read the public OpenAPI specification and flattened its operations for testing.
2. Sent unauthenticated GET requests across the documented operations (no cookies, no bearer token).
3. Observed that most protected endpoints returned `401`, but the configuration endpoints returned `200` with a large JSON body.
4. Verified the response differed by storefront brand/base-site and confirmed that both all-configuration and arbitrary single-key lookups worked.
5. Recorded a status/length matrix with controlled endpoints to prove the rest of the API was authentically protected.
6. Ran a separate IDOR check with two self-registered storefront accounts against user/address/order/cart paths; all cross-user requests returned `403`, confirming the configuration disclosure was the real issue.

## Reproduction (Redacted)

1. Fetch the public API description and locate the configuration operations (`GET /api/v2/<baseSiteId>/configurations` and `/configurations/group`).
2. Send the request without any authentication:

   ```
   GET /api/v2/<baseSiteId>/configurations/group
   (no Authorization header, no cookies)
   ```

3. **Observed:** `200 OK`, JSON array of all site configuration entries (~50 KB, ~700 properties for each brand tested).
4. Single-key reads also worked, e.g. `?key=<configuration-key>`, returning the key's value.
5. Control request to a protected resource on the same API: `401 AuthorizationDeniedError`.
6. Repeat on other in-scope hosts/base sites (web API host, mobile API host, sister brand host) — same unauthenticated disclosure.

## What Was Exposed

The dump contained several categories of sensitive configuration (values redacted here):

- **Third-party credentials/keys:** live payment-provider client IDs/API keys, gift/loyalty/review service keys, maps API keys, and existence of other provider keys (200 vs 404 key lookup oracle).
- **Internal and cross-brand infrastructure:** backend API URLs, SAP CCv2 hosts, production and internal dev hostnames across multiple group brands and countries.
- **Environment/site settings:** feature flags, integration endpoints, site configuration for multiple storefronts.

Note: the API documentation being public was not itself a finding (the program links it). The issue is the authorization bypass on the configuration endpoint and the non-public data it returned.

## Controls / Scope Notes

- Unauthenticated sweep of all documented GET operations showed the vast majority were not readable: many returned `401`, WAF `403`, or validation `400`; only public catalog/CMS data and the configuration endpoints returned `200`.
- No authentication tokens were sent for the disclosure; `credentials: omit` in the browser, no cookies.
- Program exclusions listed "API key leakage used for insensitive activities/actions"; the report was therefore framed around the authorization bypass and internal infrastructure disclosure rather than only "keys leaked".
- Two self-owned accounts were used for IDOR tests. Cross-account user/address/order/cart requests were denied even when the owner explicitly supplied their own user ID (the API only accepts `users/current`), so no IDOR was reported.

## Impact

- Unauthenticated disclosure of production configuration for multiple retail brands.
- Exposure of payment and third-party API credentials, internal hostnames, and cross-brand infrastructure, which could aid targeted attacks, credential abuse, or lateral/follow-on testing.
- Demonstrates an authorization inconsistency at the API gateway for resources documented as OAuth-protected.

## Recommended Fix

- Enforce the documented OAuth2 requirements on the configuration endpoints and the API gateway consistently across all base sites/hosts.
- Restrict configuration responses to the fields needed by the calling client; never expose server-side secrets, integration keys, or internal URLs to public clients.
- Rotate any production keys that were exposed and review gateway route/authorization coverage for similar backend-only resources.
- Add automated authorization tests comparing anonymous access results with the documented security scheme.

## Lessons / Defensive Notes

- Public API specs are an excellent map: sweep documented operations with and without auth and compare status/body size.
- The most interesting findings are often endpoints that "should" be protected but return different status codes from their neighbours.
- Frame impact around what was actually exposed and keep a control endpoint to prove the rest of the API is protected.

> **Redacted:** exact hostnames, endpoint paths beyond generic configuration routes, configuration keys/values, credential fragments, internal hostnames, request headers, response bodies, and evidence captures. Status: duplicate.
