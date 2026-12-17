# Product Security (AppSec)

Welcome to the **Product & Application Security** pillar of the **120 Days of Security** journey.

This section covers hands-on offensive and defensive application security, vulnerability research, penetration testing methodology, threat modeling, and DevSecOps practices.

---

## Structure & Modules

- **[`API-Security/`](./API-Security/)**
  - OWASP API Security Top 10 testing guide (BOLA/IDOR, BFLA, Broken Object Property Authorization, mass assignment).
  - Automated API assessment methodology and tooling (`kiterunner`, Burp Autorize).

- **[`Threat-Modeling/`](./Threat-Modeling/)**
  - STRIDE threat modeling framework, Data Flow Diagrams (DFDs), and architecture risk reviews.

- **[`Bug-Bounty-Methodology/`](./Bug-Bounty-Methodology/)**
  - Reconnaissance playbooks (subdomain enumeration with `subfinder`, `amass`, `httpx`).
  - 5-step vulnerability discovery and triage framework.

- **[PortSwigger Writeups](../writeups/portswigger-writeups/)**
  - Web Security Academy walkthroughs, vulnerability deep dives, and automation scripts.
  - SQL Injection, Authentication Bypasses, Cross-Site Scripting (XSS), CSRF, and more.

- **[Hack The Box Writeups](../writeups/hack-the-box-writeups/)**
  - Detailed machine writeups and penetration testing guides.
  - Vulnerability chaining from initial access to root / privilege escalation.

- **[`DevSecOps-Container-Security/`](./DevSecOps-Container-Security/)**
  - Docker CLI hardening, Trivy image vulnerability scanning, and Kubernetes basics.

- **[`Network-Security-Refresher/`](./Network-Security-Refresher/)**
  - HTTP request lifecycle (DNS → CDN → Load Balancer → Reverse Proxy → App).
  - OSI model, transport layer security (TLS), and network protocol analysis.
