---
id: KB-ARCH-004
title: AgentOS Architectural Decisions
category: architecture
subcategory: decisions
description: Documented design choices, rationale, constraints, and unresolved tradeoffs.
version: 1.0.0
status: extracted
knowledge_type: decision
tags:
  - adr
  - decisions
  - tradeoffs
entities:
  - AgentOS
  - Control Plane
  - LiteLLM
  - MCP
  - Temporal
  - OpenTelemetry
source_documents:
  - docs/Executive Summary.docx
  - docs/Lean Business Canvas.docx
  - docs/New Microsoft Word Document.docx
  - docs/Arch1.png
  - docs/User-request-arch-version.png
related_knowledge:
  - KB-ARCH-001
  - KB-APP-002
classification: requires-review
---

# AgentOS Architectural Decisions

## Separate Control and Runtime Planes

**Decision:** Separate management/registry/policy capabilities from runtime orchestration.

**Rationale:** Centralize governance and lifecycle management while allowing scalable and composable execution.

**Status:** Documented.

## Use Declarative Agent Specifications

**Decision:** Define agents through schemas, prompts, model choices, tools, skills, memory settings, and policies.

**Rationale:** Enable versioning, reuse, testing, and deployment without hard-coding each agent from scratch.

**Status:** Documented in PRD and journeys.

## Provider-Neutral Model Routing

**Decision:** Use LiteLLM or an equivalent gateway to support multiple providers.

**Rationale:** Avoid provider lock-in and enable cost/performance routing.

**Constraint:** The PRD requires support for at least two model providers.

## MCP and REST Tool Integration

**Decision:** Standardize tool calls with MCP and allow custom REST tools with schemas.

**Rationale:** Reduce integration effort and make tools reusable across agents.

**Status:** Documented.

## Durable Workflow Execution

**Decision:** Allow Temporal-backed durable workflows and retry policies.

**Rationale:** Recover state, retry transient failures, and support resumable multi-step tasks.

**Status:** Documented.

## Distributed Tracing and Metrics

**Decision:** Use OpenTelemetry for traces and Prometheus/Grafana or similar systems for metrics.

**Rationale:** Enable end-to-end debugging, auditing, cost measurement, and quality analysis.

**Status:** Documented.

## Open Questions

- Is LangGraph mandatory or one supported runtime option?
- Is Temporal mandatory or optional for specific workflows?
- Which data stores are mandatory for POC versus future scale?
- Are all model providers expected to support identical capabilities?
