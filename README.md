# AgentEDR

**Runtime security for AI agents.** AgentEDR sits between an AI agent and its tools. It watches every tool call, enforces security policies, and blocks actions driven by prompt injection.

> Status: 🚧 Day 0 — learning in public. Building this over 10 weeks.

## The problem

AI agents read untrusted content (emails, web pages, files) and then take real actions (send email, move money, run code). An attacker can hide instructions in that content — **indirect prompt injection** — and hijack the agent. Today's models can't reliably tell instructions apart from data, so the defense has to live *around* the model.

## What AgentEDR will do

- [ ] **Intercept** every MCP tool call through a proxy
- [ ] **Log** each call as a structured event (OpenTelemetry)
- [ ] **Enforce policies as code** (Cedar) — e.g. "never email outside the company"
- [ ] **Ask a human** before risky actions
- [ ] **Track data origin** — block untrusted data from driving sensitive actions
- [ ] **Detect anomalies** in agent behaviour
- [ ] **Prove it works** on the AgentDojo benchmark (attack success vs task success)
- [ ] **Deploy on AWS** with Terraform, CI/CD and a live dashboard

## Architecture (planned)

```
User → Agent (LLM) → AgentEDR proxy → MCP server → Tools
                         │
                         ├─ policy engine
                         ├─ data-origin tracking
                         └─ event log → dashboard
```

## Results

_Coming in Week 6._

| Setup | Attack success rate | Task success rate |
|---|---|---|
| Agent without AgentEDR | – | – |
| Agent with AgentEDR | – | – |

## Progress log

- **Day 0** — Repo created. Setup done.

## References

- OWASP Top 10 for LLM Applications and OWASP Top 10 for Agentic Applications (genai.owasp.org)
- AgentDojo — Debenedetti et al., ETH Zurich
- Defeating Prompt Injections by Design (CaMeL) — Google DeepMind
- Design Patterns for Securing LLM Agents against Prompt Injections — arXiv 2506.08837