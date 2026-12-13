---
id: KB-ARCH-002
title: AgentOS Component Architecture
category: architecture
subcategory: components
description: Component responsibilities and documented dependencies.
version: 1.0.0
status: extracted
knowledge_type: declarative
tags:
  - components
  - services
  - responsibilities
entities:
  - Agent Registry
  - Workflow Engine
  - Context Manager
  - Tool Executor
  - Policy Engine
  - Model Gateway
source_documents:
  - docs/Arch1.png
  - docs/User-request-arch-version.png
  - docs/Product Requirement Document (PRD).docx
related_knowledge:
  - KB-ARCH-001
  - KB-APP-003
classification: requires-review
---

# AgentOS Component Architecture

## Core Components

| Component | Responsibility | Documented Dependencies |
|---|---|---|
| Agent Registry | Store immutable agent specs and versions. | Configuration store, policy registry |
| Workflow Registry | Store versioned workflow graphs. | Configuration store, runtime engine |
| Context Manager | Combine instructions, session state, memory, and retrieved context. | Memory store, retrieval engine |
| Workflow Engine | Execute graph nodes and manage sequencing. | Agent runtime, tool executor, Temporal |
| Agent Runtime | Run perceive-reason-act-observe loops. | Model gateway, context manager, policy engine |
| Model Gateway | Route requests across providers and track usage. | LLM APIs, virtual keys, model catalog |
| Tool Executor | Invoke MCP, REST, database, or custom tools. | Tool registry, policy engine, external systems |
| Retrieval Engine | Search and rerank indexed knowledge. | Vector store, knowledge sources, metadata filters |
| Policy Engine | Check intent, inputs, actions, outputs, and permissions. | Identity context, policy registry |
| Evaluation Service | Score accuracy, safety, relevance, and cost. | Traces, datasets, quality gates |
| Observability Service | Capture spans, logs, metrics, and evaluation scores. | Tracing, logging, metrics backends |

## Communication Patterns

- Synchronous API and gateway requests
- Agent-to-model calls
- Agent-to-tool calls
- Agent-to-agent calls through A2A/MCP
- Event-driven runtime and webhook notifications
- Durable workflow activities
- Distributed tracing and structured logging

## Source References

- [Arch1 Architecture](../../docs/Arch1.png)
- [End-to-End Architecture](../../docs/User-request-arch-version.png)
- [PRD](../../docs/Product%20Requirement%20Document%20%28PRD%29.docx)
