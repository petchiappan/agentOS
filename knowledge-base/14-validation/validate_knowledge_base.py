import hashlib
import json
import re
from pathlib import Path
from urllib.parse import unquote


ROOT = Path(r"D:\POC\AgentOS")
KB = ROOT / "knowledge-base"
DOCS = ROOT / "docs"


def load_json(path):
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def frontmatter(text):
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    return match.group(1) if match else None


def frontmatter_value(metadata, key):
    if not metadata:
        return None
    match = re.search(r"^" + re.escape(key) + r":\s*(.+)$", metadata, re.M)
    return match.group(1).strip().strip('"') if match else None


inventory = load_json(KB / "14-validation/source-inventory.json")
inventory_by_id = {item["id"]: item for item in inventory["documents"]}

source_hash_mismatches = []
for item in inventory["documents"]:
    source = ROOT / item["relative_source_path"].replace("/", "\\")
    if not source.exists():
        source_hash_mismatches.append(item["id"] + ": missing")
        continue
    actual = hashlib.sha256(source.read_bytes()).hexdigest()
    if actual != item["content_hash_sha256"]:
        source_hash_mismatches.append(item["id"] + ": hash mismatch")

json_files = sorted(KB.rglob("*.json"))
invalid_json = []
for path in json_files:
    try:
        load_json(path)
    except Exception as exc:
        invalid_json.append(str(path.relative_to(KB)) + ": " + str(exc))

markdown_files = sorted(KB.rglob("*.md"))
knowledge_ids = []
missing_frontmatter = []
source_references = set()
broken_links = []

for path in markdown_files:
    text = path.read_text(encoding="utf-8")
    metadata = frontmatter(text)
    if not metadata:
        relative = str(path.relative_to(KB)).replace("\\", "/")
        if path.name not in {"README.md", "INDEX.md", "retrieval-guidelines.md"}:
            missing_frontmatter.append(relative)
        continue
    knowledge_id = frontmatter_value(metadata, "id")
    if knowledge_id:
        knowledge_ids.append(knowledge_id)

    for target in re.findall(r"\]\(([^)]+)\)", text):
        if "://" in target or target.startswith("#"):
            continue
        resolved = (path.parent / unquote(target)).resolve()
        if not resolved.exists():
            broken_links.append(str(path.relative_to(KB)) + " -> " + target)

    lines = metadata.splitlines()
    for index, line in enumerate(lines):
        if not re.match(r"^source_documents:\s*(?:$|\[\])", line):
            continue
        if re.match(r"^source_documents:\s*\[\]", line):
            break
        next_index = index + 1
        while next_index < len(lines) and re.match(r"^\s+-\s+", lines[next_index]):
            source_references.add(
                re.sub(r"^\s+-\s+", "", lines[next_index]).strip()
            )
            next_index += 1

id_counts = {}
for knowledge_id in knowledge_ids:
    id_counts[knowledge_id] = id_counts.get(knowledge_id, 0) + 1
duplicate_ids = sorted(key for key, count in id_counts.items() if count > 1)

entity_catalog = load_json(KB / "12-relationships/entity-catalog.json")
relationship_catalog = load_json(KB / "12-relationships/relationships.json")
entity_ids = {item["id"] for item in entity_catalog["entities"]}
unknown_entity_references = []
for relationship in (
    relationship_catalog["documented_relationships"]
    + relationship_catalog["inferred_relationships_pending_verification"]
):
    if relationship["source"] not in entity_ids:
        unknown_entity_references.append(relationship["source"])
    if relationship["target"] not in entity_ids:
        unknown_entity_references.append(relationship["target"])
unknown_entity_references = sorted(set(unknown_entity_references))

secret_patterns = [
    r"(?i)\b(api[_-]?key|password|private[_-]?key|client[_-]?secret)\s*[:=]\s*\S+",
    r"(?i)(sk-[A-Za-z0-9]{20,}|gh[pousr]_[A-Za-z0-9]{20,})",
]
sensitive_exposure = []
for path in sorted(list(DOCS.rglob("*")) + list(KB.rglob("*"))):
    if not path.is_file():
        continue
    if path.suffix.lower() not in {".md", ".json", ".yaml", ".yml", ".txt"}:
        continue
    try:
        text = path.read_text(encoding="utf-8")
    except Exception:
        continue
    for pattern in secret_patterns:
        if re.search(pattern, text):
            sensitive_exposure.append(str(path.relative_to(ROOT)))
            break

source_documents = {item["relative_source_path"] for item in inventory["documents"]}
unreferenced_sources = sorted(source_documents - source_references)

knowledge_index = load_json(KB / "13-retrieval/knowledge-index.json")
knowledge_index_ids = {item["knowledge_id"] for item in knowledge_index["records"]}
orphan_knowledge_ids = sorted(set(knowledge_ids) - knowledge_index_ids)

result = {
    "json_files": len(json_files),
    "invalid_json": invalid_json,
    "markdown_files": len(markdown_files),
    "missing_frontmatter": missing_frontmatter,
    "duplicate_knowledge_ids": duplicate_ids,
    "broken_markdown_links": broken_links,
    "source_hash_mismatches": source_hash_mismatches,
    "source_documents": len(source_documents),
    "source_documents_referenced": len(source_documents - set(unreferenced_sources)),
    "unreferenced_sources": unreferenced_sources,
    "entities": len(entity_catalog["entities"]),
    "documented_relationships": len(
        relationship_catalog["documented_relationships"]
    ),
    "inferred_relationships": len(
        relationship_catalog["inferred_relationships_pending_verification"]
    ),
    "unknown_entity_references": unknown_entity_references,
    "sensitive_exposure": sorted(set(sensitive_exposure)),
    "knowledge_index_records": len(knowledge_index["records"]),
    "orphan_knowledge_ids": orphan_knowledge_ids,
}

print(json.dumps(result, indent=2))
