---
id: KB-DEV-002
title: AgentOS Documented Dependencies
category: development
subcategory: dependencies
description: Framework, infrastructure, and integration dependencies documented in sources.
version: 1.0.0
status: extracted
knowledge_type: declarative
tags:
  - dependencies
  - packages
  - frameworks
entities:
  - LangGraph
  - Temporal
  - LiteLLM
  - MCP
  - OpenTelemetry
source_documents:
  - docs/Executive Summary.docx
  - docs/Lean Business Canvas.docx
  - docs/Product Requirement Document (PRD).docx
related_knowledge:
  - KB-APP-002
  - KB-DEV-001
classification: requires-review
---

# AgentOS Documented Dependencies

| Dependency | Purpose |
|---|---|
| LangGraph / LangChain | Workflow graph execution. |
| Temporal | Durable retries and workflow state. |
| LiteLLM | Unified model provider gateway. |
| MCP | Tool and agent-to-agent integration. |
| PostgreSQL / PGVector | Memory and vector retrieval. |
| OpenTelemetry | Distributed tracing. |
| Prometheus / Grafana | Metrics and dashboards. |
| Langfuse | Evaluation and observability. |
| OPA | Policy enforcement. |
| Keycloak / Cognito | Identity integration examples. |
| Kubernetes / Docker | Deployment and isolation. |

No package manifest or exact version constraints are present in the source set.
