# Acko — Customer Data Exposure via Backend Call-Center Endpoint

**Program:** Acko  
**Class:** Sensitive Data Exposure / Broken Access Control  
**Status:** Duplicate (internal duplicate)

---

## Summary

While enumerating endpoints reachable from the application's frontend and backend traffic, a reference to a backend call-center endpoint was discovered inside an application request. Following that reference revealed an endpoint that returned customer data without adequate authorization or scope checks.

The issue allowed customer information that should only be available to authorized internal call-center workflows to be retrieved by a caller who should not have access to it. Specific request paths, parameters, identifiers and sample records are withheld from this public writeup.

## Background

Modern applications often split customer-facing web/app traffic from internal "backend" services used by support or call-center agents. Links to those backend services sometimes leak into browser/network responses — for example inside configuration objects, API responses, or request payloads sent by the app.

If a backend service relies on network placement or obscurity instead of strong authentication/authorization, finding the link is enough to reach data meant for agents only.

## How It Was Found

The discovery came from systematic endpoint enumeration rather than a targeted guess:

1. Mapped endpoints and requests flowing through the application.
2. Walked through discovered endpoints and inspected responses/requests for references to other backend services.
3. In one request, found a link pointing to a backend call-center service.
4. Followed the link and tested the endpoint directly.
5. Observed that the endpoint returned customer records without proper access control.
6. Verified that the data was live customer information that should not be exposed to this caller, and stopped further access (no bulk collection).

## Reproduction Outline (Redacted)

1. Enumerate reachable endpoints from the application.
2. Inspect a request/response for an internal reference to the call-center backend service.
3. Extract the backend endpoint reference from that request.
4. Request the backend endpoint with the same context/caller that the application uses.
5. **Observed:** the response contains customer data fields that should be restricted to authorized call-center agents.
6. **Expected:** the endpoint should require strong authentication and return only records scoped to the caller/context.

## Why This Matters

- The endpoint is part of an internal call-center workflow, not a public customer feature.
- The link was not documented or advertised; it was only discoverable by reading real application traffic.
- Once the link was found, the backend did not enforce enough authorization to stop data from being returned.
- Customer data exposure can create privacy, regulatory and fraud/identity-theft risk for the program and its customers.

## Impact

- Unauthorized access to customer information (PII) held by the backend call-center service.
- Potential for enumeration if identifiers are guessable/sequential (not tested beyond minimal confirmation).
- Reputational and compliance impact from exposing internal support data outside the intended agent workflow.

Only the minimum data needed to confirm the issue was viewed; no bulk export or retention was performed.

## Recommended Fix

- Enforce authentication and fine-grained authorization on the backend call-center endpoint; do not rely on the service being unlinked/undocumented.
- Scope returned records to the authenticated agent/caller and the specific customer case or request.
- Avoid exposing internal backend links in client responses, configuration objects, or request payloads.
- Add rate limiting, anomaly monitoring, and audit logging for internal endpoints.
- Validate access-control rules with negative tests (unauthenticated, wrong role, wrong tenant/customer).

## Lessons / Defensive Notes

- Endpoint enumeration pays off: backend links frequently leak in requests and responses.
- Internal services should be considered reachable once their URL is known; "hidden link" is not a security control.
- Always demonstrate exposure with a minimal request and avoid pulling more records than needed.

> **Redacted:** exact hostnames, endpoint paths, parameters, identifiers, customer records, request/response evidence and timestamps. Marked by triage as an internal duplicate.
