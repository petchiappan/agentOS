---
id: KB-MOD-003
title: Retrieval and Memory
category: modules
subcategory: retrieval
description: Short-term context, vector memory, ingestion, indexing, and retrieval.
version: 1.0.0
status: extracted
knowledge_type: declarative
tags:
  - RAG
  - memory
  - vector-search
  - embeddings
entities:
  - Context Manager
  - Ingestion Pipeline
  - Vector Store
  - Retrieval Engine
source_documents:
  - docs/Product Requirement Document (PRD).docx
  - docs/Arch1.png
  - docs/User-request-arch-version.png
related_knowledge:
  - KB-DATA-001
  - KB-ARCH-003
classification: requires-review
---

# Retrieval and Memory

## Short-Term Memory

- Keep the configured number of recent conversation turns.
- Enforce a configurable token limit.
- Reload session state after runtime replacement.

## Long-Term Memory

- Persist facts or summaries in a vector database.
- Retrieve semantically relevant memories for each run.
- Incorporate retrieved content into model context where policy permits.

## Ingestion

The architecture identifies extraction, parsing, chunking, embedding, metadata indexing, and updates.

## Retrieval

- Semantic or hybrid search
- Metadata filtering
- Reranking
- Token-budget management
- Top-k/diversity selection

## Failure Behavior

If a memory database query times out, skip retrieval and explicitly note the limitation in the answer.
