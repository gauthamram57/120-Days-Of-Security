# Whatnot — IDOR on Cancelled Livestreams

**Program:** Whatnot  
**Platform:** HackerOne  
**Class:** IDOR / Broken Object-Level Authorization  
**Severity:** Medium  
**Status:** Submitted — new/open (private)

## Summary

A seller-hub GraphQL field accepted an arbitrary seller identifier and returned that seller's non-public cancelled livestreams to any authenticated user. The exposed data included livestream identifiers, titles, scheduled start times, thumbnails and descriptions. These shows were not listed on the seller's public profile.

Ownership checks were enforced on other sensitive seller resolvers, but not on this one.

- **Impact:** any authenticated user could enumerate another seller's non-public cancelled livestream metadata.

> **Redacted:** target hostnames, endpoint paths, operation and field names, identifiers, headers, reproduction steps, and evidence details.
