---
id: KB-DEV-001
title: AgentOS Coding Standards
category: development
subcategory: coding-standards
description: Coding guidance supported by the source set; detailed language standards are not supplied.
version: 1.0.0
status: extracted
knowledge_type: constraint
tags:
  - coding
  - schemas
  - versioning
  - deterministic
entities:
  - Agent Specification
  - JSON Schema
  - Workflow
source_documents:
  - docs/Product Requirement Document (PRD).docx
  - docs/User Journey Map.docx
  - docs/Security & Compliance Policy.docx
related_knowledge:
  - KB-DEV-002
  - KB-DEV-003
classification: requires-review
---

# AgentOS Coding Standards

## Supported Standards

- Use declarative agent specifications for prompts, models, tools, memory, and policies.
- Use JSON schemas for tool inputs and outputs.
- Use structured, JSON-compatible model/tool payloads where required.
- Use fixed temperature in production agents where deterministic behavior is required.
- Use immutable agent versions and change logs.
- Make retry, timeout, and idempotency behavior explicit per tool.
- Use structured JSON logging for decisions and tool calls.
- Preserve trace context across model and tool spans.

## Not Documented

The sources do not specify:

- Language-specific formatting
- Naming conventions
- Branching policy
- File layout
- Unit-test framework
- Code coverage threshold
- Static-analysis rules

## Source References

- [PRD](../../docs/Product%20Requirement%20Document%20%28PRD%29.docx)
- [Security Policy](../../docs/Security%20%26%20Compliance%20Policy.docx)
