---
id: KB-BUS-002
title: AgentOS Business Rules
category: business-domain
subcategory: business-rules
description: Mandatory and recommended business constraints expressed by the source documents.
version: 1.0.0
status: extracted
knowledge_type: constraint
tags:
  - business-rules
  - requirements
  - guardrails
entities:
  - Agent
  - Tool
  - User
  - Human Reviewer
  - Policy Engine
source_documents:
  - docs/Product Requirement Document (PRD).docx
  - docs/Security & Compliance Policy.docx
  - docs/User Journey Map.docx
related_knowledge:
  - KB-SEC-001
  - KB-SEC-002
  - KB-REQ-001
classification: requires-review
---

# AgentOS Business Rules

## Mandatory Requirements

| Rule | Constraint |
|---|---|
| BR-001 | An agent update must create a new immutable version with a change log. |
| BR-002 | The platform must support at least two model providers. |
| BR-003 | LLM and tool calls must use timeout, retry, and idempotency behavior appropriate to the action. |
| BR-004 | An LLM failure or timeout must trigger exponential-backoff retries up to the configured maximum of 3 attempts. |
| BR-005 | A retried action that still fails, or an action that is non-idempotent, must fall back to human review or a safe response. |
| BR-006 | Memory database timeout must not prevent all response generation; the response must note the skipped memory context. |
| BR-007 | Tool input and output must conform to a predefined JSON schema. |
| BR-008 | Malformed or unrecognized model/tool output must be rejected or repaired before execution. |
| BR-009 | Each agent invocation must require authentication and scoped authorization. |
| BR-010 | Critical actions such as bank transfers or record deletion require explicit human approval. |
| BR-011 | PII encountered in conversation must be masked or never logged according to the configured privacy policy. |
| BR-012 | A customer data region constraint must be respected; data must not leave the configured region without consent. |

## Conditional and Optional Rules

- Short-term memory can be configured by turn count or token limit.
- Plan caching is optional.
- Retrieval is enabled per agent configuration.
- PII logging behavior is configurable, subject to policy limits.
- On-prem or private-cloud deployment is an allowed deployment choice.
- Human approval is required for critical actions and is also appropriate for uncertain or high-risk decisions.

## Exception Rules

- Memory retrieval timeout: skip memory and explicitly note the limitation.
- Transient tool failure: retry according to Temporal policy.
- Persistent or non-idempotent failure: require human handling or return a safe response.
- Malformed output: reject or repair under strict I/O rules.
- Policy violation: block the request or action and apply the safe fallback.

## Source References

- [PRD](../../docs/Product%20Requirement%20Document%20%28PRD%29.docx)
- [Security Policy](../../docs/Security%20%26%20Compliance%20Policy.docx)
- [User Journey Map](../../docs/User%20Journey%20Map.docx)
