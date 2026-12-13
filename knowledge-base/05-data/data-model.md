---
id: KB-DATA-001
title: AgentOS Data Model
category: data
subcategory: data-model
description: Known persisted concepts and stores; detailed physical schemas are not supplied.
version: 1.0.0
status: extracted
knowledge_type: relational
tags:
  - data-model
  - memory
  - configuration
entities:
  - Agent Spec
  - Session
  - Memory
  - Trace
  - Policy
  - Evaluation
source_documents:
  - docs/Product Requirement Document (PRD).docx
  - docs/User Journey Map.docx
  - docs/Arch1.png
  - docs/Security & Compliance Policy.docx
related_knowledge:
  - KB-DATA-002
  - KB-DATA-003
classification: requires-review
---

# AgentOS Data Model

## Known Entities

| Entity | Documented Storage or Representation |
|---|---|
| Agent Spec | Versioned configuration store; includes prompt, persona, model, tools, memory, and policy. |
| Workflow Definition | Versioned graph definition. |
| Session | Short-term conversation context and pending plan/result state. |
| Memory | Facts or summaries persisted in a vector database. |
| Retrieval Document | Source document plus chunks, embeddings, metadata, and access controls. |
| Trace | Request IDs, spans, agent/model/tool identity, token counts, context IDs, and decisions. |
| Policy | Guardrail, allowlist/blocklist, authorization, and data-access rules. |
| Evaluation | Quality, safety, hallucination, satisfaction, cost, and custom scores. |
| Audit Record | Access and action history used for incident analysis and compliance. |

## Documented Relationships

- Agent Spec contains one or more Skills and Tools.
- Agent Spec belongs to a Team or Tenant.
- Session belongs to a User and Agent.
- Memory is associated with a User, Agent, Tenant, or workflow where policy permits.
- Trace belongs to a Request and contains Model Calls and Tool Calls.
- Evaluation belongs to a Run or Trace.
- Policy governs Agent, Tool, Data, and Runtime behavior.

These relationships are documented at a logical level. Physical foreign keys and cardinalities are not provided.

## Known Gaps

- No table/column schema
- No primary or foreign key catalog
- No physical data types
- No entity lifecycle or retention periods
- No documented classification scheme beyond PII and tenant/customer data
