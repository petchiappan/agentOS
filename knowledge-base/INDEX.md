# AgentOS Knowledge Index

## Application Overview

AgentOS is a vendor-neutral AI Agent Operating System for defining, deploying, running, monitoring, and governing AI agents in enterprise environments. It combines a control plane, runtime plane, model gateway, retrieval and memory, tool integration, guardrails, evaluation, observability, and deployment infrastructure.

## Knowledge Base Purpose

Use this knowledge base to:

- Understand AgentOS architecture and business purpose.
- Identify modules, dependencies, workflows, and constraints.
- Assess implementation impact and security requirements.
- Generate tests and acceptance criteria.
- Support future RAG and knowledge graph implementations.
- Onboard developers without loading the complete repository context.

## Knowledge Categories

- [Governance](00-governance/knowledge-standard.md)
- [Application](01-application/INDEX.md)
- [Architecture](02-architecture/INDEX.md)
- [Business Domain](03-business-domain/INDEX.md)
- [Modules](04-modules/INDEX.md)
- [Data](05-data/INDEX.md)
- [API and Integrations](06-api-integrations/INDEX.md)
- [Security](07-security/INDEX.md)
- [Development](08-development/INDEX.md)
- [Infrastructure](09-infrastructure/INDEX.md)
- [Testing](10-testing/INDEX.md)
- [Operations](11-operations/INDEX.md)
- [Relationships](12-relationships/knowledge-map.md)
- [Retrieval](13-retrieval/retrieval-guidelines.md)
- [Source Inventory](14-validation/source-inventory.json)
- [Source-to-Knowledge Mapping](14-validation/source-mapping.json)

## Domain Glossary

Start with [AgentOS Domain Glossary](03-business-domain/domain-glossary.md).

## Module Navigation

- [Application Modules](01-application/modules.md)
- [Runtime and Workflow Engine](04-modules/runtime-engine.md)
- [Model Gateway](04-modules/model-gateway.md)
- [Retrieval and Memory](04-modules/retrieval-and-memory.md)
- [Tool and Integration Layer](04-modules/tool-and-integration.md)

## Frequently Referenced Knowledge

- [System Architecture](02-architecture/system-architecture.md)
- [Data and Request Flow](02-architecture/data-flow.md)
- [Business Rules](03-business-domain/business-rules.md)
- [Authentication](07-security/authentication.md)
- [Authorization](07-security/authorization.md)
- [Security Controls](07-security/security-controls.md)
- [Error Handling](08-development/error-handling.md)
- [Monitoring](11-operations/monitoring.md)
- [Entity Catalog](12-relationships/entity-catalog.json)
- [Relationship Catalog](12-relationships/relationships.json)

## Recommended Reading Order

1. Application Overview
2. Domain Glossary
3. System Architecture
4. Relevant Module or Workflow
5. Business Rules and Constraints
6. Security and Data Governance
7. API or Infrastructure guidance
8. Testing and Operations
9. Original source documents when verification is required

## Retrieval Instructions

1. Understand the user task.
2. Read this index.
3. Identify the relevant category.
4. Read the category index.
5. Retrieve only relevant knowledge documents.
6. Follow `related_knowledge` links and source references.
7. Validate against application code and runtime behavior.

See [Retrieval Guidelines](13-retrieval/retrieval-guidelines.md).

## Machine-Readable Indexes

- [Knowledge Index](13-retrieval/knowledge-index.json)
- [Document Index](13-retrieval/document-index.json)
- [Tags](13-retrieval/tags.json)
