---
id: KB-INF-001
title: AgentOS Environments
category: infrastructure
subcategory: environments
description: Documented development, staging, production, cloud, private, and on-prem deployment concepts.
version: 1.0.0
status: extracted
knowledge_type: declarative
tags:
  - environments
  - Kubernetes
  - staging
  - private-cloud
entities:
  - Development
  - Staging
  - Production
  - Kubernetes Cluster
source_documents:
  - docs/Lean Business Canvas.docx
  - docs/User Journey Map.docx
  - docs/Arch1.png
  - docs/Security & Compliance Policy.docx
related_knowledge:
  - KB-INF-002
  - KB-INF-003
classification: requires-review
---

# AgentOS Environments

## Documented Environment Types

- Development
- Staging
- Production
- Cloud-hosted
- Private cloud
- On-premises

## Promotion Model

The architecture identifies build, unit tests, integration tests, security scan, package, and deploy stages. The journey identifies admin deployment and immediate rollback.

## Environment Requirements

- Separate configuration and credentials per environment.
- Isolation of customer and tenant data.
- Region controls where required.
- Immutable agent versions across environments.
- Trace and metric collection in deployed environments.

## Gaps

No exact environment names, topology, network rules, resource sizes, or promotion thresholds are documented.
