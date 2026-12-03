"""Regression checks for the curated export and its publish safeguards."""

import hashlib
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from types import ModuleType, SimpleNamespace
import unittest
from unittest.mock import Mock, patch

from scripts import sync_huggingface as sync


class SyncTests(unittest.TestCase):
    def test_headings_inside_fences_stay_in_the_same_section(self):
        text = "# Guide\n\n## Implementation\n````markdown\n### Example\n```\n````\n### Verify\nCheck focus.\n"
        documents, sections = sync.make_records(
            {"guidance/example.md": text}, {"guidance/example.md": "PSDS-DOC-9999"},
            "commit", "2026-12-03",
        )
        self.assertEqual(documents[0]["text"], text)
        self.assertEqual([row["title"] for row in sections], ["Guide", "Implementation", "Verify"])
        self.assertIn("### Example\n```\n````\n", sections[1]["text"])
        self.assertEqual(sections[2]["heading_path"], ["Guide", "Implementation", "Verify"])

    def test_export_preserves_exact_source_text_and_registers(self):
        payload, summary = sync.build_payloads()
        self.assertEqual(set(payload), set(sync.MANAGED))
        manifest = json.loads(payload["export_manifest.json"])
        documents = {
            row["document_id"]: row for row in map(json.loads, payload["documents.jsonl"].splitlines())
        }
        self.assertEqual(len(documents), summary["documents"])
        for row in map(json.loads, payload["knowledge_chunks.jsonl"].splitlines()):
            parent = documents[row["document_id"]]
            lines = parent["text"].splitlines(keepends=True)
            original = "".join(lines[row["source_start_line"] - 1:row["source_end_line"]])
            self.assertEqual(row["text"], original)
            self.assertEqual(row["heading_path"][0], parent["title"])
            self.assertTrue(row["source_path"].startswith("guidance/"))
        for name in (*sync.GUIDANCE_DATA, "LICENSE"):
            self.assertEqual(payload[name], sync.committed_file(name))
        for name, details in manifest["files"].items():
            self.assertEqual(hashlib.sha256(payload[name]).hexdigest(), details["sha256"])

    def test_wrong_target_and_missing_token_fail_before_network(self):
        with patch.object(sync, "verify_public_source") as verify:
            with self.assertRaisesRegex(ValueError, "destination is fixed"):
                sync.publish(Path("."), "hf_example", "GarethFW/other")
            with self.assertRaisesRegex(ValueError, "HF_TOKEN"):
                sync.publish(Path("."), "", sync.TARGET)
            verify.assert_not_called()

    def test_publish_adds_only_managed_files_and_repeated_run_is_a_noop(self):
        class MissingFile(Exception):
            pass

        hub = ModuleType("huggingface_hub")
        errors = ModuleType("huggingface_hub.errors")
        errors.EntryNotFoundError = MissingFile
        api = Mock()
        api.repo_info.return_value = SimpleNamespace(sha="destination-head")
        hub.HfApi = Mock(return_value=api)
        hub.CommitOperationAdd = SimpleNamespace

        with TemporaryDirectory() as temp:
            output = Path(temp) / "export"
            sync.build(output, sync.TARGET)
            starter = Path(temp) / "starter.md"
            starter.write_bytes(sync.BOOTSTRAP_CARD)

            def download(**kwargs):
                if kwargs["filename"] == "README.md":
                    return starter
                raise MissingFile

            hub.hf_hub_download = download
            with patch.dict(sys.modules, {"huggingface_hub": hub, "huggingface_hub.errors": errors}):
                with patch.object(sync, "verify_public_source"):
                    self.assertIn("Updated", sync.publish(output, "hf_example", sync.TARGET))
                    kwargs = api.create_commit.call_args.kwargs
                    self.assertEqual(kwargs["parent_commit"], "destination-head")
                    self.assertEqual({op.path_in_repo for op in kwargs["operations"]}, set(sync.MANAGED))
                    hub.hf_hub_download = lambda **kwargs: output / kwargs["filename"]
                    self.assertIn("already up to date", sync.publish(output, "hf_example", sync.TARGET))
                    api.create_commit.assert_called_once()
                    (output / "README.md").write_text("Tampered output")
                    with self.assertRaisesRegex(ValueError, "differ"):
                        sync.publish(output, "hf_example", sync.TARGET)
                    api.create_commit.assert_called_once()

    def test_first_publish_preserves_custom_cards_and_rejects_foreign_provenance(self):
        previous = dict.fromkeys(sync.MANAGED)
        previous["README.md"] = b"Another dataset"
        with self.assertRaisesRegex(ValueError, "First sync"):
            sync.check_destination_provenance(previous)
        previous["provenance.json"] = b'{"source_repository": "Double-FW/AnotherRepo"}'
        with self.assertRaisesRegex(ValueError, "another source"):
            sync.check_destination_provenance(previous)
