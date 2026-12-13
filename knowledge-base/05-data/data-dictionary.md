---
id: KB-DATA-002
title: AgentOS Data Dictionary
category: data
subcategory: data-dictionary
description: Documented fields and record concepts without inventing an implementation schema.
version: 1.0.0
status: extracted
knowledge_type: declarative
tags:
  - data-dictionary
  - fields
  - telemetry
entities:
  - Agent Spec
  - Trace
  - Metric
  - Evaluation
source_documents:
  - docs/Product Requirement Document (PRD).docx
  - docs/User Journey Map.docx
  - docs/Arch1.png
related_knowledge:
  - KB-DATA-001
classification: requires-review
---

# AgentOS Data Dictionary

## Agent Definition Fields

| Field | Meaning |
|---|---|
| name | Human-readable agent identifier. |
| system prompt / persona | Instruction defining behavior, scope, tone, and allowed actions. |
| LLM / model chain | Selected model or provider chain. |
| output schema | JSON schema for structured output. |
| tools | Registered tool capabilities available to the agent. |
| skills | Attached reusable domain capabilities. |
| memory config | Short-term and long-term memory settings. |
| policy | Guardrails and access restrictions attached to the agent. |
| version | Immutable version identifier. |
| change log | Record of modifications across versions. |

## Runtime and Telemetry Fields

| Field | Meaning |
|---|---|
| agent ID | Agent instance or definition identity. |
| model name | Model selected for an invocation. |
| tool names | Tools invoked during a trace. |
| token counts | Model input/output token usage. |
| context ID | Correlation identity for a request or session. |
| request ID | Unique request correlation identity. |
| latency | Runtime duration. |
| error rate | Failure metric for requests or components. |
| evaluation score | Custom result such as hallucination or satisfaction score. |

## Source References

- [PRD](../../docs/Product%20Requirement%20Document%20%28PRD%29.docx)
- [User Journey Map](../../docs/User%20Journey%20Map.docx)
- [Architecture Diagram](../../docs/Arch1.png)
