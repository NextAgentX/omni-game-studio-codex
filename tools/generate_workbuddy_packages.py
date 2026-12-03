#!/usr/bin/env python3
"""Render canonical Omni Game Studio skills as WorkBuddy Skill bundles."""

from __future__ import annotations

import argparse
import json
import re
import shutil
from pathlib import Path


class WorkBuddyGenerationError(ValueError):
    """Invalid source skill or localized WorkBuddy metadata."""


_LEGACY_OUTPUT_MARKER = ".workbuddy-generated.json"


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
        target.write_text(content, encoding="utf-8", newline="\n")
        # Include only resources linked from this skill, retaining their relative path.
        for resource_dir in ("references", "scripts", "templates"):
            for linked in re.findall(r"(?:references|scripts|templates)/[\w./-]+", body):
                if linked.startswith(resource_dir + "/"):
                    source_resource = source_dir.parent / linked
                    if source_resource.is_file():
                        destination = target_dir / linked
                        destination.parent.mkdir(parents=True, exist_ok=True)
                        shutil.copyfile(source_resource, destination)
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
