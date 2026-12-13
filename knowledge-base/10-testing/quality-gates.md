---
id: KB-TST-003
title: AgentOS Quality Gates
category: testing
subcategory: quality-gates
description: Blocking release conditions and quality dimensions identified in sources.
version: 1.0.0
status: extracted
knowledge_type: constraint
tags:
  - quality-gate
  - release
  - evaluation
entities:
  - Agent Version
  - Quality Gate
  - Evaluation Dataset
source_documents:
  - docs/Lean Business Canvas.docx
  - docs/User Journey Map.docx
  - docs/Arch1.png
related_knowledge:
  - KB-TST-001
  - KB-TST-002
classification: requires-review
---

# AgentOS Quality Gates

## Release Blockers

The sources imply release blocking for:

- Failed integration or tool contract tests
- Failed security and policy checks
- Failed guardrail or harmful-output tests
- Failure to meet evaluation thresholds
- Missing trace or audit information

Exact pass thresholds are not documented.

## Quality Dimensions

- Accuracy and relevance
- Hallucination risk
- Safety and toxicity
- PII protection
- Tool authorization
- Latency
- Cost and token usage
- Availability and retry success
- Regression stability
