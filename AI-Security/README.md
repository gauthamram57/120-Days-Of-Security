# AI Security

Welcome to the **AI Security** pillar of the **120 Days of Security** journey.

This section covers threat modeling, offensive security testing, and defensive controls for Artificial Intelligence, Large Language Models (LLMs), Generative AI applications, and autonomous agent frameworks.

---

## Structure & Modules

- **[`OWASP-Top-10-LLM/`](./OWASP-Top-10-LLM/)**
  - [OWASP LLM01: Prompt Injection Deep Dive](./OWASP-Top-10-LLM/llm01-prompt-injection.md): Direct jailbreaking, indirect injection via untrusted inputs, context switching, and dual-LLM defense architectures.

- **[`MCP-Security/`](./MCP-Security/)**
  - [Model Context Protocol (MCP) Security Architecture](./MCP-Security/mcp-security-architecture.md): Tool squatting, excessive permissions, confused deputy risks, containerized sandboxing, and Human-in-the-Loop gates.

- **[`Agentic-Security/`](./Agentic-Security/)**
  - [Autonomous Agent Security & Guardrails](./Agentic-Security/agentic-threat-modeling-guardrails.md): Multi-step loop drift, goal hijacking, input/output moderation pipelines, and execution safeguards.

---

## Core Focus Areas

- **OWASP Top 10 for LLMs:** Insecure output handling, model theft, data poisoning, RAG vector attacks.
- **AI Agents & MCP:** Tool access scoping, permission verification, and process isolation.
- **Red Teaming & Defenses:** Adversarial testing, guardrail frameworks (NeMo Guardrails, Llama Guard).
