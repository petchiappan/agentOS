---
id: KB-REL-001
title: AgentOS Dependency Map
category: relationships
subcategory: dependency-map
description: Documented component, integration, and infrastructure dependencies.
version: 1.0.0
status: extracted
knowledge_type: relational
tags:
  - dependencies
  - relationships
  - architecture
entities:
  - Agent Runtime
  - Model Gateway
  - Retrieval Engine
  - Policy Engine
  - Tool Executor
source_documents:
  - docs/Arch1.png
  - docs/User-request-arch-version.png
  - docs/Product Requirement Document (PRD).docx
related_knowledge:
  - KB-ARCH-002
  - KB-INT-001
classification: requires-review
---

# AgentOS Dependency Map

## Core Runtime Dependencies

- Agent Runtime depends on Context Manager, Model Gateway, Tool Executor, Policy Engine, Memory, and Observability.
- Context Manager depends on Session, Memory, Retrieval Engine, and retrieved knowledge.
- Model Gateway depends on LiteLLM and external LLM providers.
- Retrieval Engine depends on ingestion, embeddings, metadata, and vector storage.
- Tool Executor depends on MCP/custom tool registration, policy, identity, and external systems.
- Workflow Engine depends on runtime state and Temporal when durable workflows are configured.

## Management Dependencies

- Agent deployment depends on Agent Registry, CI/CD, configuration storage, and Kubernetes or the selected deployment target.
- Policy enforcement depends on identity context and policy registry.
- Evaluation depends on traces, datasets, scores, and quality gates.
- Auditing depends on trace storage and structured logs.

## External Dependencies

- Identity provider
- LLM providers
- Enterprise database and APIs
- MCP tool servers
- Object and vector storage
- Tracing and metrics backends
- CI/CD and Kubernetes infrastructure

## Inferred Dependencies

The JSON relationship catalog marks PostgreSQL/PGVector and Kubernetes dependencies as inferred pending human verification where the sources describe examples or deployment options rather than universal requirements.
