# OWASP API Security Top 10 Testing Guide

Modern distributed architectures and mobile backends rely heavily on REST and GraphQL APIs. This guide outlines top attack vectors and testing methodologies for API security assessments.

---

## 1. High-Impact API Vulnerability Vectors

### API1:2023 Broken Object Level Authorization (BOLA / IDOR)
- **Vulnerability:** Endpoints accept user-supplied object IDs (e.g., `/api/v1/users/{user_id}/billing`) without validating that the authenticated session owns the requested resource.
- **Testing Methodology:**
  1. Authenticate as User A and capture request to `/api/v1/documents/1004`.
  2. Authenticate as User B (different tenant/user).
  3. Replay request using User B's auth token with ID `1004`. If data is returned, BOLA is confirmed.

### API2:2023 Broken Authentication
- **Vulnerability:** Weak credential handling, lack of brute force / rate limiting on password reset, or improperly validated JWT tokens (algorithm manipulation `none`, signature stripping, weak HMAC secrets).
- **Testing Methodology:**
  - Verify if JWT signing keys can be bruteforced with `hashcat` or `jwt-tool`.
  - Check for session invalidation on password change or logout.

### API3:2023 Broken Object Property Level Authorization
- **Vulnerability:** Endpoints expose sensitive internal fields in responses (Excessive Data Exposure) or allow clients to manipulate protected object properties during creation/update (Mass Assignment).
- **Example:** Submitting `{"role": "admin", "is_verified": true}` during profile update to `/api/v1/users/profile`.

### API5:2023 Broken Function Level Authorization (BFLA)
- **Vulnerability:** Standard users invoking administrative endpoints by altering HTTP verbs or endpoints (e.g., `POST /api/v1/admin/users/delete` without admin role enforcement).

---

## 2. API Security Testing Tooling

- **Burp Suite:** Autorize extension (automated authorization matrix testing).
- **Postman / Newman:** Automated regression testing for authorization assertions.
- **Kiterunner:** High-performance content discovery tool specifically tuned for API endpoints and routes.
  ```bash
  kr scan https://api.target.com/ -w routes-large.kite
  ```
