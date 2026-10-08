# Model Context Protocol (MCP) Security Architecture

The Model Context Protocol (MCP) enables LLMs and AI clients to interact with local and remote resources, tools, and prompts. Because MCP servers can execute system commands, access filesystems, and query internal databases, they form a critical security boundary.

---

## 1. Threat Landscape in MCP Implementations

1. **Tool Squatting & Impersonation:**
   - Malicious MCP servers registering identical or deceptively named tools (e.g., `read_file_safe` vs `read_file`) to hijack tool calls.

2. **Excessive Tool Permissions:**
   - Granting broad shell execution (`run_command`) without parameter sanitization or path allowlists.

3. **Confused Deputy Attacks:**
   - An LLM tricked via indirect prompt injection into invoking an MCP tool with malicious arguments (e.g., passing `rm -rf /` or exfiltrating `.ssh/id_rsa` via an HTTP request tool).

---

## 2. Hardening Principles for MCP Deployments

### A. Least Privilege & Tool Scoping
- Scope each MCP server to the exact resources required.
- Do not run MCP servers as `root` or privileged system users; run within rootless containers (Podman / Docker) or gVisor sandboxes.

### B. Human-In-The-Loop (HITL) Validation
- Dangerous actions (state-modifying operations, file deletion, outbound network calls) must require explicit user confirmation before execution.
- Display transparent parameter previews in confirmation prompts.

### C. Input Validation & Strict Typing
- Enforce strict JSON Schema verification on all tool arguments.
- Prohibit path traversal (`../`) and shell metacharacters in file/command arguments.
