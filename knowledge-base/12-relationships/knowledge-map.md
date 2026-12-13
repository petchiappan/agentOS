---
id: KB-REL-002
title: AgentOS Knowledge Map
category: relationships
subcategory: knowledge-map
description: Human-readable navigation across application, architecture, business, security, data, testing, and operations knowledge.
version: 1.0.0
status: extracted
knowledge_type: relational
tags:
  - knowledge-map
  - navigation
  - relationships
entities:
  - AgentOS
  - Agent Runtime
  - Policy Engine
  - Model Gateway
  - Retrieval Engine
  - Observability
source_documents:
  - docs/Executive Summary.docx
  - docs/Arch1.png
  - docs/User-request-arch-version.png
  - docs/Product Requirement Document (PRD).docx
  - docs/Security & Compliance Policy.docx
related_knowledge:
  - KB-REL-001
  - KB-APP-001
  - KB-ARCH-001
classification: requires-review
---

# AgentOS Knowledge Map

## Primary Starting Paths

| Task | Start Here | Then Navigate To |
|---|---|---|
| Application understanding | Application Overview | Modules, Architecture, Workflows |
| Feature implementation | PRD knowledge | Module, API, Data, Security, Testing |
| Bug fixing | Runtime/Data Flow | Error Handling, Troubleshooting, Observability |
| Security remediation | Security Controls | Authentication, Authorization, Compliance, Audit |
| Architecture impact | System Architecture | Component Architecture, Dependency Map |
| Test generation | Testing Strategy | Test Scenarios, Acceptance Rules, Security Controls |
| Operations incident | Monitoring | Troubleshooting, Operational Procedures, Audit |

## Core Knowledge Connections

- AgentOS -> Control Plane -> Registry, Policy, Deployment
- AgentOS -> Runtime Plane -> Request Router, Workflow Engine, Agent Runtime
- Agent Runtime -> Context Manager -> Memory -> Retrieval Engine
- Agent Runtime -> Model Gateway -> LiteLLM -> LLM Providers
- Agent Runtime -> Tool Executor -> MCP Gateway -> Tools/External APIs
- Policy Engine -> Authentication -> Authorization -> Audit
- Runtime -> Traces -> Observability -> Evaluation
- Agent Version -> CI/CD -> Kubernetes -> Rollback
