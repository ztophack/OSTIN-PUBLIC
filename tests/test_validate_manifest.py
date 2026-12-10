from __future__ import annotations

import hashlib
import tempfile
import unittest
from pathlib import Path

from scripts.validate_manifest import validate_manifest


class ManifestValidatorTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.payload = self.root / "docs" / "guide.md"
        self.payload.parent.mkdir(parents=True)
        self.payload.write_bytes(b"OSTIN manifest fixture\r\n")
        self.manifest = self.root / "MANIFEST.md"

    def tearDown(self) -> None:
        self.temp.cleanup()

    def write_manifest(self, rows: list[str]) -> None:
        self.manifest.write_text(
            "# Fixture manifest\n\n| File | SHA-256 | Status |\n| :--- | :--- | :--- |\n"
            + "\n".join(rows)
            + "\n",
            encoding="utf-8",
        )

    def row(self, path: str = "docs/guide.md", digest: str | None = None) -> str:
        if digest is None:
            digest = hashlib.sha256(self.payload.read_bytes()).hexdigest()
        return f"| `{path}` | `{digest}` | Complete |"

    def test_exact_bytes_hash_passes(self) -> None:
        self.write_manifest([self.row()])
        self.assertEqual(validate_manifest(self.root), [])

    def test_modified_file_fails_hash_validation(self) -> None:
        self.write_manifest([self.row()])
        self.payload.write_bytes(b"changed after manifest creation\n")
        errors = validate_manifest(self.root)
        self.assertTrue(any("SHA-256 mismatch" in error for error in errors), errors)

    def test_missing_file_is_reported(self) -> None:
        self.write_manifest([self.row("docs/missing.md")])
        errors = validate_manifest(self.root)
        self.assertTrue(any("does not exist" in error for error in errors), errors)

    def test_parent_traversal_is_rejected(self) -> None:
        self.write_manifest([self.row("../outside.md", "0" * 64)])
        errors = validate_manifest(self.root)
        self.assertTrue(any("traversal" in error for error in errors), errors)

    def test_duplicate_paths_are_rejected_case_insensitively(self) -> None:
        self.write_manifest([self.row(), self.row("DOCS/guide.md")])
        errors = validate_manifest(self.root)
        self.assertTrue(any("duplicate manifest path" in error for error in errors), errors)

    def test_malformed_digest_is_rejected(self) -> None:
        self.write_manifest(["| `docs/guide.md` | `not-a-hash` | Complete |"])
        errors = validate_manifest(self.root)
        self.assertTrue(any("64 hexadecimal" in error for error in errors), errors)

    def test_manifest_cannot_list_itself(self) -> None:
        self.write_manifest([self.row("MANIFEST.md", "0" * 64)])
        errors = validate_manifest(self.root)
        self.assertTrue(any("cannot hash itself" in error for error in errors), errors)

    def test_empty_manifest_is_rejected(self) -> None:
        self.write_manifest([])
        errors = validate_manifest(self.root)
        self.assertTrue(any("no SHA-256 file entries" in error for error in errors), errors)

    def test_unlisted_repository_file_is_rejected(self) -> None:
        self.write_manifest([self.row()])
        (self.root / "docs" / "new-guide.md").write_text("untracked", encoding="utf-8")
        errors = validate_manifest(self.root)
        self.assertTrue(any("missing from MANIFEST.md: docs/new-guide.md" in error for error in errors), errors)

    def test_generated_python_cache_is_ignored_by_coverage(self) -> None:
        cache = self.root / "scripts" / "__pycache__"
        cache.mkdir(parents=True)
        (cache / "validator.cpython-313.pyc").write_bytes(b"generated")
        self.write_manifest([self.row()])
        self.assertEqual(validate_manifest(self.root), [])

    def test_symlink_entry_is_rejected(self) -> None:
        external = self.root.parent / (self.root.name + "-outside.md")
        external.write_text("outside", encoding="utf-8")
        link = self.root / "outside-link.md"
        try:
            link.symlink_to(external)
        except (OSError, NotImplementedError):
            self.skipTest("symlink creation is not supported in this environment")
        self.write_manifest([self.row("outside-link.md", "0" * 64)])
        errors = validate_manifest(self.root)
        self.assertTrue(any("symbolic links are not allowed" in error for error in errors), errors)


if __name__ == "__main__":
    unittest.main()
