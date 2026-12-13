---
id: KB-ARCH-003
title: AgentOS Data and Request Flow
category: architecture
subcategory: data-flow
description: End-to-end request, retrieval, execution, response, and observability flow.
version: 1.0.0
status: extracted
knowledge_type: procedural
tags:
  - data-flow
  - request-flow
  - re-act
  - tracing
entities:
  - Request
  - Agent Runtime
  - Context Manager
  - Model Gateway
  - Tool
  - Trace
source_documents:
  - docs/User Journey Map.docx
  - docs/User-request-arch-version.png
  - docs/Product Requirement Document (PRD).docx
  - docs/Security & Compliance Policy.docx
related_knowledge:
  - KB-WORK-001
  - KB-SEC-001
  - KB-OPS-001
classification: requires-review
---

# AgentOS Data and Request Flow

## End-to-End Flow

1. User or application submits a request through chat, API, or integration.
2. API gateway authenticates and routes the request.
3. Policy and identity context determine the permitted agent and tools.
4. Runtime loads the selected agent specification and session state.
5. Context manager adds the system prompt, conversation history, memory, and retrieved knowledge.
6. Model gateway sends the context to a selected LLM.
7. Runtime parses a textual answer or structured plan/tool call.
8. Policy engine validates inputs and authorization before tool execution.
9. Tool executor invokes MCP or custom REST/database services.
10. Tool output enters the observation step and may trigger another model iteration.
11. Output validators and secondary evaluators check correctness and safety.
12. Final response is returned to the caller.
13. Logs, spans, metrics, evaluation scores, and user feedback are retained for analysis.

## Retrieval Flow

- Sources are ingested, parsed, chunked, embedded, and indexed.
- Retrieval applies semantic search, metadata filtering, reranking, and token budgets.
- Retrieved context is added to the runtime prompt.
- Retrieval actions and trace context are recorded.

## State and Recovery

- Short-term state holds recent conversation context.
- Long-term memory stores facts or summaries in vector storage.
- Durable workflows checkpoint progress and can reload state after runtime replacement.
- Temporal policies govern retry and activity behavior.

## Source References

- [User Journey Map](../../docs/User%20Journey%20Map.docx)
- [End-to-End Architecture](../../docs/User-request-arch-version.png)
- [PRD](../../docs/Product%20Requirement%20Document%20%28PRD%29.docx)
- [Security Policy](../../docs/Security%20%26%20Compliance%20Policy.docx)
