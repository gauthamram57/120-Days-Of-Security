# GHOST//TRACE — Case 002: The Forgotten Agent

**Category:** DFIR · AI Security · Threat Modeling
**Difficulty:** Medium-Hard
**Points:** 500

---

## Briefing

A developer workstation was compromised through a browser-based social engineering attack. The affected engineer had access to an internal AI agent deployment platform. Reconstruct the full attack chain — from the initial endpoint compromise through to the AI infrastructure breach — and identify the specific secret that was accessed.

---

## Evidence

| Folder | Collected from |
|---|---|
| `01_endpoint` | Maya's workstation (process log, browser, PowerShell history) |
| `02_network` | the company's DNS server, web proxy and AI gateways |
| `03_ai_platform` | the agent platform (runs, tool calls, model traces) |
| `04_threat_model` | the security team's design documents |
| `05_identity` | the vault and the token system |

---

## Flag Format

```
HQ11{<initial_pid>:<agent_id>:<trust_boundary>:<secret_value>}
```

- `<initial_pid>` — Windows process ID of the initial malicious process
- `<agent_id>` — AI platform agent ID that was abused
- `<trust_boundary>` — trust boundary label crossed (e.g. `TB-X`)
- `<secret_value>` — value of the secret accessed during the breach

Example (wrong values): `HQ11{1234:AG-01:TB-1:EXAMPLE-VALUE}`

Submit at the challenge platform.
