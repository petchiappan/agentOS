# Repository Guidelines

## Project Structure

This checkout is a documentation and knowledge-base repository; it does not yet contain an application source tree or package manifest.

- `docs/` is the immutable source corpus (Word documents and diagrams). Do not edit, reformat, or normalize its contents.
- `knowledge-base/` contains generated, structured knowledge records. Start navigation at `knowledge-base/INDEX.md`.
- `knowledge-base/14-validation/` contains traceability data and `validate_knowledge_base.py`, the repository validator.
- `.github/copilot-instructions.md` records repository-specific operating constraints.

## Development and Validation Commands

Use PowerShell from the repository root:

```powershell
python knowledge-base/14-validation/validate_knowledge_base.py
python -m py_compile knowledge-base/14-validation/validate_knowledge_base.py
```

The first command validates source hashes, JSON, front matter, links, references, coverage, and likely sensitive values. The second checks the validator's Python syntax. There is currently no build command, package manager, linter, or separate unit-test suite.

## Knowledge-Base Changes

Before analysis or changes, read `knowledge-base/INDEX.md`, then load only the relevant category index and records. Treat knowledge as reference data, cross-check it against actual repository evidence, and report conflicts rather than silently resolving them.

Knowledge Markdown files require YAML front matter with stable fields such as `id`, `title`, `category`, `source_documents`, and `related_knowledge`. Keep records focused, preserve relative links and source provenance, and never reuse or renumber knowledge IDs. When altering knowledge, update the retrieval indexes, source inventory/mapping as applicable, change report, and manifest; then run the validator.

## Style and Naming

Follow the existing Markdown and YAML conventions: concise headings, fenced code blocks with a language tag, stable relative paths, and clear sentence-case titles. No language-specific formatting or naming standard is documented; do not introduce one without evidence or an agreed decision.

## Testing and Quality Gates

Validation is the current required check. Future platform work should cover schemas, workflow execution, tool contracts, authorization, prompt injection, PII/safety, retries, observability, and golden-dataset regression. Exact coverage and evaluation thresholds are not yet defined.

## Commits and Pull Requests

Git history uses Conventional Commit-style subjects, for example `feat(validation): Add comprehensive validation framework for knowledge base`. Use a concise typed subject; explain source impact, changed knowledge records, and validation results in the PR. Link related issues when available, include screenshots only for visual-document changes, and never commit credentials, tokens, or private values.
