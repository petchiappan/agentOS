---
id: KB-OPS-001
title: AgentOS Monitoring
category: operations
subcategory: monitoring
description: Distributed tracing, metrics, logs, evaluation, and operational dashboards.
version: 1.0.0
status: extracted
knowledge_type: declarative
tags:
  - monitoring
  - tracing
  - metrics
  - logs
entities:
  - Trace
  - Span
  - Metric
  - Dashboard
  - Evaluation Score
source_documents:
  - docs/Product Requirement Document (PRD).docx
  - docs/User-request-arch-version.png
  - docs/Executive Summary.docx
related_knowledge:
  - KB-OPS-002
  - KB-OPS-003
  - KB-ARCH-003
classification: requires-review
---

# AgentOS Monitoring

## Tracing

- Use OpenTelemetry for end-to-end traces.
- Capture agent ID, model name, tool names, token counts, context ID, request ID, and action spans.
- Record a single trace across user input, model calls, tool calls, decisions, and response.

## Metrics

- Requests per second
- Latency
- Error rates
- Token usage by agent
- Cost
- Evaluation scores
- Throughput
- Tool and provider health

## Dashboards

Prometheus/Grafana and Langfuse-style dashboards are identified for metrics, traces, evaluations, usage, cost, and anomaly review.
