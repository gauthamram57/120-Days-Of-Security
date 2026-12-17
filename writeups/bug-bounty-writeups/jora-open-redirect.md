# Jora — Open Redirect in Help Center Login

**Program:** Jora  
**Platform:** Bugcrowd  
**Class:** Open Redirect → Trusted-Domain File Delivery  
**Status:** Submitted — awaiting PoC follow-up  
**Severity:** P4 suggested (severity escalation requested)

## Summary

The Help Center login endpoint accepts a `return_to` parameter that is not restricted to same-origin paths. Separately, the unauthenticated support request form generates a public attachment URL before a ticket is ever submitted. Chaining both lets an attacker deliver an arbitrary file from Jora's trusted support domain to a signed-in user with no off-domain warning.

- **Impact:** trusted-domain file delivery; links appear to stay entirely on Jora-owned infrastructure.
- **Fix:** restrict `return_to` to relative paths or an allowlist of Help Center paths; gate public attachment links on unsubmitted ticket forms.

> **Redacted:** target hostnames, endpoint paths, parameter values, attachment URLs, reproduction steps, and researcher/test account details.
