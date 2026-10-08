# Cloud Security

Welcome to the **Cloud Security** pillar of the **120 Days of Security** journey.

This section focuses on cloud architecture security, identity and access management (IAM) hardening, cloud-native security posture, and misconfiguration exploitation/remediation across major cloud service providers (AWS, GCP, Azure).

---

## Structure & Modules

- **[`IAM-Security/`](./IAM-Security/)**
  - [AWS IAM Privilege Escalation & Audit Playbook](./IAM-Security/aws-iam-privesc-playbook.md): Exploitation paths (`iam:CreatePolicyVersion`, `iam:PassRole`, `iam:AttachRolePolicy`) and least privilege governance.

- **[`IaC-Security/`](./IaC-Security/)**
  - [Terraform & IaC Security Auditing](./IaC-Security/terraform-security-best-practices.md): Top misconfigurations, static analysis tooling (Checkov, tfsec, Trivy), and Open Policy Agent (OPA) Rego guardrails.

- **[`Kubernetes-Security/`](./Kubernetes-Security/)**
  - [Kubernetes RBAC & Pod Security Standards (PSS)](./Kubernetes-Security/k8s-pod-security-rbac.md): Hardening ServiceAccounts, preventing privileged pod container breakouts, and implementing Restricted PSS admission policies.

---

## Core Focus Areas

- **Identity & Access Management (IAM):** Least Privilege, policy evaluation logic, privilege escalation paths.
- **Cloud Infrastructure & Architecture:** S3/GCS bucket public access blocks, VPC isolation, security groups, and serverless security.
- **Infrastructure as Code (IaC):** Policy-as-code enforcement in CI/CD pipelines.
- **Detection & Incident Response:** CloudTrail, GuardDuty, AWS Security Hub, GCP Cloud Audit Logs.
