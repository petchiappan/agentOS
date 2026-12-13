---
id: KB-SEC-001
title: AgentOS Authentication
category: security
subcategory: authentication
description: Documented authentication requirements for users and agent-facing APIs.
version: 1.0.0
status: extracted
knowledge_type: constraint
tags:
  - authentication
  - JWT
  - OIDC
  - OAuth
entities:
  - User
  - Agent API
  - Identity Provider
  - API Gateway
source_documents:
  - docs/Security & Compliance Policy.docx
  - docs/User Journey Map.docx
  - docs/Lean Business Canvas.docx
related_knowledge:
  - KB-SEC-002
  - KB-SEC-003
classification: requires-review
---

# AgentOS Authentication

## Requirements

- Agent-facing APIs must require strong authentication.
- JWT/OIDC identity tokens are identified as appropriate mechanisms.
- OAuth and Cognito are identified in the journey and architecture sources.
- Each agent invocation must carry identity context for audit purposes.
- API gateway authentication must occur before agent routing.

## Scope

Authentication establishes user or service identity. Authorization separately determines permitted agents, tools, data, actions, and tenants.

## Gaps

The source set does not define:

- Token lifetime
- Refresh behavior
- Session timeout
- MFA requirements
- Service-account lifecycle
- Password or credential policies
- Failure lockout behavior

