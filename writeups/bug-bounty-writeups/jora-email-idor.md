# Jora — Email Alert IDOR / Broken Access Control

**Program:** Jora  
**Platform:** Bugcrowd  
**Class:** Broken Access Control / IDOR (capability token)  
**Status:** Bugcrowd draft — blocked pending review

## Summary

Job alert management is keyed only by an alert token, which is embedded in alert and unsubscribe links. The token is not bound to the authenticated account, and the same token also works without authentication on public routes.

A holder of another subscriber's alert token can:

- Read the subscriber's email address and job-search criteria (keywords, location, radius, frequency) without logging in.
- Modify the alert's keywords, location, frequency and other fields.
- Change the alert's recipient email address without verification.
- Pause or edit the alert through the logged-in account routes as another user.

## Impact

- **Confidentiality:** disclosure of email address and job-search preferences.
- **Integrity:** unauthorized modification or pausing of another user's alert.
- **Email redirection:** future alert emails can be redirected to an unverified address.

> **Redacted:** alert tokens, email addresses, endpoint paths, request parameters, reproduction steps, and evidence details.
