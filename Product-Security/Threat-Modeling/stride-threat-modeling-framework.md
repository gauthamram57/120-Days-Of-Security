# STRIDE Threat Modeling Framework & Architecture Review

Threat modeling is a foundational proactive activity in Product Security to identify architectural flaws before code is deployed.

---

## 1. The STRIDE Model

| Threat | Property Violated | Definition | Example Countermeasures |
| :--- | :--- | :--- | :--- |
| **Spoofing** | Authenticity | Impersonating another person, service, or system identity | Multi-Factor Authentication (MFA), Mutual TLS (mTLS), cryptographic signatures |
| **Tampering** | Integrity | Unauthorized modification of data at rest or in transit | TLS 1.3 encryption, HMAC verification, digital signatures, read-only filesystems |
| **Repudiation** | Non-Repudiation | An entity performing an action while denying responsibility | Immutable audit logs, centralized append-only logging (CloudTrail, SIEM) |
| **Information Disclosure** | Confidentiality | Exposing confidential data to unauthorized entities | End-to-end encryption, Secrets Manager, data masking, strict RBAC |
| **Denial of Service** | Availability | Exhausting resources to deny access to authorized users | Rate limiting, Cloudflare/AWS Shield DDoS protection, timeouts, queue limits |
| **Elevation of Privilege** | Authorization | Gaining unauthorized access rights or capabilities | Principle of Least Privilege, robust authorization checks at every layer |

---

## 2. Threat Modeling Process: 4 Key Questions

1. **What are we building?**
   - Create a Data Flow Diagram (DFD) identifying Trust Boundaries, Processes, Data Stores, and External Entities.

2. **What can go wrong?**
   - Apply STRIDE systematically to each trust boundary crossing and data element.

3. **What are we going to do about it?**
   - Define technical mitigations, architectural refactors, or accept residual risk with documented justification.

4. **Did we do a good enough job?**
   - Validate mitigations via penetration testing, static analysis, and code review.
