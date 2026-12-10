"""Validate SHA-256 entries in OSTIN-PUBLIC's Markdown manifest.

The manifest is intentionally plain Markdown so it remains readable without
additional dependencies. Hashes are calculated over the exact file bytes.
"""
from __future__ import annotations

import argparse
import hashlib
import re
import sys
from pathlib import Path, PurePosixPath

_ROW = re.compile(r"^\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*$")
_CODE_PATH = re.compile(r"^`([^`]+)`$")
_CODE_HASH = re.compile(r"^`([0-9a-fA-F]{64})`$")


def _inside_root(path: Path, root: Path) -> bool:
    try:
        path.relative_to(root)
    except ValueError:
        return False
    return True


def _safe_manifest_target(root: Path, relative: str, manifest: Path) -> tuple[Path | None, str | None]:
    """Resolve one manifest path without allowing traversal or symlink escape."""
    if not relative or "\\" in relative or "\x00" in relative:
        return None, "path is empty or contains an unsupported separator/control character"

    posix = PurePosixPath(relative)
    if posix.is_absolute() or any(part in {"", ".", ".."} for part in posix.parts):
        return None, "path must be a normalized relative path without traversal"
    if re.match(r"^[A-Za-z]:", relative):
        return None, "drive-qualified paths are not allowed"

    candidate = root.joinpath(*posix.parts)
    current = root
    for part in posix.parts:
        current = current / part
        if current.is_symlink():
            return None, "symbolic links are not allowed in manifest entries"

    try:
        resolved = candidate.resolve(strict=True)
    except FileNotFoundError:
        return None, "file does not exist"
    except OSError as exc:
        return None, f"cannot resolve file: {exc}"

    if not _inside_root(resolved, root):
        return None, "resolved file escapes the repository root"
    if resolved == manifest:
        return None, "the manifest cannot hash itself"
    if not resolved.is_file():
        return None, "manifest entry is not a regular file"
    return resolved, None


def validate_manifest(root: Path, manifest_name: str = "MANIFEST.md") -> list[str]:
    """Return all manifest validation errors; an empty list means success."""
    errors: list[str] = []
    try:
        root = root.resolve(strict=True)
    except OSError as exc:
        return [f"repository root is unavailable: {exc}"]
    if not root.is_dir():
        return ["repository root is not a directory"]

    manifest_candidate = root / manifest_name
    if Path(manifest_name).is_absolute() or "\\" in manifest_name:
        return ["manifest path must be relative to repository root"]
    try:
        manifest = manifest_candidate.resolve(strict=True)
    except OSError as exc:
        return [f"manifest is unavailable: {exc}"]
    if not _inside_root(manifest, root) or not manifest.is_file() or manifest_candidate.is_symlink():
        return ["manifest must be a regular file inside repository root and not a symlink"]

    try:
        lines = manifest.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeError) as exc:
        return [f"manifest is not readable UTF-8: {exc}"]

    entries: list[tuple[int, str, str]] = []
    seen: set[str] = set()
    for number, line in enumerate(lines, start=1):
        if not line.lstrip().startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        # Header/separator rows are ignored; candidate file rows must have a
        # backtick-delimited path in the first cell.
        if not cells or "`" not in cells[0]:
            continue
        match = _ROW.fullmatch(line.strip())
        if match is None:
            errors.append(f"line {number}: malformed manifest table row")
            continue
        path_cell, hash_cell, status_cell = match.groups()
        path_match = _CODE_PATH.fullmatch(path_cell.strip())
        hash_match = _CODE_HASH.fullmatch(hash_cell.strip())
        if path_match is None:
            errors.append(f"line {number}: file path must be enclosed in Markdown code ticks")
            continue
        if hash_match is None:
            errors.append(f"line {number}: SHA-256 must be 64 hexadecimal characters in code ticks")
            continue
        if not status_cell.strip():
            errors.append(f"line {number}: status cell is empty")
            continue

        relative = path_match.group(1)
        key = relative.casefold()
        if key in seen:
            errors.append(f"line {number}: duplicate manifest path: {relative}")
            continue
        seen.add(key)
        entries.append((number, relative, hash_match.group(1).lower()))

    if not entries:
        errors.append("manifest contains no SHA-256 file entries")
        return errors

    declared_paths = {relative for _, relative, _ in entries}
    ignored_directories = {
        ".git", "__pycache__", ".pytest_cache", ".mypy_cache",
        ".ruff_cache", ".hypothesis", ".venv", "venv",
        "node_modules", "dist", "build",
    }
    actual_paths: set[str] = set()
    for item in root.rglob("*"):
        relative_path = item.relative_to(root)
        if any(part in ignored_directories for part in relative_path.parts):
            continue
        if relative_path == manifest.relative_to(root):
            continue
        if item.is_symlink():
            errors.append(f"unlisted repository symlink is not allowed: {relative_path.as_posix()}")
            continue
        if item.is_file() and item.suffix.lower() not in {".pyc", ".pyo"}:
            actual_paths.add(relative_path.as_posix())

    for relative in sorted(actual_paths - declared_paths):
        errors.append(f"repository file is missing from MANIFEST.md: {relative}")

    for number, relative, expected in entries:
        target, issue = _safe_manifest_target(root, relative, manifest)
        if issue:
            errors.append(f"line {number}: {relative}: {issue}")
            continue
        assert target is not None
        digest = hashlib.sha256(target.read_bytes()).hexdigest()
        if digest != expected:
            errors.append(
                f"line {number}: SHA-256 mismatch for {relative}: expected {expected}, got {digest}"
            )

    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--manifest", default="MANIFEST.md", help="manifest path relative to --root")
    args = parser.parse_args(argv)

    errors = validate_manifest(args.root, args.manifest)
    if errors:
        print("MANIFEST_FAIL")
        for error in errors:
            print(f" - {error}")
        return 1

    print("MANIFEST_PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
