---
id: KB-INT-002
title: AgentOS External Systems
category: api-integrations
subcategory: external-systems
description: External model, identity, tool, data, storage, and infrastructure systems.
version: 1.0.0
status: extracted
knowledge_type: declarative
tags:
  - external-systems
  - integrations
  - dependencies
entities:
  - LLM Provider
  - Identity Provider
  - MCP Tool
  - Enterprise Database
  - Object Storage
source_documents:
  - docs/Arch1.png
  - docs/User-request-arch-version.png
  - docs/Executive Summary.docx
  - docs/User Journey Map.docx
related_knowledge:
  - KB-INT-001
  - KB-APP-002
classification: requires-review
---

# AgentOS External Systems

## Models

- OpenAI
- Anthropic
- Google/Gemini
- AWS Bedrock
- Azure OpenAI
- Meta/Llama
- Ollama
- Other local or self-hosted providers

## Identity

- Cognito
- OIDC/OAuth providers
- Keycloak
- Enterprise IAM

## Tools and APIs

- Search APIs
- Internal order and CRM APIs
- Salesforce
- SQL and enterprise databases
- MCP tool servers
- Custom REST services
- Webhooks and events

## Data and Storage

- PostgreSQL
- PGVector
- S3-compatible object storage
- Vector databases
- Cache providers
- Tracing and metrics backends

## Infrastructure

- Kubernetes
- Docker
- Cloud infrastructure
- Private/on-premises infrastructure
- CI/CD systems
- Temporal

## Source References

- [Architecture Diagrams](../../docs/Arch1.png)
- [Executive Summary](../../docs/Executive%20Summary.docx)
- [User Journey Map](../../docs/User%20Journey%20Map.docx)
