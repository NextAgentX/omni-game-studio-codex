#!/usr/bin/env python3
"""Render canonical subagent TOML prompts as host Markdown agent files."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

try:
    import tomllib
except ModuleNotFoundError:  # Python < 3.11
    import tomli as tomllib


class RoleGenerationError(ValueError):
    """A source role cannot be rendered safely."""


def render_role(source: Path, host: str = "claude-code") -> tuple[str, str]:
    try:
        role = tomllib.loads(source.read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError) as exc:
        raise RoleGenerationError(f"cannot read role source {source}: {exc}") from exc
    name = role.get("name")
    description = role.get("description")
    instructions = role.get("developer_instructions")
    if not all(isinstance(value, str) and value for value in (name, description, instructions)):
        raise RoleGenerationError(f"{source}: name, description, and developer_instructions are required")
    if any(char in name for char in "\r\n"):
        raise RoleGenerationError(f"{source}: role name must be one line")
    # JSON string literals are valid YAML scalars and safely escape quotes/newlines.
    metadata = f"name: {json.dumps(name, ensure_ascii=False)}\ndescription: {json.dumps(description, ensure_ascii=False)}"
    if host == "antigravity":
        metadata += (
            "\nmainAgent: false\nsubagent: true\ncommandExecutionPolicy: sandbox\n"
            "tools:\n"
            "  - read_file\n"
            "  - edit_file\n"
            "  - write_file\n"
            "  - run_command\n"
            "  - search_web\n"
            "  - send_message"
        )
    document = f"---\n{metadata}\n---\n{instructions}"
    return name, document


def generate_roles(source_dir: Path, output_dir: Path, host: str = "claude-code") -> list[Path]:
    if host not in {"claude-code", "trae", "antigravity"}:
        raise RoleGenerationError(f"unsupported role host: {host}")
    roles = [render_role(source, host) for source in sorted(source_dir.glob("*.toml"), key=lambda path: path.name)]
    if not roles:
        raise RoleGenerationError(f"no TOML role sources found in {source_dir}")
    names = [name for name, _ in roles]
    if len(names) != len(set(names)):
        raise RoleGenerationError("duplicate role name in TOML sources")

    output_dir.mkdir(parents=True, exist_ok=True)
    # The destination is the dedicated generated-role directory. Only remove
    # direct Markdown files; leave unrelated files and nested directories alone.
    for existing in output_dir.iterdir():
        if existing.is_file() and existing.suffix.casefold() == ".md":
            existing.unlink()

    outputs: list[Path] = []
    for name, document in roles:
        destination = output_dir / f"{name}.md"
        with destination.open("w", encoding="utf-8", newline="") as output:
            output.write(document)
        outputs.append(destination)
    return outputs


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-dir", type=Path, default=Path(__file__).resolve().parents[1] / "subagents")
    parser.add_argument("--out-dir", type=Path, default=Path(__file__).resolve().parents[1] / "adapters" / "claude-code" / "agents")
    parser.add_argument("--host", choices=("claude-code", "trae", "antigravity"), default="claude-code")
    args = parser.parse_args(argv)
    try:
        outputs = generate_roles(args.source_dir, args.out_dir, args.host)
    except RoleGenerationError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"generated {len(outputs)} role definitions in {args.out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
