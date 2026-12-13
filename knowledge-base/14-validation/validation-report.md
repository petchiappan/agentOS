---
id: KB-VAL-004
title: Knowledge Base Validation Report
category: validation
subcategory: validation
description: Deterministic Stage 6 validation results.
version: 1.0.0
status: extracted
knowledge_type: declarative
tags:
  - validation
  - JSON
  - Markdown
  - hashes
entities:
  - Validator
  - Source Inventory
  - Knowledge Index
source_documents: []
related_knowledge:
  - KB-VAL-001
  - KB-VAL-002
  - KB-VAL-003
classification: unclassified
---

# Knowledge Base Validation Report

## Summary

Stage 6 validation completed deterministically using the local Python validator.

## Validation Results

| Check | Result |
|---|---|
| Source documents discovered | 9 |
| Source hashes verified | 9 / 9 |
| JSON files validated | 7 / 7 |
| Markdown files inspected | 58 |
| Knowledge front matter missing | 0 |
| Duplicate knowledge IDs | 0 |
| Broken Markdown links | 0 |
| Sensitive-value exposures detected | 0 |
| Unknown entity references | 0 |
| Orphan knowledge records | 0 |
| Source documents unreferenced | 0 |
| Knowledge records indexed | 50 |
| Entities extracted | 48 |
| Documented relationships | 42 |
| Inferred relationships | 3 |

## Duplicate Records

No exact duplicate knowledge records or knowledge IDs were detected. Potentially overlapping executive and canvas sources are retained and flagged for human review.

## Conflicts

Conflicts and ambiguities are recorded in [Conflicts](conflicts.md). Cost scenarios are kept separate, and compliance claims are marked as aspirational.

## Unsupported Claims

No unsupported credential or secret exposure was detected. Compliance certification and implementation status remain unverified where source evidence is insufficient.

## Recommendations

1. Obtain authoritative confirmation of the executive summary and overlapping revisions.
2. Replace scale-dependent cost estimates with a versioned financial model.
3. Add physical data and API schemas.
4. Add exact role mappings and security control attestations.
5. Add test thresholds and operational recovery objectives.
6. Verify all 3 inferred relationships before ontology promotion.
