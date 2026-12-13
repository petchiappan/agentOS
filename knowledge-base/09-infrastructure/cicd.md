---
id: KB-INF-003
title: AgentOS CI/CD
category: infrastructure
subcategory: ci-cd
description: Documented pipeline stages and automation for agent releases.
version: 1.0.0
status: extracted
knowledge_type: procedural
tags:
  - CI-CD
  - tests
  - security
  - packaging
entities:
  - CI/CD Pipeline
  - Agent Definition
  - Quality Gate
  - Deployment
source_documents:
  - docs/Arch1.png
  - docs/User-request-arch-version.png
  - docs/User Journey Map.docx
related_knowledge:
  - KB-INF-002
  - KB-TST-001
classification: requires-review
---

# AgentOS CI/CD

## Documented Stages

- Code commit or configuration update
- Build and containerization
- Unit tests
- Integration tests
- Security scan
- Evaluation and quality checks
- Package
- Deploy
- Release status and rollback

## Agent-Specific Checks

- Prompt and retrieval scenario tests
- Golden dataset evaluation
- Hallucination and safety evaluation
- Agent/workflow graph execution
- Tool contract validation
- Policy and authorization validation

## Gaps

No exact pipeline syntax, runner, branch policy, approval process, timeout, or blocking threshold is documented.
