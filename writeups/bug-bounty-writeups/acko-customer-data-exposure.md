# Acko — Customer Data Exposure via Backend Call-Center Endpoint

**Program:** Acko  
**Class:** Sensitive Data Exposure / Broken Access Control  
**Status:** Duplicate (internal duplicate)

## Summary

While enumerating endpoints exposed by the application, a link to a backend call-center endpoint was found inside a request. Following that reference showed the backend endpoint returned customer data without adequate authorization or scope validation.

## How it was found

1. Enumerated endpoints and requests reachable from the application.
2. Observed a link to the backend call-center endpoint inside one of the requests.
3. Followed the reference and tested access controls on the backend endpoint.
4. Confirmed the endpoint exposed customer data that should not have been accessible.

## Impact

Unauthorized exposure of customer information (PII) from a backend call-center service, creating privacy and regulatory risk.

## Remediation

Enforce authentication and authorization on the backend call-center endpoint, scope responses to the caller's authorized records, avoid leaking internal endpoint links in responses, and add monitoring/rate limiting.

> **Redacted:** hostnames, endpoint paths, request parameters, identifiers, sample customer records, and request/response evidence.
