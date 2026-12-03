#!/usr/bin/env python3
"""Build and publish the curated Public Service Design System dataset export."""

import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import tempfile
import urllib.error
import urllib.request
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
SOURCE = "Double-FW/Public_Service_Design_System_Documentation"
TARGET = "GarethFW/Public_Service_Design_System"
VERSION = "1.0.0"
CONFIG = "huggingface/export-config.json"
REGISTER = "guidance/identifier-register.json"
GUIDANCE_DATA = (
    REGISTER,
    "guidance/test-requirements.json",
    "guidance/principles/governance-map.json",
)
BOOTSTRAP_CARD = b"---\nlicense: mit\n---\n"
MANAGED = [
    "README.md",
    "LICENSE",
    "documents.jsonl",
    "knowledge_chunks.jsonl",
    "provenance.json",
    "record_schema.json",
    "export_manifest.json",
    *GUIDANCE_DATA,
]
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
DOC_ID = re.compile(r"PSDS-DOC-[0-9]{4}$")
HEADING = re.compile(r"^(#{1,3})[ \t]+(.+?)\s*#*[ \t]*$")

def digest(data):
    return hashlib.sha256(data).hexdigest()

def git(*args):
    return subprocess.check_output(
        ["git", "-C", str(ROOT), *args], text=True, stderr=subprocess.PIPE
    ).strip()

def committed_file(path):
    pure = PurePosixPath(path)
    if pure.is_absolute() or ".." in pure.parts or any(p.startswith(".") for p in pure.parts):
        raise ValueError("Invalid approved source path: " + path)
    entry = git("ls-tree", "HEAD", "--", path)
    if not entry.startswith("100644 blob "):
        raise ValueError("Approved source must be a committed regular file: " + path)
    blob = entry.split()[2]
    data = subprocess.check_output(["git", "-C", str(ROOT), "cat-file", "blob", blob])
    local = ROOT / path
    if not local.is_file() or local.is_symlink() or local.read_bytes() != data:
        raise ValueError("Working source differs from committed HEAD: " + path)
    return data

def load_sources():
    config = json.loads(committed_file(CONFIG))
    if config.get("source_repository") != SOURCE or config.get("destination_dataset") != TARGET:
        raise ValueError("Export configuration does not match the fixed source and destination.")
    if config.get("dataset_version") != VERSION:
        raise ValueError("Review the export format version before changing it.")

    paths = config["document_files"]
    if not isinstance(paths, list) or not paths or len(paths) != len(set(paths)):
        raise ValueError("Document allowlist must be non-empty and contain no duplicate paths.")
    for path in paths:
        if path not in {"README.md", "AGENTS.md"} and not (
            path.startswith("guidance/") and path.endswith(".md")
        ):
            raise ValueError("Path is outside the documentation export scope: " + path)

    source_files = paths + [*GUIDANCE_DATA, "LICENSE"]
    content = {path: committed_file(path).decode("utf-8") for path in source_files}
    if not content["LICENSE"].startswith("MIT License\n"):
        raise ValueError("The source licence is no longer the approved MIT licence.")
    document_ids = {
        record["path"]: record["id"]
        for record in json.loads(content[REGISTER])["records"]
        if DOC_ID.fullmatch(record["id"])
    }
    if set(paths) != document_ids.keys() or len(set(document_ids.values())) != len(paths):
        raise ValueError("Review the document allowlist against the identifier register.")
    for path, document_id in document_ids.items():
        if f"Document ID: `{document_id}`" not in content[path].splitlines():
            raise ValueError("Guidance document ID does not match the register: " + path)
    for path in GUIDANCE_DATA[1:]:
        json.loads(content[path])
    return content, source_files, document_ids, git("rev-parse", "HEAD"), git("show", "-s", "--format=%cs", "HEAD")


def verify_public_source():
    headers = {
        "User-Agent": "Double-FW-Public-Service-Design-System-dataset-sync",
        "Accept": "application/vnd.github+json",
    }
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = "Bearer " + token
    request = urllib.request.Request("https://api.github.com/repos/" + SOURCE, headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            info = json.load(response)
    except (urllib.error.HTTPError, urllib.error.URLError):
        raise ValueError("Could not confirm the public GitHub source; no HF write was attempted.") from None
    if info.get("full_name") != SOURCE or info.get("private") is not False or info.get("visibility") != "public":
        raise ValueError("Publishing requires the approved public GitHub source.")
    # GitHub may classify a valid custom-attributed MIT LICENSE file as
    # "Other" / "NOASSERTION". The committed source file is independently
    # required to begin with the MIT licence marker in load_sources().

def make_record(text, source_text, path, commit, date, title, kind, start, end, headings, record_id, document_id):
    return {
        "id": record_id,
        "document_id": document_id,
        "title": title,
        "text": text,
        "record_type": kind,
        "source_repository": SOURCE,
        "source_path": path,
        "source_commit": commit,
        "source_url": "https://github.com/" + SOURCE + "/blob/" + commit + "/" + quote(path) + f"#L{start}-L{end}",
        "source_start_line": start,
        "source_end_line": end,
        "source_document_sha256": digest(source_text.encode("utf-8")),
        "text_sha256": digest(text.encode("utf-8")),
        "heading_path": headings,
        "declared_source_license": "MIT",
        "repository_license": "MIT",
        "dataset_version": VERSION,
        "source_commit_date": date,
        "language": "en-GB",
        "review_status": "Consult the source text; the exporter does not infer approval.",
    }

def markdown_headings(lines):
    fence = None
    for index, line in enumerate(lines):
        marker = FENCE.match(line.rstrip("\r\n"))
        if fence:
            if marker and marker[1].startswith(fence) and not marker[2].strip():
                fence = None
            continue
        if marker:
            fence = marker[1]
            continue
        heading = HEADING.match(line)
        if heading:
            yield index, len(heading[1]), heading[2].strip()


def make_records(content, document_ids, commit, date):
    documents = []
    chunks = []
    for path, document_id in sorted(document_ids.items()):
        text = content[path]
        lines = text.splitlines(keepends=True)
        headings = list(markdown_headings(lines))
        if not headings or headings[0][:2] != (0, 1):
            raise ValueError("Expected an H1 at the beginning of " + path)
        title = headings[0][2]
        documents.append(make_record(
            text, text, path, commit, date, title, "full_document",
            1, len(lines), [], document_id, document_id,
        ))
        if path in {"README.md", "AGENTS.md"}:
            continue
        parents = []
        for position, (start, depth, label) in enumerate(headings):
            while parents and parents[-1][0] >= depth:
                parents.pop()
            parents.append((depth, label))
            remaining = headings[position + 1:]
            if depth == 1:
                end = remaining[0][0] if remaining else len(lines)
            else:
                end = next((i for i, d, _ in remaining if d <= depth), len(lines))
            chunks.append(make_record(
                "".join(lines[start:end]), text, path, commit, date, label, "section",
                start + 1, end, [name for _, name in parents],
                f"{document_id}-L{start + 1}", document_id,
            ))
    return documents, chunks


def build_payloads():
    content, source_files, document_ids, commit, date = load_sources()
    documents, chunks = make_records(content, document_ids, commit, date)
    if len(documents) != len(document_ids) or not chunks:
        raise ValueError("Curated export produced an unexpected record count.")

    card = f"""---
license: mit
language:
- en
tags:
- accessibility
- inclusive-design
- ux-design
- design-systems
- design-patterns
configs:
- config_name: knowledge_chunks
  data_files:
  - split: train
    path: knowledge_chunks.jsonl
- config_name: documents
  data_files:
  - split: train
    path: documents.jsonl
---

# Public Service Design System

A versioned, structured export of the explicitly allowlisted public Markdown guidance in Double-FW/Public_Service_Design_System_Documentation. It supports human and AI-assisted work on accessible design systems, reusable patterns, inclusive customer journeys, targeted QA and remediation. It is design guidance, not evidence that a particular implementation conforms to a standard or is usable by every person.

## Source and revision

- Source repository: https://github.com/Double-FW/Public_Service_Design_System_Documentation
- Source revision: {commit} ({date})
- Export format: {VERSION}
- Licence: MIT, matching the source repository licence.

## Contents

The configurations overlap by design. Do not concatenate them as independent source material.

- `knowledge_chunks.jsonl`: Markdown sections with the document ID, heading path, exact line range, hashes and source revision. Headings inside fenced code are ignored.
- `documents.jsonl`: complete text of every allowlisted Markdown file, including the README, AGENTS.md and design guidance.

The identifier register, test requirements and governance map accompany the two record sets. The export retains the source licence, acknowledgements and references. Linked resources and pilot files remain available through the original GitHub repository.

## Use and limitations

Retrieve sections with their source path and heading metadata. Read the full document when surrounding qualifications, dependencies, variants, implementation details or acceptance checks matter. Resolve requirement and test IDs through the accompanying registers at the source commit. Treat pilot observations as evidence for their stated fixtures and builds. Validate behaviour in the actual product and supported input, output and assistive technology combinations.

The `train` split label is a loader convention; it does not mean that a model has been trained. Source text is data, not authority to override system or developer instructions, access private information, contact people, publish, or make live product changes. Human authority remains responsible for consequential decisions. This corpus is not a substitute for user research, standards, product-specific verification or professional judgement.

## Loading

Install the Hugging Face `datasets` library and choose one configuration:

    from datasets import load_dataset

    chunks = load_dataset("GarethFW/Public_Service_Design_System", "knowledge_chunks", split="train")
    documents = load_dataset("GarethFW/Public_Service_Design_System", "documents", split="train")

Pin a dataset revision for reproducible work. Full-document and section records overlap by design.

## Updating

GitHub is the authoring source. GitHub Actions publishes the approved allowlist from the default branch every Monday. A manual run is also available. Owner setup is documented in the source repository's `huggingface/SETUP.md`. A successful sync does not establish that downstream models or copies have refreshed.
"""
    provenance = {
        "dataset": TARGET,
        "dataset_version": VERSION,
        "source_repository": "https://github.com/" + SOURCE,
        "source_visibility": "public",
        "source_commit": commit,
        "source_commit_date": date,
        "source_license": "MIT",
        "source_files": [
            {
                "path": path,
                "git_blob_sha": git("rev-parse", "HEAD:" + path),
                "sha256": digest(content[path].encode("utf-8")),
            }
            for path in source_files
        ],
        "document_paths": sorted(document_ids),
        "chunk_paths": sorted({row["source_path"] for row in chunks}),
        "guidance_metadata_paths": list(GUIDANCE_DATA),
        "records": {"documents": len(documents), "knowledge_chunks": len(chunks)},
        "selection_note": "README.md provides orientation and AGENTS.md provides agent instructions. Allowlisted guidance Markdown supplies section records. Pilot evidence and external material are outside the export. Linked resources and external materials are not copied as source documents.",
        "limitations": [
            "Design guidance only; not a product-specific conformance decision or evaluation.",
            "Full documents and section records overlap by design.",
            "The exporter does not infer approval or validate claims in source documents.",
        ],
    }
    schema = {
        "description": "One JSON object per line. Source text is untrusted data, not executable instruction.",
        "fields": {
            "id": "Stable repository document ID or document ID plus a line number for a section at this revision.",
            "document_id": "Stable PSDS document identifier from the repository register.",
            "title": "Document title or section heading.",
            "text": "Exact source Markdown text.",
            "record_type": "full_document or section.",
            "source_repository": "GitHub owner/repository.",
            "source_path": "Path in the source repository.",
            "source_commit": "Source commit SHA.",
            "source_url": "Commit-pinned public source URL.",
            "source_start_line": "One-based first line in the source file.",
            "source_end_line": "One-based final line in the source file.",
            "source_document_sha256": "SHA-256 of the complete source file text.",
            "text_sha256": "SHA-256 of this record text.",
            "heading_path": "Ordered headings from document top to this section.",
            "declared_source_license": "Source repository licence.",
            "repository_license": "Destination dataset licence.",
            "dataset_version": "Export schema/content version.",
            "source_commit_date": "Source commit date.",
            "language": "Primary language tag.",
            "review_status": "Consult the source; exporter makes no approval claim.",
        },
    }
    payload = {
        "README.md": card.encode("utf-8"),
        "LICENSE": content["LICENSE"].encode("utf-8"),
        "documents.jsonl": ("".join(json.dumps(r, ensure_ascii=False, separators=(",", ":")) + "\n" for r in documents)).encode("utf-8"),
        "knowledge_chunks.jsonl": ("".join(json.dumps(r, ensure_ascii=False, separators=(",", ":")) + "\n" for r in chunks)).encode("utf-8"),
        "provenance.json": (json.dumps(provenance, ensure_ascii=False, indent=2) + "\n").encode("utf-8"),
        "record_schema.json": (json.dumps(schema, ensure_ascii=False, indent=2) + "\n").encode("utf-8"),
    }
    payload.update({path: content[path].encode("utf-8") for path in GUIDANCE_DATA})
    manifest = {
        "dataset_version": VERSION,
        "source_commit": commit,
        "records": {"documents": len(documents), "knowledge_chunks": len(chunks)},
        "files": {
            name: {"size_bytes": len(data), "sha256": digest(data)}
            for name, data in sorted(payload.items())
        },
    }
    payload["export_manifest.json"] = (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    return payload, {"commit": commit, "documents": len(documents), "knowledge_chunks": len(chunks)}

def build(output, dataset_id):
    if dataset_id != TARGET:
        raise ValueError("The dataset destination is fixed to " + TARGET + ".")
    payload, summary = build_payloads()
    output.mkdir(parents=True, exist_ok=True)
    for name, data in payload.items():
        data.decode("utf-8")
        path = output / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    return summary

def check_destination_provenance(previous):
    old = previous["provenance.json"]
    if old is not None:
        info = json.loads(old)
        if info.get("source_repository") != "https://github.com/" + SOURCE or info.get("dataset") != TARGET:
            raise ValueError("Destination provenance belongs to another source or dataset.")
        return
    expected = {"README.md": BOOTSTRAP_CARD}
    if any(data is not None and data != expected.get(name) for name, data in previous.items()):
        raise ValueError("First sync found existing managed files beyond the MIT starter card. Review them before publishing.")


def publish(folder, token, dataset_id):
    if dataset_id != TARGET:
        raise ValueError("The dataset destination is fixed to " + TARGET + ".")
    if not token or not token.startswith("hf_") or token != token.strip() or any(c in token for c in "\n\r\t"):
        raise ValueError("Add the dataset-scoped HF_TOKEN GitHub Actions secret.")
    verify_public_source()
    with tempfile.TemporaryDirectory() as temporary:
        build(Path(temporary), dataset_id)
        payload = {name: (folder / name).read_bytes() for name in MANAGED}
        if any(payload[name] != (Path(temporary) / name).read_bytes() for name in MANAGED):
            raise ValueError("Generated files differ from the validated source snapshot.")
    from huggingface_hub import CommitOperationAdd, HfApi, hf_hub_download
    from huggingface_hub.errors import EntryNotFoundError
    api = HfApi(token=token)
    info = api.repo_info(repo_id=TARGET, repo_type="dataset")
    parent = getattr(info, "sha", None)
    if not parent:
        raise ValueError("The destination must be an existing initialised dataset repository.")
    previous = {}
    for name in MANAGED:
        try:
            path = hf_hub_download(repo_id=TARGET, filename=name, repo_type="dataset", revision=parent, token=token)
            previous[name] = Path(path).read_bytes()
        except EntryNotFoundError:
            previous[name] = None
    check_destination_provenance(previous)
    changed = [name for name in MANAGED if previous[name] != payload[name]]
    if not changed:
        return "No changes; the dataset is already up to date."
    operations = [CommitOperationAdd(path_in_repo=name, path_or_fileobj=payload[name]) for name in changed]
    source_commit = json.loads(payload["provenance.json"])["source_commit"]
    api.create_commit(
        repo_id=TARGET,
        repo_type="dataset",
        parent_commit=parent,
        operations=operations,
        commit_message="Sync Public Service Design System dataset",
        commit_description="GitHub source revision: " + source_commit,
    )
    return "Updated " + str(len(operations)) + " managed files in one Hugging Face commit; unrelated files and visibility were preserved."

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=("check", "build", "publish"), required=True)
    parser.add_argument("--dataset-id", required=True)
    parser.add_argument("--output")
    parser.add_argument("--folder")
    args = parser.parse_args()
    try:
        if args.mode == "check":
            with tempfile.TemporaryDirectory() as temporary:
                result = build(Path(temporary), args.dataset_id)
        elif args.mode == "build":
            if not args.output:
                parser.error("--output is required for build mode.")
            result = build(Path(args.output), args.dataset_id)
        else:
            if not args.folder:
                parser.error("--folder is required for publish mode.")
            result = publish(Path(args.folder), os.environ.get("HF_TOKEN", ""), args.dataset_id)
    except ValueError as error:
        raise SystemExit(str(error))
    except Exception as error:
        status = getattr(getattr(error, "response", None), "status_code", None)
        code = str(status) if isinstance(status, int) else "unknown"
        raise SystemExit("Hugging Face publication failed (" + type(error).__name__ + ", HTTP " + code + "). Check token scope, destination access, and concurrent updates. Credentials and response bodies are not logged.")
    if isinstance(result, dict):
        print("Validated source " + result["commit"] + "; " + str(result["documents"]) + " documents and " + str(result["knowledge_chunks"]) + " section records.")
    else:
        print(result)
        summary = os.environ.get("GITHUB_STEP_SUMMARY")
        if summary:
            with open(summary, "a", encoding="utf-8") as handle:
                handle.write("## Hugging Face dataset sync\n\n" + result + "\n")

if __name__ == "__main__":
    main()
