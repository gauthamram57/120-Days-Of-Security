# Kubernetes RBAC & Pod Security Standards (PSS) Hardening

Kubernetes security revolves around two main pillars: identity/authorization (RBAC) and runtime workload isolation (Pod Security Standards).

---

## 1. RBAC Misconfigurations & Exploitation

1. **ServiceAccount Token Auto-Mounting:**
   - By default, pods mount their namespace default ServiceAccount token at `/var/run/secrets/kubernetes.io/serviceaccount/token`.
   - *Mitigation:* Explicitly set `automountServiceAccountToken: false` in Pod/ServiceAccount specifications unless API access is strictly required.

2. **Wildcard RBAC Permissions (`*`):**
   - ClusterRoles granting `verbs: ["*"]` on `resources: ["*"]` or granting write permissions to `secrets` or `pods/exec`.
   - *Exploitation:* If a compromised workload holds an SA with `create` on `pods`, an attacker can launch a privileged pod mounting the host root filesystem (`/host`):
     ```yaml
     apiVersion: v1
     kind: Pod
     metadata:
       name: host-escape-pod
     spec:
       hostPID: true
       hostNetwork: true
       containers:
       - name: escape
         image: alpine
         securityContext:
           privileged: true
         volumeMounts:
         - mountPath: /host
           name: host-volume
       volumes:
       - name: host-volume
         hostPath:
           path: /
     ```

---

## 2. Pod Security Admission (PSA) & Standards (PSS)

Kubernetes provides three levels of Pod Security Standards:

1. **Privileged:** Unrestricted. Allows root, capabilities, host namespaces.
2. **Baseline:** Minimally restrictive. Prevents known privilege escalation (no `privileged: true`, no `hostPID`, no `hostIPC`).
3. **Restricted:** Heavily hardened.
   - Must run as non-root (`runAsNonRoot: true`).
   - Must drop all capabilities except `NET_BIND_SERVICE`.
   - Read-only root filesystem (`readOnlyRootFilesystem: true`).
   - `allowPrivilegeEscalation: false`.

### Applying PSS via Namespace Labels

```yaml
apiVersion: v1
kind: Namespace
metadata:
  name: production-apps
  labels:
    pod-security.kubernetes.io/enforce: restricted
    pod-security.kubernetes.io/enforce-version: latest
    pod-security.kubernetes.io/warn: restricted
    pod-security.kubernetes.io/audit: restricted
```
