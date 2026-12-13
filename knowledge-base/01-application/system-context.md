---
id: KB-APP-004
title: AgentOS System Context
category: application
subcategory: system-context
description: Actors, external systems, boundaries, and interactions for AgentOS.
version: 1.0.0
status: extracted
knowledge_type: contextual
tags:
  - system-context
  - actors
  - external-systems
entities:
  - Platform Admin
  - Agent Developer
  - End User
  - LLM Provider
  - MCP Tool
  - Enterprise Database
source_documents:
  - docs/User Journey Map.docx
  - docs/Lean Business Canvas.docx
  - docs/User-request-arch-version.png
related_knowledge:
  - KB-APP-003
  - KB-ARCH-001
  - KB-INT-001
classification: requires-review
---

# AgentOS System Context

## Actors

| Actor | Purpose |
|---|---|
| Platform Admin / AI Product Manager | Configures agents, policies, teams, tenants, versions, and deployment. |
| AI Engineer / Agent Developer | Builds prompts, workflows, tools, skills, schemas, and evaluation datasets. |
| DevOps / Infrastructure Operator | Deploys, monitors, upgrades, rolls back, and operates platform infrastructure. |
| End User / Application | Initiates chat, API, CRM, web, mobile, or automation requests. |
| Human Reviewer | Approves or rejects high-impact or policy-sensitive actions. |

## System Boundary

AgentOS owns agent registries, workflows, runtime orchestration, model routing, retrieval, memory, policy enforcement, evaluation, tracing, and operational control.

The sources treat external model providers, enterprise databases, SaaS APIs, identity systems, knowledge sources, object storage, and CI/CD infrastructure as dependencies or integrations outside the core platform.

## External Interactions

- Users authenticate through an API gateway or application.
- Administrators deploy agent definitions through a console or CLI.
- AgentOS invokes model providers through LiteLLM or provider-specific APIs.
- Agents invoke external tools through MCP or custom REST connectors.
- Runtime retrieves context from vector databases and object storage.
- Operations consume traces and metrics from observability backends.

## Scope Boundaries

The source set does not establish exact tenant limits, supported cloud regions, supported data formats, or mandatory provider availability.

## Source References

- [User Journey Map](../../docs/User%20Journey%20Map.docx)
- [Lean Business Canvas](../../docs/Lean%20Business%20Canvas.docx)
- [End-to-End Architecture](../../docs/User-request-arch-version.png)
