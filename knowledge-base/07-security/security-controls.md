---
id: KB-SEC-003
title: AgentOS Security Controls
category: security
subcategory: controls
description: Runtime guardrails, I/O validation, prompt defenses, PII controls, and isolation.
version: 1.0.0
status: extracted
knowledge_type: constraint
tags:
  - guardrails
  - prompt-injection
  - PII
  - I/O-validation
entities:
  - Policy Engine
  - Guardrail
  - Model Output
  - Tool Call
  - Human Reviewer
source_documents:
  - docs/Security & Compliance Policy.docx
  - docs/Executive Summary.docx
  - docs/User Journey Map.docx
related_knowledge:
  - KB-SEC-001
  - KB-SEC-002
  - KB-SEC-004
classification: requires-review
---

# AgentOS Security Controls

## Runtime Policy

The policy engine checks the user request and agent intent at the beginning of a run and each tool call or output during execution.

## I/O Validation

- JSON schemas are required for tool inputs and outputs.
- Malformed or unknown output must be rejected or repaired before execution.
- System prompts must tightly define allowed behavior.
- Custom blocklists and allowlists must be enforced.

## Prompt and Output Defense

- Prompt injection must be monitored and blocked where possible.
- Secondary model checks must scan outputs for hallucination, toxicity, and privacy leaks.
- Unsafe or non-compliant output must use a safe fallback.
- Strict temperature and token budgets are recommended practices.

## Isolation and Data Protection

- Agents must run in isolated containers or microVMs.
- Tools and databases must use scoped credentials.
- Customer data must remain within the configured region unless consent is provided.
- TLS and encryption at rest are documented requirements.

## Human-in-the-Loop

Explicit approval is required for critical actions such as transfers or record deletion. Human handoff is also required for persistent or non-idempotent failures.
