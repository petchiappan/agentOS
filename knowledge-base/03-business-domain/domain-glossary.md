---
id: KB-BUS-001
title: AgentOS Domain Glossary
category: business-domain
subcategory: glossary
description: Consistent terminology for AgentOS application, architecture, and operations.
version: 1.0.0
status: extracted
knowledge_type: declarative
tags:
  - glossary
  - terminology
  - agent
entities:
  - Agent
  - Skill
  - Tool
  - Memory
  - Guardrail
  - Trace
source_documents:
  - docs/Executive Summary.docx
  - docs/Lean Business Canvas.docx
  - docs/Product Requirement Document (PRD).docx
  - docs/User Journey Map.docx
related_knowledge:
  - KB-APP-001
  - KB-BUS-002
classification: unclassified
---

# AgentOS Domain Glossary

| Term | Meaning |
|---|---|
| Agent | A declaratively configured executable AI workflow with instructions, model, memory, tools, skills, and policies. |
| Agent Specification | Versioned configuration describing an agent's persona, prompt, model, tools, memory, schema, and policies. |
| Skill | A reusable domain capability attached to an agent, potentially implemented by scripts or referenced repositories. |
| Tool | An external or internal capability exposed through MCP or a REST/API interface. |
| Workflow | A graph or sequence of agent, model, activity, tool, validation, and human-review steps. |
| Control Plane | Management plane for configuration, registries, policy, identity, versioning, audit, and deployment. |
| Runtime Plane | Execution plane for routing, orchestration, context, model calls, tool calls, and response aggregation. |
| Memory | Short-term conversation state or long-term retrieved facts and summaries. |
| Retrieval-Augmented Generation | Use of retrieved enterprise context to ground model prompts. |
| Guardrail | A runtime input, action, tool, output, or privacy control that rejects or modifies a response or action. |
| Human-in-the-Loop | A process requiring explicit human approval or review for critical actions or uncertain outcomes. |
| Trace | A distributed execution record linking the request, model calls, tool calls, decisions, and response. |
| Evaluation Score | A measured quality, safety, correctness, satisfaction, or policy score associated with a run. |
| Quality Gate | A threshold or test outcome that determines whether an agent version may proceed or deploy. |
| Immutable Version | A release identifier for an agent definition or artifact that is not changed after deployment. |

