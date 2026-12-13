---
id: KB-SEC-002
title: AgentOS Authorization
category: security
subcategory: authorization
description: Role, scope, tenant, tool, data, and action authorization requirements.
version: 1.0.0
status: extracted
knowledge_type: constraint
tags:
  - authorization
  - RBAC
  - IAM
  - tenant-isolation
entities:
  - User Role
  - Agent
  - Tool
  - Tenant
  - Policy Engine
source_documents:
  - docs/Security & Compliance Policy.docx
  - docs/User Journey Map.docx
  - docs/Arch1.png
related_knowledge:
  - KB-SEC-001
  - KB-SEC-003
classification: requires-review
---

# AgentOS Authorization

## Required Controls

- API scope and agent permissions must be validated before execution.
- Each agent and tool must use scoped or per-agent credentials.
- Tool access must follow allowlists and least-privilege principles.
- Tenant isolation must prevent cross-tenant access.
- Read-only database access or blocked write actions must be enforced where configured.
- A policy engine must check request intent and tool actions at runtime.

## Role and Permission Concepts

The sources imply platform administrator, agent developer/builder, operator, end user, and human reviewer roles. Exact role-to-resource permission mappings are not documented.

## Tool Authorization

Before a tool call:

1. Check the user and agent identity.
2. Check tenant and resource scope.
3. Check the policy allowlist/blocklist.
4. Validate tool input against its schema.
5. Execute using scoped credentials.
6. Trace the action and outcome.

