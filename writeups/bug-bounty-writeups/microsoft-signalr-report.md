# Microsoft .NET — SignalR Token-Binding Bypass / Identity Spoofing

**Program:** Microsoft .NET / ASP.NET Core SignalR  
**Platform:** MSRC  
**Class:** Security Feature Bypass / Elevation of Privilege (CWE-863)  
**Status:** In process (MSRC)  
**Severity claimed:** High — CVSS 3.1 8.1 (`AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:H`)

---

## Summary

SignalR negotiates a `connectionToken` for each connection. The November 2026 security fix for a SignalR connection-hijacking vulnerability binds a connection to the user identity on its **first** transport request. After the victim establishes a transport, the connection's negotiated-identity snapshot is cleared and the check that compares the request principal with the connection's user no longer runs.

As a result, on an affected supported .NET release, a request that holds a victim's `connectionToken` can POST a SignalR Hub message **anonymously** and have Hub methods execute with the victim's `Context.User` / identity. The originally published crafted-link attack vector (attacker negotiates, victim completes the first transport) was blocked; this report covered the residual token-based path.

## Background

SignalR connections start with a negotiate request that returns a `connectionToken`. Subsequent transports (WebSockets, Server-Sent Events, long polling) present that token in the query string. A security fix added logic to bind the connection to the identity that negotiated it so another user cannot take over a connection just by knowing the token.

The fix stored a snapshot of the negotiated user and compared it against the caller on later requests. However, the snapshot was released after the first transport became associated with the connection, and the fallback check used when no snapshot exists returned `true` (allow) rather than checking the current principal against the connection's stored user.

## Root Cause (Conceptual)

In the connection context:

```csharp
internal bool IsUserAssociatedWithConnection(ClaimsPrincipal user)
{
    lock (_userLock)
    {
        if (!_hasNegotiatedUser)
        {
            return true;   // after the first transport, identity check is skipped
        }
        return UserIdentitySnapshot.Matches(
            _negotiatedUserIdentity, UserIdentitySnapshot.Capture(user));
    }
}
```

The first transport sets the connection's user and calls `SetUserAndReleaseNegotiatedUser`, clearing the negotiated snapshot. On later requests the snapshot is absent, so the helper returns `true` and accepts whoever presents the connection token — regardless of whether the request is anonymous or belongs to a different authenticated principal.

## Affected / Fixed Versions (as tested)

| Runtime | Behavior |
|---|---|
| .NET 10.0.15 (supported LTS, latest patch at submission) | Vulnerable: anonymous POST with victim token executes Hub method as victim |
| .NET 11.0.0 | Fixed: returns `403` for the same request |
| .NET 8.0.34 / 9.0.23 | Same residual behavior but both were end-of-support/out of scope |

The report was submitted for the supported .NET 10.0.15 release only.

## Reproduction Outline (Redacted)

1. Victim negotiates a SignalR connection as a normal authenticated user and establishes a transport. The connection has a `connectionToken` and its Hub methods return `Context.User` (e.g. a `whoami` method).
2. As an anonymous (or different) caller holding the victim's `connectionToken`, send a SignalR Hub handshake and invocation to the Hub endpoint with the token in the query string.
3. **Observed:** the Hub executes the invocation with the victim's identity (`Context.User` is the victim).
4. **Control A:** the originally published crafted-link vector (attacker negotiates, victim uses the attacker's token for the first transport) returns `403 The user associated with this connection changed.` — blocked.
5. **Control B:** the same post-transport invocation on .NET 11.0.0 returns `403`.
6. **Control C:** requests without the victim token do not authenticate as the victim.

A live test matrix was produced against each affected version, showing the difference between first-transport requests, post-transport anonymous requests, and cross-user requests.

## Impact

Whoever holds the victim's `connectionToken` can invoke Hub methods as the victim after the victim connects, inheriting the victim's application identity and permissions. Depending on the Hub, this can expose reads, writes, privileged operations, or Blazor Server circuit actions. The framework-level identity bypass was demonstrated with a minimal Hub returning the current user's name.

The precondition is obtaining the victim's `connectionToken`; no token-theft chain was claimed in this report. The token is the bearer secret the identity-binding fix is meant to protect, so the incomplete check defeats the security boundary of the fix itself.

## Why High (Not Critical)

The original CVE was rated more severely because of its crafted-link vector (no token preconditions). Here the default crafted-link attack is blocked; the residual requires possession of the victim's connection token. Hence `AC:H` and CVSS 8.1 rather than the original 9.0.

## Recommended Fix

- Do not return `true` when the negotiated-user snapshot has been released. When no snapshot exists, compare the request principal to the connection's stored `User` (or reject a request whose principal differs from the connection user).
- Keep the identity association check active for every request, not only for the first transport.
- Add a regression test that after a connection's first transport, an anonymous or different-user request presenting the same connection token is rejected.
- Audit release-branch tests that codify the "allow after first transport" behavior.

## Timeline / Status

- Reported to MSRC as a supported-release incomplete-fix variant; AI pre-review reported no issues.
- Status: **In process** with MSRC.

> **Redacted:** case ID/URL, exact submission metadata, attachments and full request/response captures.
