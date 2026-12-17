# Microsoft .NET — SignalR Identity Binding Bypass

**Program:** Microsoft .NET / ASP.NET Core SignalR  
**Platform:** MSRC  
**Class:** Security Feature Bypass / Elevation of Privilege (CWE-863)  
**Status:** Submitted — awaiting triage  
**Severity claimed:** High (CVSS 8.1)

## Summary

An incomplete fix in a supported .NET release leaves SignalR identity binding insufficient after the first transport is established. An anonymous caller who holds a victim's connection token can submit a Hub invocation that executes with the victim's identity and permissions. The original crafted-link attack vector was blocked; this report covered the residual token-based path.

- **Precondition:** attacker must obtain the victim's connection token.
- **Impact:** Hub methods, reads, writes and privileged operations execute as the victim, depending on the Hub.

> **Redacted:** exact versions, source file paths, code snippets, request/response reproduction steps, case ID, and attachments.
