# AgentOS Knowledge Base

This knowledge base is the normalized, traceable knowledge layer for AgentOS. It supports application understanding, developer onboarding, impact analysis, implementation, security remediation, testing, operations, retrieval-augmented generation, and future ontology or knowledge graph generation.

## Maintenance

On subsequent runs:

1. Reinventory `docs/`.
2. Compare SHA-256 hashes with `14-validation/source-inventory.json`.
3. Classify sources as new, modified, deleted, or unchanged.
4. Regenerate only affected knowledge records and dependencies.
5. Preserve stable knowledge IDs.
6. Revalidate relationships and Markdown links.
7. Regenerate `13-retrieval/` indexes.
8. Record the change set in `14-validation/change-report.md`.
9. Do not silently delete manually maintained knowledge.

## Start Here

- [Central Knowledge Index](INDEX.md)
- [Retrieval Guidelines](13-retrieval/retrieval-guidelines.md)
- [Source Inventory](14-validation/source-inventory.json)
- [Source-to-Knowledge Mapping](14-validation/source-mapping.json)
- [Entity Catalog](12-relationships/entity-catalog.json)
- [Relationship Catalog](12-relationships/relationships.json)

## Scope

The knowledge is extracted only from `docs/` source documents. It must be validated against application code and runtime behavior before implementation claims.

## Classification

- `documented`: explicit source evidence
- `estimate`: scenario or financial projection
- `aspirational`: intended posture or objective, not evidence of implementation
- `recommendation`: suggested practice
- `inferred`: interpretation not promoted until human verification
- `requires-review`: source or claim needs owner review
