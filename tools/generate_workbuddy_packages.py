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
    output_dir.mkdir(parents=True, exist_ok=True)
    generated_names: set[str] = set()
    results: list[Path] = []
    for source in sorted(source_dir.glob("*/SKILL.md")):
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
        content = (
            "---\n"
            f"name: {_yaml_string(name)}\n"
            f"display_name: {_yaml_string(localized['display_name'])}\n"
            f"display_name_en: {_yaml_string(localized['display_name_en'])}\n"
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
    if generated_names != set(metadata):
        missing = sorted(generated_names - set(metadata))
        stale = sorted(set(metadata) - generated_names)
        raise WorkBuddyGenerationError(f"metadata/source mismatch; missing={missing}, stale={stale}")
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
