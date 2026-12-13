---
id: KB-GOV-003
title: Knowledge Document Standard
category: governance
subcategory: knowledge-standard
description: Required front matter, knowledge types, and claim-handling standard.
version: 1.0.0
status: extracted
knowledge_type: declarative
tags:
  - governance
  - knowledge-standard
  - provenance
entities:
  - Knowledge Record
  - Source Document
source_documents: []
related_knowledge:
  - KB-GOV-001
classification: unclassified
---

# Knowledge Document Standard

Every generated knowledge document has YAML front matter and a stable ID. Records are separated by a coherent topic and keep source provenance.

## Required Front Matter

- `id`
- `title`
- `category`
- `subcategory`
- `description`
- `version`
- `status`
- `knowledge_type`
- `tags`
- `entities`
- `source_documents`
- `related_knowledge`
- `classification`

## Knowledge Types

- Declarative
- Procedural
- Relational
- Constraint
- Decision
- Contextual

## Claim Handling

Documented claims retain source evidence. Estimates, recommendations, aspirational claims, and inferred relationships are labeled rather than presented as verified facts.
