# AI Security

Welcome to the **AI Security** pillar of the **120 Days of Security** journey.

This section covers threat modeling, offensive security testing, and defensive controls for Artificial Intelligence, Large Language Models (LLMs), Generative AI applications, and autonomous agent frameworks.

---

## Core Focus Areas & Planned Modules

- **OWASP Top 10 for LLM Applications**
  - **LLM01**: Prompt Injection (Direct jailbreaking & indirect injection from external inputs).
  - **LLM02**: Sensitive Information Disclosure & System Prompt Extraction.
  - **LLM03**: Supply Chain Vulnerabilities in ML Ecosystems (huggingface models, pickles, dependencies).
  - **LLM04**: Data and Model Poisoning.
  - **LLM05**: Improper Output Handling (XSS, SQLi, Remote Code Execution via LLM output).
  - **LLM06**: Excessive Agency & Autonomous Tool Invocation Risks.
  - **LLM07**: System Prompt Leakage & Model Theft / Extraction.
  - **LLM08**: Vector & Embedding Weaknesses (RAG poisoning, insecure retrieval).
  - **LLM09**: Misinformation & Hallucination Exploitation.
  - **LLM10**: Denial of Service (Unbounded resource consumption, model context exhaustion).

- **AI Agents & Model Context Protocol (MCP)**
  - Model Context Protocol (MCP) tool and server security boundaries.
  - Privilege scoping for autonomous agent tools and command execution sandboxing.
  - Human-in-the-loop validation and authorization verification.

- **Red Teaming & Defenses**
  - Adversarial robustness, jailbreaking techniques, and defense-in-depth filters.
  - Guardrail architectures (NeMo Guardrails, Llama Guard, output moderation).
