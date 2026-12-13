---
id: KB-GOV-002
title: Knowledge Base Maintenance Policy
category: governance
subcategory: maintenance
description: Incremental source change handling and knowledge lifecycle policy.
version: 1.0.0
status: extracted
knowledge_type: procedural
tags:
  - maintenance
  - incremental
  - hashes
  - stale
entities:
  - Source Document
  - Knowledge Record
  - Relationship
source_documents: []
related_knowledge:
  - KB-GOV-001
classification: unclassified
---

# Knowledge Base Maintenance Policy

## Change Detection

On subsequent executions:

1. Inventory source files recursively.
2. Calculate SHA-256 hashes.
3. Compare against the source inventory.
4. Classify each source as new, modified, deleted, or unchanged.
5. Process only affected knowledge records and dependencies.
6. Preserve stable knowledge IDs.
7. Revalidate relationships and source mappings.
8. Mark stale records when source evidence is removed.

## Manual Knowledge

Do not silently delete manually maintained knowledge. A stale or conflicting record must be flagged for human review before removal or replacement.

## Change Reporting

Maintain generation history and source-to-knowledge mappings in the manifest and validation reports.
