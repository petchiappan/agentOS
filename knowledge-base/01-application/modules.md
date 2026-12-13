---
id: KB-APP-003
title: AgentOS Application Modules
category: application
subcategory: modules
description: Major control-plane, runtime, gateway, retrieval, security, evaluation, and infrastructure modules.
version: 1.0.0
status: extracted
knowledge_type: declarative
tags:
  - modules
  - components
  - control-plane
entities:
  - Agent Registry
  - Workflow Engine
  - Agent Runtime
  - Model Gateway
  - Retrieval Engine
  - Tool Executor
  - Policy Engine
  - Evaluation Service
source_documents:
  - docs/Arch1.png
  - docs/User-request-arch-version.png
  - docs/Product Requirement Document (PRD).docx
related_knowledge:
  - KB-ARCH-002
  - KB-APP-001
classification: requires-review
---

# AgentOS Application Modules

## Control Plane

| Module | Responsibility |
|---|---|
| Agent Registry | Store agent specs, versions, capabilities, and lifecycle metadata. |
| Workflow Registry | Store workflow graphs and versioned definitions. |
| Skill and Tool Registry | Register skills, tools, schemas, credentials references, and capabilities. |
| Policy Registry | Store guardrails, access rules, allowlists, blocklists, and compliance policies. |
| Knowledge Registry | Track knowledge sources, indexes, permissions, and retrieval metadata. |

## Runtime Plane

| Module | Responsibility |
|---|---|
| Request Router | Authenticate, authorize, route, and limit a request. |
| Workflow Engine | Execute graph/workflow nodes and manage state. |
| Agent Runtime | Run the perceive-reason-act-observe loop. |
| Context Manager | Combine system instructions, session context, memory, and retrieved knowledge. |
| Task Scheduler | Trigger and coordinate scheduled or queued work. |
| Result Aggregator | Collect and normalize results for a response or downstream workflow. |

## Shared Services

- Prompt and template management
- Guardrails and policy enforcement
- Cache and event bus
- Loop control and scheduler
- Secrets management
- Configuration management
- Billing and usage tracking
- Monitoring hooks

## Gateway and Retrieval

- Model Gateway routes across providers and tracks usage.
- Retrieval Engine performs hybrid search, reranking, metadata filtering, and chunking.
- Vector and object stores hold long-term memory and file context.
- Knowledge ingestion pipelines extract, chunk, embed, index, and update documents.

## Evaluation and Reliability

- Offline and online evaluation
- Dataset-based and shadow evaluation
- Regression testing
- Quality gates
- Retry, timeout, circuit breaker, checkpointing, fallback, and human handoff mechanisms

## Source References

- [Arch1 Architecture Diagram](../../docs/Arch1.png)
- [End-to-End Architecture Diagram](../../docs/User-request-arch-version.png)
- [PRD](../../docs/Product%20Requirement%20Document%20%28PRD%29.docx)
