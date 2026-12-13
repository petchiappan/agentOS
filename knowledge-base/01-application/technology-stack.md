---
id: KB-APP-002
title: AgentOS Technology Stack
category: application
subcategory: technology-stack
description: Documented frameworks, runtimes, data stores, infrastructure, and integrations.
version: 1.0.0
status: extracted
knowledge_type: declarative
tags:
  - technology-stack
  - frameworks
  - infrastructure
entities:
  - LangGraph
  - Temporal
  - LiteLLM
  - Postgres
  - PGVector
  - MCP
  - OpenTelemetry
  - Kubernetes
source_documents:
  - docs/Executive Summary.docx
  - docs/Lean Business Canvas.docx
  - docs/Arch1.png
  - docs/User-request-arch-version.png
  - docs/Product Requirement Document (PRD).docx
related_knowledge:
  - KB-APP-001
  - KB-ARCH-001
  - KB-INF-001
classification: requires-review
---

# AgentOS Technology Stack

## Frameworks and Runtimes

| Technology | Documented Use |
|---|---|
| LangGraph / LangChain | Agent workflow graphs and orchestration. |
| Temporal | Durable workflows, activities, retries, and state continuity. |
| LiteLLM | Unified model gateway and virtual credential/routing interface. |
| Strands | Containerized or runtime harness identified in the journey and architecture sources. |
| MCP | Standard tool and Agent-to-Agent integration protocol. |

## Data and Retrieval

- PostgreSQL with PGVector is identified for vector and memory storage.
- S3 or compatible object storage is identified for file context.
- Vector databases and caches support semantic retrieval and plan caching.

## Identity and Policy

- OIDC/OAuth/JWT are identified for API authentication.
- Keycloak and Cognito appear as identity examples or platform choices.
- OPA is identified for policy enforcement.
- RBAC, IAM roles, scoped credentials, and tenant isolation are required control concepts.

## Observability

- OpenTelemetry is identified for distributed tracing.
- Jaeger or Zipkin is identified as a possible tracing backend.
- Prometheus is identified for metrics.
- Grafana is identified for dashboards.
- Langfuse is identified for evaluation and trace analytics.

## Infrastructure

- Kubernetes is the primary documented deployment target.
- Docker and microVM/container isolation are identified.
- Cloud and on-prem/private-cloud deployment are supported objectives.
- CI/CD, Git-backed configuration, package/build, and environment promotion are identified.

## Model Providers

The sources mention OpenAI, Anthropic, Google/Gemini, AWS Bedrock, Meta/Llama, Ollama, Azure, and local/self-hosted models. Providers are examples or interchangeable choices; no provider is established as mandatory without the PRD requirement for at least two providers.

## Source References

- [Executive Summary](../../docs/Executive%20Summary.docx)
- [Lean Business Canvas](../../docs/Lean%20Business%20Canvas.docx)
- [PRD](../../docs/Product%20Requirement%20Document%20%28PRD%29.docx)
- [Architecture Diagram](../../docs/Arch1.png)
- [End-to-End Architecture](../../docs/User-request-arch-version.png)
