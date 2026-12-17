# The Forgotten Agent — TCS HackQuest 11 (500 pts)

**Category:** DFIR · AI Security · Threat Modeling  
**Flag:** `HQ11{48459:AG-03:TB-2:MSK-2024-PROD-3433dcb4}`

## Overview

The case was a nested ZIP with endpoint, network, AI-platform and Vault logs. The small files gave the story before the big logs; the flag came from four facts that had to be correlated.

## Approach

1. **Unpack and read the small files** — the handout is a nested ZIP. Read `README.md`, `trust_boundary_legend.txt`, `recovered_dotenv_maya.txt`, and list `deployment_manifests/` (there is no AG-03 manifest).
2. **Find the initial PID** — filter `"signed": false` in `process_events.jsonl`. PID `48459` is an unsigned PowerShell that starts the implant; decode its `-EncodedCommand` to confirm the downloader.
3. **Find the attacker's path** — `185.220.101.47` uses the stolen `gw-tok-7a9f2...` token against `ai-gw-legacy` and calls `AG-03` (`run-7f2a`).
4. **Find the trust boundary** — `tool_call_records.jsonl` shows `AG-03` reading `secret/prod/infra/model-signing-key` across `TB-2`.
5. **Find the secret** — `vault_audit.log` has one plaintext value: `MSK-2024-PROD-3433dcb4`. The registry credentials are redacted.
6. **Assemble the flag** — `HQ11{48459:AG-03:TB-2:MSK-2024-PROD-3433dcb4}`.

## Summary

`grep` over the endpoint, gateway, tool-call and Vault logs tied together the unsigned PID `48459`, the `AG-03` gateway call, the `TB-2` tool call and the Vault value `MSK-2024-PROD-3433dcb4`.

## Evidence

- `artifacts/README.md` — challenge briefing and flag format
- `artifacts/01_endpoint/` — workstation process events, browser history, PowerShell history, prefetch, recovered `.env`
- `artifacts/02_network/` — DNS queries, gateway access, netflow summary, proxy log
- `artifacts/03_ai_platform/` — agent run history, deployment manifests, model gateway traces, tool call records
- `artifacts/04_threat_model/` — trust boundary legend
- `artifacts/05_identity/` — token audit, vault audit log
- `screenshots/` — terminal captures with the grep commands and the assembled flag
