# Cloud Security

Welcome to the **Cloud Security** pillar of the **120 Days of Security** journey.

This section focuses on cloud architecture security, identity and access management (IAM) hardening, cloud-native security posture, and misconfiguration exploitation/remediation across major cloud service providers (AWS, GCP, Azure).

---

## Core Focus Areas & Planned Modules

- **Identity & Access Management (IAM)**
  - Principle of Least Privilege, policy evaluation logic, privilege escalation paths.
  - Role assumption, service accounts, and credential federation (OIDC / SAML).

- **Cloud Infrastructure & Architecture**
  - Storage bucket permissions (S3 / GCS / Blob) and public exposure auditing.
  - Virtual Private Clouds (VPC), security groups, firewall rules, and ingress/egress filtering.
  - Serverless security (Lambda, Cloud Functions) and API Gateway authorization.

- **Infrastructure as Code (IaC) & DevSecOps**
  - Terraform / CloudFormation static analysis and misconfiguration detection.
  - Pre-commit scanning with Checkov, tfsec, and Trivy.
  - Policy-as-Code with Open Policy Agent (OPA) and Rego.

- **Kubernetes & Container Security**
  - K8s RBAC, Pod Security Standards (PSS/PSA), Network Policies.
  - Cluster auditing, kubelet hardening, and container runtime security.

- **Detection & Incident Response**
  - CloudTrail, GuardDuty, AWS Security Hub, GCP Cloud Audit Logs.
  - Forensic analysis of compromised cloud credentials and incident response playbooks.
