# 120-Days-Of-Security

Documenting my 120-day journey of mastering **Product & Application Security (AppSec)**, **Cloud Security**, and **AI Security**.

- **Start Date:** October 8, 2026
- **Target End Date:** February 4, 2027
- **Format:** 120 Days of consistent, structured study, labs, research, and hands-on projects across three core domains.

---

## The Three Core Pillars

1. **[Product Security (AppSec)](./Product-Security/)**
   - Web application exploitation, bug bounty reconnaissance, and penetration testing methodologies.
   - Hands-on PortSwigger Web Security Academy lab solutions and automation scripts.
   - Comprehensive Hack The Box (HTB) writeups, initial access, privilege escalation, and active directory fundamentals.
   - OWASP API Security Top 10 testing and STRIDE threat modeling.
   - DevSecOps, container security, image scanning, and network protocols.

2. **[Cloud Security](./Cloud-Security/)**
   - Cloud IAM least privilege, role assumption, and policy evaluation (AWS, GCP, Azure).
   - Infrastructure as Code (IaC) security analysis (Terraform, CloudFormation, Checkov, Trivy, OPA Rego).
   - Kubernetes cluster security, RBAC, network policies, and Pod Security Standards (PSS).
   - Cloud threat detection, logging (CloudTrail, audit logs), and incident response.

3. **[AI Security](./AI-Security/)**
   - OWASP Top 10 for Large Language Model (LLM) applications.
   - Prompt injection (direct & indirect), system prompt leakage, and jailbreaking vectors.
   - Model Context Protocol (MCP) tool execution boundaries and agentic authorization guardrails.
   - Autonomous agent safety, reasoning loop safeguards, and human-in-the-loop gates.

---

## 120-Day Roadmap & Curriculum

| Phase | Days | Domain Focus | Key Deliverables & Milestones |
| :--- | :--- | :--- | :--- |
| **Phase 1** | Days 1–40 | **Product & Application Security** | OWASP Top 10, PortSwigger Labs, API Security, Bug Bounty Recon, HTB Walkthroughs, STRIDE Threat Modeling |
| **Phase 2** | Days 41–80 | **Cloud & Infrastructure Security** | AWS/GCP IAM Privesc, Terraform/IaC Auditing, K8s Hardening, Cloud Posture Management |
| **Phase 3** | Days 81–110 | **AI & LLM Security** | OWASP LLM Top 10, Prompt Injection/Jailbreaks, MCP Tool Scoping, Agentic Guardrails |
| **Phase 4** | Days 111–120 | **Synthesis & Capstone Projects** | Full-Stack Threat Modeling, End-to-End DevSecOps Pipeline, AI Agent Security Audit |

### Daily Progress Log

- **Day 001 (2026-10-08):** Launch of 120-Days-Of-Security challenge; repository reorganization across Product, Cloud, and AI Security pillars; initialized Cloud Security and AI Security roadmaps; structured Product Security modules.

---

## Repository Structure and Index

```
120-Days-Of-Security/
├── Product-Security/               # Application & Product Security Pillar
│   ├── README.md
│   ├── API-Security/               # OWASP API Top 10 Testing Guide & Tools
│   │   └── owasp-api-security-top-10.md
│   ├── Threat-Modeling/            # STRIDE Threat Modeling & Architecture Reviews
│   │   └── stride-threat-modeling-framework.md
│   ├── Bug-Bounty-Methodology/
│   │   ├── recon-playbook.md       # Subdomain Enumeration (subfinder, amass, httpx)
│   │   └── attack-flow.md          # 5-Step Vulnerability Discovery Framework
│   ├── Network-Security-Refresher/
│   │   ├── request-lifecycle.md    # HTTP Request Lifecycle (DNS -> CDN -> LB -> App)
│   │   └── networking-fundamentals.md # OSI Model & Protocol Security
│   └── DevSecOps-Container-Security/
│       └── docker-kubernetes-notes.md # Docker CLI, Hardening & Trivy Image Scanning
├── Cloud-Security/                 # Cloud Architecture, IAM & Cloud-Native Security
│   └── README.md                   # Cloud Security Roadmap & Topics
├── AI-Security/                    # GenAI, LLM Top 10, MCP & Agentic Security
│   └── README.md                   # AI Security Roadmap & Topics
└── writeups/                       # All writeups & reports
    ├── README.md                   # Writeups index
    ├── portswigger-writeups/       # PortSwigger Web Security Academy labs
    │   ├── SQL-Injection/
    │   ├── Authentication-Vulnerabilities/
    │   ├── Cross-Site-Scripting-XSS/
    │   └── CSRF/
    ├── hack-the-box-writeups/      # Hack The Box machine writeups
    │   ├── README.md               # HTB Index & Machine Breakdown
    │   ├── htb-methodology.md      # Unified HTB Penetration Testing Methodology
    │   ├── Cap/                    # Cap (Linux / Easy) - IDOR, Pcap Analysis, Capabilities Privesc
    │   ├── Fireflow/               # Fireflow (Linux / Medium) - MCP, JWT Bypass, Langflow RCE, K8s Breakout
    │   ├── Nexus/                  # Nexus (Linux / Hard) - JWT alg=none, MCP Tool RCE, K8s Kubelet Exec
    │   ├── Cohort/                 # Cohort (Linux / Medium) - SSRF, Marimo WebSocket RCE, PackageKit CVE-2026-41651
    │   ├── Orion/                  # Orion (Linux / Easy) - Craft CMS 5.6.16 CVE-2025-32432 Object Injection
    │   └── Abducted/               # Abducted (Linux / Medium) - Samba Spoolss RPC CVE-2026-4480 Command Injection
    ├── ctf-writeups/               # CTF challenge writeups
    │   └── TCS-HackQuest-11/       # TCS HackQuest 11 challenge writeups & evidence
    └── bug-bounty-writeups/        # Submitted bug bounty reports
        └── README.md               # Bug bounty report index
```

---

## Hack The Box Writeups

Walkthroughs for retired HTB machines and custom labs are organized in [`writeups/hack-the-box-writeups/`](./writeups/hack-the-box-writeups/README.md):

| Machine / Challenge | OS | Difficulty | Target IP | Writeup Link |
| :--- | :--- | :--- | :--- | :--- |
| **Cap** | Linux | Easy | `10.129.81.72` | [Cap Write-up](./writeups/hack-the-box-writeups/Cap/README.md) |
| **Fireflow** | Linux | Medium | `10.129.81.75` | [Fireflow Write-up](./writeups/hack-the-box-writeups/Fireflow/README.md) |
| **Nexus** | Linux | Hard | `10.129.234.54` | [Nexus Write-up](./writeups/hack-the-box-writeups/Nexus/README.md) |
| **Cohort** | Linux | Medium | `10.129.82.27` | [Cohort Write-up](./writeups/hack-the-box-writeups/Cohort/README.md) |
| **Orion** | Linux | Easy | `10.129.126.138` | [Orion Write-up](./writeups/hack-the-box-writeups/Orion/README.md) |
| **Abducted** | Linux | Medium | `10.129.244.177` | [Abducted Write-up](./writeups/hack-the-box-writeups/Abducted/README.md) |

---

## License

This repository is licensed under the [MIT License](LICENSE).
