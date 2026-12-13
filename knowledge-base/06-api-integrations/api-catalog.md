---
id: KB-API-001
title: AgentOS API Catalog
category: api-integrations
subcategory: api-catalog
description: Documented interfaces and request flows; detailed OpenAPI schemas are not supplied.
version: 1.0.0
status: extracted
knowledge_type: declarative
tags:
  - api
  - REST
  - GraphQL
  - MCP
entities:
  - Agent API
  - Model Gateway
  - MCP Tool
  - Agent-to-Agent Gateway
source_documents:
  - docs/Arch1.png
  - docs/User-request-arch-version.png
  - docs/Product Requirement Document (PRD).docx
  - docs/User Journey Map.docx
related_knowledge:
  - KB-INT-001
  - KB-SEC-002
classification: requires-review
---

# AgentOS API Catalog

## Interface Types

| Interface | Documented Purpose |
|---|---|
| REST/GraphQL API | Application and end-user interaction. |
| CLI | Administrative agent definition and management. |
| Webhook/Event API | Runtime events and integrations. |
| MCP Client/Server | Tool registration and invocation. |
| LiteLLM Gateway | Provider-neutral model and Agent-to-Agent calls. |

## Agent Request Flow

An application sends a request through the API gateway. The gateway authenticates the caller, routes to an agent, validates policy, loads context, executes models/tools, and returns the response.

## Tool Registration Contract

Custom tools must define input and output schemas. A registered tool call is logged in the distributed trace.

## Missing API Specifications

The source set does not provide:

- OpenAPI or GraphQL schemas
- Endpoint paths
- HTTP methods
- Request/response examples
- HTTP status codes
- Authentication headers
- Pagination or rate-limit values
- API versioning rules

## Source References

- [Architecture Diagrams](../../docs/Arch1.png)
- [PRD](../../docs/Product%20Requirement%20Document%20%28PRD%29.docx)
- [User Journey Map](../../docs/User%20Journey%20Map.docx)
