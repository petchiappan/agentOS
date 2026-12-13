---
id: KB-ARCH-001
title: AgentOS System Architecture
category: architecture
subcategory: system
description: Logical architecture, system planes, boundaries, and request flow.
version: 1.0.0
status: extracted
knowledge_type: declarative
tags:
  - architecture
  - control-plane
  - runtime-plane
  - retrieval
entities:
  - Interface Layer
  - Control Plane
  - Runtime Plane
  - Model Gateway
  - Retrieval Layer
  - Reliability Plane
source_documents:
  - docs/Arch1.png
  - docs/User-request-arch-version.png
  - docs/Executive Summary.docx
  - docs/Product Requirement Document (PRD).docx
related_knowledge:
  - KB-ARCH-002
  - KB-ARCH-003
  - KB-ARCH-004
classification: requires-review
---

# AgentOS System Architecture

## Overview

AgentOS is documented as a layered platform with a user/interface layer, control plane, runtime and orchestration engine, shared services, model gateway, retrieval and knowledge layer, evaluation and guardrail layer, reliability plane, and deployment infrastructure.

## Logical Layers

1. Interface Layer
   - Admin/developer console
   - Chat and application interfaces
   - REST/GraphQL API
   - CLI
   - Webhooks and events

2. Control Plane
   - Agent, workflow, skill, tool, knowledge, model, and policy registries
   - Tenant and access management
   - Versioning and lifecycle
   - Configuration and deployment

3. Runtime Plane
   - Request routing
   - Workflow engine
   - Agent runtime
   - Context and memory management
   - Task scheduling
   - Result aggregation

4. Shared Services
   - Prompt management
   - Guardrails
   - Cache
   - Event bus
   - Scheduler
   - Secrets and configuration

5. Foundation Services
   - Model Gateway
   - Retrieval and ingestion
   - Evaluation and guardrails
   - Observability

6. Integration and Deployment
   - MCP tools and external APIs
   - Databases and object storage
   - Kubernetes and cloud/on-prem environments
   - CI/CD pipeline

## Architecture Principles

- Declarative agent and workflow configuration
- Provider-neutral model routing
- Composable skills and tools
- Control-plane and runtime-plane separation
- Policy enforcement across all layers
- End-to-end observability
- Secure, isolated execution
- Durable, recoverable workflows

## System Boundaries

AgentOS controls orchestration, policy, retrieval, and operational planes. External model providers, SaaS tools, databases, identity providers, CI/CD systems, and storage systems remain integrations.

## Source References

- [Arch1 Architecture](../../docs/Arch1.png)
- [End-to-End Architecture](../../docs/User-request-arch-version.png)
- [Executive Summary](../../docs/Executive%20Summary.docx)
- [PRD](../../docs/Product%20Requirement%20Document%20%28PRD%29.docx)
