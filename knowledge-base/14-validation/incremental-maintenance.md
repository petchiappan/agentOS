---
id: KB-VAL-005
title: Incremental Knowledge Maintenance
category: validation
subcategory: maintenance
description: Procedure for processing changed, added, deleted, or unchanged source documents.
version: 1.0.0
status: extracted
knowledge_type: procedural
tags:
  - maintenance
  - incremental
  - source-hash
  - stale
entities:
  - Source Document
  - Knowledge Record
  - Relationship
  - Knowledge Index
source_documents: []
related_knowledge:
  - KB-GOV-002
  - KB-VAL-004
  - KB-VAL-006
classification: unclassified
---

# Incremental Knowledge Maintenance

## Change Detection

For each supported source document:

1. Recalculate its SHA-256 hash.
2. Compare it with `source-inventory.json`.
3. Classify the document as:
   - New
   - Modified
   - Deleted
   - Unchanged
4. Identify knowledge records mapped to the source.
5. Identify relationships and tags connected to those records.

## Incremental Processing

- Process only affected sources and their directly dependent knowledge records.
- Preserve existing stable knowledge IDs.
- Update source-to-knowledge mappings.
- Revalidate source evidence and claims.
- Regenerate machine-readable indexes.
- Re-run the local deterministic validator.

## Stale Knowledge

If a source is deleted or materially modified:

- Mark affected records stale or conflict pending review.
- Do not silently delete manually maintained knowledge.
- Record the affected IDs and relationships in the change report.

## Source IDs

Preserve existing document IDs in `source-inventory.json`. Assign new IDs only to new source documents.
