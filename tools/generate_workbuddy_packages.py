#!/usr/bin/env python3
"""Render canonical Omni Game Studio skills as WorkBuddy Skill bundles."""

from __future__ import annotations

import argparse
import json
import re
import shutil
from pathlib import Path
from pathlib import PurePosixPath


class WorkBuddyGenerationError(ValueError):
    """Invalid source skill or localized WorkBuddy metadata."""


_LEGACY_OUTPUT_MARKER = ".workbuddy-generated.json"
_RESOURCE_LINK = re.compile(
    r"(?<![\w])(?P<path>(?:skills[\\/][A-Za-z0-9_-]+[\\/])?"
    r"(?:references|scripts|templates)[\\/][^\s`\"'<>，。；,;）)\]]*)"
)
_MARKDOWN_LINK = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
_RESOURCE_ROOTS = {"references", "scripts", "templates"}
_TRAILING_PATH_PUNCTUATION = ".,;:!?。；，、"


def _frontmatter_and_body(path: Path) -> tuple[str, str, str]:
    text = path.read_text(encoding="utf-8")
    match = re.fullmatch(r"---\n(.*?)\n---\n?(.*)", text, re.DOTALL)
    if not match:
        raise WorkBuddyGenerationError(f"{path}: expected YAML frontmatter")
    fields = dict(re.findall(r"(?m)^([\w-]+):\s*(.*)$", match.group(1)))
    if not fields.get("name") or not fields.get("description"):
        raise WorkBuddyGenerationError(f"{path}: canonical name and description are required")
    return fields["name"], fields["description"], match.group(2)


def _yaml_string(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def _resource_links(body: str) -> list[str]:
    links: set[str] = set()
    def validate(raw: str) -> str:
        raw = raw.strip().rstrip(_TRAILING_PATH_PUNCTUATION)
        if "\\" in raw:
            raise WorkBuddyGenerationError(f"resource path must use relative POSIX separators: {raw!r}")
        if raw.startswith("/") or PurePosixPath(raw).is_absolute():
            raise WorkBuddyGenerationError(f"absolute resource path is not allowed: {raw!r}")
        parts = raw.split("/")
        if parts[-1].startswith("*"):
            if len(parts) < 3 or not re.fullmatch(r"\*(?:\.[A-Za-z0-9*]+)?", parts[-1]):
                raise WorkBuddyGenerationError(f"unsupported resource glob: {raw!r}")
            parts.pop()  # Package the referenced directory for canonical copy globs.
        if parts[-1] == "":  # A trailing slash denotes a referenced directory.
            parts.pop()
        if any(part in ("", ".", "..") for part in parts):
            raise WorkBuddyGenerationError(f"unsafe resource path: {raw!r}")
        if parts[0] == "skills":
            if len(parts) < 3 or parts[2] not in _RESOURCE_ROOTS:
                raise WorkBuddyGenerationError(f"unsupported skill resource path: {raw!r}")
        elif parts[0] not in _RESOURCE_ROOTS:
            raise WorkBuddyGenerationError(f"unsupported resource path: {raw!r}")
        return "/".join(parts)

    masked = list(body)
    for match in _MARKDOWN_LINK.finditer(body):
        label, destination = match.group(1).strip(), match.group(2).strip()
        path_parts = re.split(r"[\\/]", destination)
        if re.match(r"^(?:references|scripts|templates)/", label) and destination == "../../" + label:
            # Preserve canonical plugin links while resolving the displayed bundle-relative path.
            links.add(validate(label))
        elif re.match(r"^(?:skills[\\/][^\\/]+[\\/])?(?:references|scripts|templates)[\\/]", destination):
            links.add(validate(destination))
        elif re.search(r"(?:references|scripts|templates)[\\/].*\.\.", destination):
            raise WorkBuddyGenerationError(f"unsafe resource path: {destination!r}")
        elif re.search(r"(?:references|scripts|templates)[\\/]", destination) and (
            "\\" in destination
            or any(part in ("", ".", "..") for part in path_parts)
            or re.match(r"^[A-Za-z]:", destination)
        ):
            raise WorkBuddyGenerationError(f"unsafe resource path: {destination!r}")
        elif destination.startswith("/") and re.search(r"(?:references|scripts|templates)/", destination):
            raise WorkBuddyGenerationError(f"absolute resource path is not allowed: {destination!r}")
        for index in range(match.start(), match.end()):
            masked[index] = " "

    remaining = "".join(masked)
    for match in _RESOURCE_LINK.finditer(remaining):
        raw = match.group("path").rstrip(_TRAILING_PATH_PUNCTUATION)
        before = remaining[max(0, match.start("path") - 24):match.start("path")]
        preceding = remaining[match.start("path") - 1] if match.start("path") else ""
        explicit_root = before.endswith(("<plugin>/", "<plugin-root>/", "$PL/"))
        if (preceding == "/" and not explicit_root) or preceding == "\\":
            raise WorkBuddyGenerationError(f"resource path must be relative and begin at its resource root: {raw!r}")
        if preceding == ".":
            raise WorkBuddyGenerationError(f"resource path must not traverse from its resource root: {raw!r}")
        links.add(validate(raw))
    return sorted(links, key=lambda path: (len(PurePosixPath(path).parts), path))


def _resolve_resource(source: Path, source_dir: Path, linked: str) -> tuple[Path, Path]:
    """Find a resource beside the skill first, then under the canonical plugin root."""
    candidates = ((source.parent, source.parent / linked), (source_dir.parent, source_dir.parent / linked))
    for allowed_root, candidate in candidates:
        canonical_root = allowed_root.resolve(strict=True)
        if not candidate.exists():
            continue
        try:
            resolved = candidate.resolve(strict=True)
            resolved.relative_to(canonical_root)
        except (OSError, RuntimeError, ValueError) as exc:
            raise WorkBuddyGenerationError(f"resource escapes its canonical root: {candidate}") from exc
        if not (resolved.is_file() or resolved.is_dir()):
            raise WorkBuddyGenerationError(f"resource is not a regular file or directory: {candidate}")
        return resolved, canonical_root
    raise WorkBuddyGenerationError(f"referenced resource {linked!r} not found for skill {source.parent.name!r}")


def _copy_resource(source: Path, allowed_root: Path, destination: Path, bundle_root: Path) -> None:
    """Copy a file/tree after proving source and destination remain in their roots."""
    resolved_root = allowed_root.resolve(strict=True)
    resolved_source = source.resolve(strict=True)
    resolved_source.relative_to(resolved_root)
    bundle = bundle_root.resolve(strict=True)
    resolved_destination = destination.resolve(strict=False)
    resolved_destination.relative_to(bundle)
    destination.parent.mkdir(parents=True, exist_ok=True)
    if source.is_dir():
        for item in source.rglob("*"):
            if item.is_symlink():
                raise WorkBuddyGenerationError(f"resource tree contains a symlink: {item}")
            try:
                item.resolve(strict=True).relative_to(resolved_root)
            except (OSError, RuntimeError, ValueError) as exc:
                raise WorkBuddyGenerationError(f"resource tree escapes its canonical root: {item}") from exc
        shutil.copytree(
            source,
            destination,
            dirs_exist_ok=False,
            ignore=shutil.ignore_patterns("__pycache__", "*.pyc", "*.pyo"),
        )
    else:
        shutil.copyfile(source, destination)


def generate_skills(source_dir: Path, metadata_path: Path, output_dir: Path) -> list[Path]:
    """Generate deterministic skills while preserving canonical Markdown bodies byte-for-byte."""
    metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
    if not isinstance(metadata, dict):
        raise WorkBuddyGenerationError("localized metadata must be an object")
    if output_dir.is_symlink():
        raise WorkBuddyGenerationError(f"refusing symlink output directory: {output_dir}")
    output_dir.mkdir(parents=True, exist_ok=True)
    marker = output_dir.parent / f".{output_dir.name}.workbuddy-generated.json"
    legacy_marker = output_dir / _LEGACY_OUTPUT_MARKER
    managed_output = False
    marker_source = marker if marker.exists() else legacy_marker
    for candidate in (marker, legacy_marker):
        if candidate.is_symlink() or (candidate.exists() and not candidate.is_file()):
            raise WorkBuddyGenerationError(f"refusing generated-output marker that is not a regular file: {candidate}")
    if marker_source.exists():
        try:
            previous = json.loads(marker_source.read_text(encoding="utf-8"))
            if previous.get("version") != 1 or not isinstance(previous.get("skills"), list):
                raise ValueError("unsupported marker schema")
            if not all(isinstance(name, str) and re.fullmatch(r"[a-z0-9-]+", name) for name in previous["skills"]):
                raise ValueError("invalid skill list")
            managed_output = True
        except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as exc:
            raise WorkBuddyGenerationError(f"invalid generated-output marker {marker_source}: {exc}") from exc
    elif any(output_dir.iterdir()):
        raise WorkBuddyGenerationError(
            f"refusing non-empty unmarked output directory: {output_dir}; remove it or add a valid {marker.name}"
        )
    generated_names: set[str] = set()
    results: list[Path] = []
    sources = sorted(source_dir.glob("*/SKILL.md"))
    prepared: list[tuple[Path, str, str, str, dict]] = []
    for source in sources:
        name, description, body = _frontmatter_and_body(source)
        localized = metadata.get(name)
        required = ("display_name", "display_name_en", "description_zh", "description_en", "version", "author")
        if not isinstance(localized, dict) or any(not isinstance(localized.get(key), str) or not localized[key].strip() for key in required):
            raise WorkBuddyGenerationError(f"metadata for {name!r} must provide non-empty {required}")
        if name in generated_names:
            raise WorkBuddyGenerationError(f"duplicate canonical skill name {name!r}")
        generated_names.add(name)
        if localized["description_en"] != description:
            raise WorkBuddyGenerationError(f"metadata description_en for {name!r} must match canonical description")
        prepared.append((source, name, description, body, localized))
    if generated_names != set(metadata):
        missing = sorted(generated_names - set(metadata))
        stale = sorted(set(metadata) - generated_names)
        raise WorkBuddyGenerationError(f"metadata/source mismatch; missing={missing}, stale={stale}")

    if managed_output:
        resolved_output = output_dir.resolve(strict=True)
        for child in output_dir.iterdir():
            if child.name == _LEGACY_OUTPUT_MARKER:
                if child.is_symlink() or not child.is_file():
                    raise WorkBuddyGenerationError(f"refusing invalid legacy marker: {child}")
                child.unlink()
                continue
            if child.is_symlink():
                raise WorkBuddyGenerationError(f"refusing symlink in generated output: {child}")
            if child.is_dir():
                try:
                    child.resolve(strict=True).relative_to(resolved_output)
                except (OSError, RuntimeError, ValueError) as exc:
                    raise WorkBuddyGenerationError(f"generated child escapes output directory: {child}") from exc
                shutil.rmtree(child)
            else:
                raise WorkBuddyGenerationError(f"refusing unexpected file in generated output: {child}")

    marker.write_text(json.dumps({"version": 1, "skills": sorted(generated_names)}, indent=2) + "\n", encoding="utf-8")
    for source, name, description, body, localized in prepared:
        content = (
            "---\n"
            f"name: {_yaml_string(name)}\n"
            f"display_name: {_yaml_string(localized['display_name'])}\n"
            f"display_name_en: {_yaml_string(localized['display_name_en'])}\n"
            f"description: {_yaml_string(description)}\n"
            f"description_zh: {_yaml_string(localized['description_zh'])}\n"
            f"description_en: {_yaml_string(localized['description_en'])}\n"
            f"version: {_yaml_string(localized['version'])}\n"
            f"author: {_yaml_string(localized['author'])}\n"
            "---\n" + body
        )
        target_dir = output_dir / name
        target_dir.mkdir(parents=True, exist_ok=True)
        target = target_dir / "SKILL.md"
        with target.open("w", encoding="utf-8", newline="\n") as output:
            output.write(content)
        # Resolve each referenced resource locally before checking shared plugin resources.
        copied_directories: list[str] = []
        for linked in _resource_links(body):
            if any(linked.startswith(directory + "/") for directory in copied_directories):
                continue
            source_resource, allowed_root = _resolve_resource(source, source_dir, linked)
            destination = target_dir.joinpath(*linked.split("/"))
            _copy_resource(source_resource, allowed_root, destination, target_dir)
            if source_resource.is_dir():
                copied_directories.append(linked)
        results.append(target)
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=Path("marketplace/plugins/omni-game-studio/skills"))
    parser.add_argument("--metadata", type=Path, default=Path("adapters/workbuddy/skill-metadata.json"))
    parser.add_argument("--out", type=Path, default=Path("adapters/workbuddy/generated/skills"))
    args = parser.parse_args()
    for path in generate_skills(args.source, args.metadata, args.out):
        print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
