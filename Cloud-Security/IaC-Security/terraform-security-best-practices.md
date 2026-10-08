# Terraform & Infrastructure as Code (IaC) Security Auditing

Automating security in Infrastructure as Code (IaC) ensures that misconfigurations (unencrypted disks, overly permissive security groups, public S3 buckets) are caught before deployment to production environments.

---

## 1. Top Terraform Security Misconfigurations

1. **Overly Permissive Ingress Rules (`0.0.0.0/0`):**
   - Exposing administrative ports (SSH 22, RDP 3389, Database 3306/5432) directly to the public Internet.
   - *Fix:* Restrict CIDR blocks to bastion/VPN ranges or use Systems Manager (SSM) Session Manager without inbound open ports.

2. **Unencrypted Storage Volumes & Buckets:**
   - Missing `server_side_encryption_configuration` on S3 buckets.
   - Missing KMS CMK encryption on EBS volumes and RDS instances.

3. **Public Storage Access Block Disabled:**
   - Failure to explicitly configure `aws_s3_account_public_access_block` or bucket-level public access blocks.

4. **Hardcoded Secrets in State & Code:**
   - Hardcoding API keys, DB passwords, or certificates in `.tf` files.
   - *Fix:* Store secrets in AWS Secrets Manager or HashiCorp Vault; reference via data sources. Remember that Terraform state files (`.tfstate`) store unencrypted values; encrypt remote state backends (S3 + DynamoDB) with KMS.

---

## 2. IaC Security Tooling Pipeline

Integrate static analysis scanners into CI/CD pre-commit hooks:

```bash
# Checkov: Comprehensive policy-as-code scanner
checkov -d ./terraform --framework terraform

# tfsec: Fast, lightweight static analyzer
tfsec ./terraform

# Trivy: Multi-scanner for IaC and container images
trivy config ./terraform
```

---

## 3. Policy-as-Code with Open Policy Agent (OPA)

Define custom guardrails using Rego to block non-compliant resources:

```rego
package terraform.security

default allow = false

# Deny any security group allowing inbound 0.0.0.0/0 on port 22
deny[msg] {
    some rule in input.resource_changes[_].change.after.ingress
    rule.from_port <= 22
    rule.to_port >= 22
    rule.cidr_blocks[_] == "0.0.0.0/0"
    msg := "Security risk: Port 22 open to the world"
}
```
