---
id: KB-BUS-003
title: AgentOS Business Workflows
category: business-domain
subcategory: workflows
description: Admin and end-user workflows and their state transitions.
version: 1.0.0
status: extracted
knowledge_type: procedural
tags:
  - workflows
  - journeys
  - state-transitions
entities:
  - Admin
  - Agent
  - End User
  - Workflow
  - Human Reviewer
source_documents:
  - docs/User Journey Map.docx
  - docs/Lean Business Canvas.docx
related_knowledge:
  - KB-ARCH-003
  - KB-BUS-002
  - KB-SEC-002
classification: requires-review
---

# AgentOS Business Workflows

## Admin / Agent Builder Workflow

1. Authenticate and select a workspace or tenant.
2. Create a new agent definition.
3. Select a model, prompt/persona, output schema, tools, skills, memory, and retrieval settings.
4. Attach guardrail and access policies.
5. Run sample scenarios and evaluations.
6. Iterate until quality, safety, or acceptance thresholds are met.
7. Release a new immutable version.
8. Execute CI/CD build, test, package, deployment, and status reporting.
9. Monitor traces, metrics, usage, errors, evaluations, and policy violations.
10. Roll back or re-deploy a revised version when needed.

## End-User Workflow

1. Submit a request through chat or API.
2. Authenticate and authorize the user.
3. Route the request to the appropriate agent.
4. Perceive input and load session, memory, and retrieval context.
5. Call the model and parse a response or structured plan.
6. Validate any tool or action before execution.
7. Execute tools and observe outputs.
8. Loop back for reasoning or planning if the task is incomplete.
9. Run secondary validation or evaluation if configured.
10. Return the final response and write the run trace.

## State Transitions

| From | Trigger | To |
|---|---|---|
| Draft | Save valid definition | Versioned |
| Versioned | Tests pass quality gate | Deployable |
| Deployable | Deployment succeeds | Active |
| Active | Policy or runtime incident | Review or Suspended |
| Suspended | Human remediation | Active or Retired |
| Active | New approved version | Previous version becomes historical |

The state-transition table is a normalized representation of the documented lifecycle. Exact implementation states should be confirmed against runtime code.

## Source References

- [User Journey Map](../../docs/User%20Journey%20Map.docx)
- [Lean Business Canvas](../../docs/Lean%20Business%20Canvas.docx)
