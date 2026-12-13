---
id: KB-BUS-004
title: AgentOS Business Constraints
category: business-domain
subcategory: constraints
description: Financial, regulatory, technical, and operational constraints documented by the sources.
version: 1.0.0
status: extracted
knowledge_type: constraint
tags:
  - constraints
  - risk
  - compliance
entities:
  - AgentOS
  - Enterprise Data
  - Model Provider
  - Customer
source_documents:
  - docs/Lean Business Canvas.docx
  - docs/Cost & ROI Projection Model.docx
  - docs/Security & Compliance Policy.docx
related_knowledge:
  - KB-BUS-002
  - KB-SEC-007
classification: requires-review
---

# AgentOS Business Constraints

## Business Constraints

- ROI must consider setup, token, compute, storage, monitoring, integration, and governance costs.
- Benefits can include labor savings, quality improvements, faster resolution, and strategic capacity, not only direct savings.
- Cost and savings scale with usage and adoption.
- A healthy payback goal of more than 2x within 12-18 months is described as an aspiration.

## Regulatory Constraints

- Customer data may not leave the specified region without consent.
- PII must be masked or excluded from logs according to configured privacy policy.
- Audit logs must identify access and agent actions.
- Critical actions require human approval.
- GDPR, SOC2, PCI, and tenant-isolation controls are stated policy objectives, not evidence of formal certification.

## Technical Constraints

- Tool calls require schemas.
- Production agents should use deterministic settings where possible.
- Retries must have limits and respect idempotency.
- Memory, retrieval, and model calls affect latency and token budgets.
- Context and tool actions are subject to prompt-injection and output-safety controls.

## Risk Constraints

- Hallucinated or unsafe model output must not be returned without required validation.
- A security or governance failure can negate estimated ROI.
- Cross-tenant access must be prevented.
- Uncontrolled model usage can create cost, latency, and reliability risks.

## Source References

- [Lean Business Canvas](../../docs/Lean%20Business%20Canvas.docx)
- [Cost & ROI Model](../../docs/Cost%20%26%20ROI%20Projection%20Model.docx)
- [Security Policy](../../docs/Security%20%26%20Compliance%20Policy.docx)
