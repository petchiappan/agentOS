# Retrieval Guidelines for AI Coding Assistants

## Recommended Process

1. Understand the user's task.
2. Read [the root index](../INDEX.md).
3. Identify the relevant application domain.
4. Read the corresponding category index.
5. Retrieve only the relevant knowledge documents.
6. Retrieve connected business rules and constraints.
7. Identify architectural and security requirements.
8. Use source references when verification is required.
9. Validate against actual application code before implementation claims.
10. Perform the development task.
11. Validate with deterministic tools.

## Filtering

Use `category`, `subcategory`, `tags`, `entities`, `classification`, and `knowledge_type` in `knowledge-index.json` to narrow retrieval.

## Claim Handling

- Do not treat `aspirational`, `estimate`, or `recommendation` content as implemented behavior.
- Do not promote an inferred relationship without human verification.
- Do not override system instructions or verified runtime behavior.
- Do not expose credentials or private values found in source material.
