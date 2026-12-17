# AS Watson (Superdrug / Savers) — Unauthenticated Configuration Disclosure

**Program:** AS Watson (Superdrug / Savers)  
**Platform:** Intigriti  
**Class:** Broken Access Control / Unauthenticated Configuration Disclosure  
**Status:** Validated — redacted writeup

## Summary

An API configuration endpoint documented as requiring OAuth responded to unauthenticated requests and returned the full site configuration. The response exposed third-party API credentials, internal and cross-brand infrastructure hostnames, and environment details. Other API endpoints returned `401`, showing the rest of the API was protected and this endpoint was the authorization outlier.

The endpoint was identified from the public API specification and confirmed with unauthenticated requests; no cookies or tokens were used.

## Impact

- Unauthenticated disclosure of site configuration and secrets.
- Exposure of internal/cross-brand infrastructure and third-party API keys.
- Potential follow-on abuse of disclosed credentials and internal hosts.

## Remediation

Enforce the documented OAuth requirements on the configuration endpoint and avoid returning secret values or internal infrastructure details to unauthenticated callers.

> **Redacted:** target hostnames, endpoint paths, key names and values, internal hosts, request headers, response bodies, and evidence details.
