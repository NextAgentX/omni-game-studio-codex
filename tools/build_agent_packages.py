#!/usr/bin/env python3
"""Build deterministic host packages from manifest-listed repository sources."""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import sys
from pathlib import Path, PurePosixPath, PureWindowsPath


class PackageBuildError(ValueError):
    """A manifest or output path is unsafe or invalid."""


_WINDOWS_RESERVED = {"con", "prn", "aux", "nul"}
_WINDOWS_RESERVED.update(f"com{number}" for number in range(1, 10))
_WINDOWS_RESERVED.update(f"lpt{number}" for number in range(1, 10))
_WINDOWS_RESERVED.update(f"com{number}" for number in "¹²³")
_WINDOWS_RESERVED.update(f"lpt{number}" for number in "¹²³")
_WINDOWS_INVALID_CHARS = set('<>:"/\\|?*')


def _load_registry(repo_root: Path) -> dict:
    try:
        return json.loads((repo_root / "adapters" / "targets.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise PackageBuildError(f"cannot read adapter registry: {exc}") from exc


def _validate_component(component: str, value: str) -> None:
    if (
        not component
        or component in (".", "..")
        or component.endswith((".", " "))
        or any(char in _WINDOWS_INVALID_CHARS or ord(char) < 32 for char in component)
    ):
        raise PackageBuildError(f"unsafe package destination component in {value!r}")
    device_stem = component.split(".", 1)[0].rstrip(" .").casefold()
    if device_stem in _WINDOWS_RESERVED or re.fullmatch(r"(?:com|lpt)[1-9]", device_stem):
        raise PackageBuildError(f"reserved Windows package destination component in {value!r}")


def _safe_destination(value: object) -> PurePosixPath:
    if not isinstance(value, str) or not value:
        raise PackageBuildError(f"invalid package destination: {value!r}")
    path = PurePosixPath(value)
    windows_path = PureWindowsPath(value)
    if path.is_absolute() or windows_path.is_absolute() or windows_path.drive:
        raise PackageBuildError(f"unsafe package destination: {value!r}")
    parts = []
    for part in value.split("/"):
        if part in ("", "."):
            continue
        _validate_component(part, value)
        parts.append(part)
    return PurePosixPath(*parts)


def _resolved_inside(path: Path, root: Path, label: str) -> Path:
    try:
        resolved = path.resolve(strict=False)
        resolved.relative_to(root)
    except (OSError, RuntimeError, ValueError) as exc:
        raise PackageBuildError(f"{label} resolves outside its allowed root: {path}") from exc
    return resolved


def _validate_source_tree(source: Path, repo_root: Path, output_root: Path) -> Path:
    """Resolve and inspect every descendant before a recursive copy can follow links."""
    try:
        resolved_root = source.resolve(strict=True)
        resolved_root.relative_to(repo_root)
    except (OSError, RuntimeError, ValueError) as exc:
        raise PackageBuildError(f"package source is missing or escapes repository: {source}") from exc
    if not resolved_root.is_dir():
        if not resolved_root.is_file():
            raise PackageBuildError(f"package source is not a regular file or directory: {source}")
        return resolved_root

    def visit(directory: Path, ancestors: frozenset[str]) -> None:
        try:
            resolved_directory = directory.resolve(strict=True)
            resolved_directory.relative_to(repo_root)
        except (OSError, RuntimeError, ValueError) as exc:
            raise PackageBuildError(f"package source descendant is missing or escapes repository: {directory}") from exc
        try:
            output_root.relative_to(resolved_directory)
        except ValueError:
            pass
        else:
            raise PackageBuildError(
                f"output directory must not be inside mapped source directory {directory}"
            )
        identity = os.path.normcase(os.fspath(resolved_directory))
        if identity in ancestors:
            raise PackageBuildError(f"cyclic directory link in package source: {directory}")
        branch = ancestors | {identity}
        try:
            with os.scandir(directory) as children:
                child_paths = [Path(child.path) for child in children]
        except OSError as exc:
            raise PackageBuildError(f"cannot inspect package source directory {directory}: {exc}") from exc
        for child in child_paths:
            try:
                resolved_child = child.resolve(strict=True)
                resolved_child.relative_to(repo_root)
            except (OSError, RuntimeError, ValueError) as exc:
                raise PackageBuildError(f"package source descendant is missing or escapes repository: {child}") from exc
            if resolved_child.is_dir():
                visit(child, branch)
            elif not resolved_child.is_file():
                raise PackageBuildError(f"unsupported package source entry: {child}")

    visit(resolved_root, frozenset())
    return resolved_root


def _manifest_for(repo_root: Path, target_id: str) -> dict:
    path = repo_root / "adapters" / target_id / "adapter.json"
    try:
        manifest = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise PackageBuildError(f"target {target_id!r} has no adapter manifest") from exc
    except (OSError, json.JSONDecodeError) as exc:
        raise PackageBuildError(f"cannot read {path}: {exc}") from exc
    if not isinstance(manifest, dict) or manifest.get("target_id") != target_id:
        raise PackageBuildError(f"{path}: target_id must match {target_id!r}")
    if not isinstance(manifest.get("packages"), list) or not manifest["packages"]:
        raise PackageBuildError(f"{path}: packages must be a non-empty list")
    return manifest


def _prevalidate_package(
    repo_root: Path, output_root: Path, package: object
) -> tuple[str, list[tuple[Path, PurePosixPath]]]:
    if not isinstance(package, dict) or not isinstance(package.get("name"), str):
        raise PackageBuildError("each package must have a name and files list")
    name = package["name"]
    name_path = _safe_destination(name)
    if len(name_path.parts) != 1 or name_path.as_posix() != name:
        raise PackageBuildError(f"unsafe package name: {name!r}")
    files = package.get("files")
    if not isinstance(files, list) or not files:
        raise PackageBuildError(f"package {name!r}: files must be a non-empty list")

    entries: list[tuple[Path, PurePosixPath]] = []
    seen: set[str] = set()
    for entry in files:
        if not isinstance(entry, dict) or not isinstance(entry.get("source"), str):
            raise PackageBuildError(f"package {name!r}: each file entry needs source and destination")
        source_value = entry["source"]
        if not source_value:
            raise PackageBuildError("package source must not be empty")
        source_input = Path(source_value)
        if source_input.is_absolute():
            raise PackageBuildError(f"absolute package source is not allowed: {source_value!r}")
        try:
            source = (repo_root / source_input).resolve(strict=True)
            source.relative_to(repo_root)
        except (OSError, RuntimeError, ValueError) as exc:
            raise PackageBuildError(f"package source is missing or escapes repository: {source_value!r}") from exc
        source = _validate_source_tree(source, repo_root, output_root)

        destination = _safe_destination(entry.get("destination"))
        key = (destination.as_posix() or ".").casefold()
        if key in seen:
            raise PackageBuildError(f"duplicate package destination: {key!r}")
        seen.add(key)
        entries.append((source, destination))

    destinations = [destination for _, destination in entries]
    for index, left in enumerate(destinations):
        for right in destinations[index + 1 :]:
            left_parts = tuple(part.casefold() for part in left.parts)
            right_parts = tuple(part.casefold() for part in right.parts)
            if left_parts == right_parts[: len(left_parts)] or right_parts == left_parts[: len(right_parts)]:
                raise PackageBuildError(f"overlapping package destinations: {left} and {right}")
    return name, entries


def _prevalidate_outputs(
    output_root: Path, target_id: str, prepared: list[tuple[str, list[tuple[Path, PurePosixPath]]]]
) -> None:
    if output_root.exists() and not output_root.is_dir():
        raise PackageBuildError(f"output root is not a directory: {output_root}")
    target_path = output_root / target_id
    resolved_target = _resolved_inside(target_path, output_root, "target output")
    if resolved_target.exists() and not resolved_target.is_dir():
        raise PackageBuildError(f"target output is not a directory: {target_path}")

    resolved_destinations: set[str] = set()
    for name, entries in prepared:
        package_path = target_path / name
        resolved_package = _resolved_inside(package_path, output_root, "package output")
        if resolved_package.exists() and not resolved_package.is_dir():
            raise PackageBuildError(f"package output is not a directory: {package_path}")
        if resolved_package.exists() and any(resolved_package.iterdir()):
            raise PackageBuildError(f"package output is not empty: {package_path}")
        for _, destination in entries:
            joined = package_path.joinpath(*destination.parts)
            resolved_joined = _resolved_inside(joined, output_root, "package destination")
            key = os.path.normcase(os.fspath(resolved_joined))
            if key in resolved_destinations:
                raise PackageBuildError(f"package destinations resolve to the same output: {joined}")
            resolved_destinations.add(key)


def _build_target(repo_root: Path, target_id: str, output_root: Path) -> list[Path]:
    manifest = _manifest_for(repo_root, target_id)
    prepared = [
        _prevalidate_package(repo_root, output_root, package)
        for package in manifest["packages"]
    ]
    names = [name for name, _ in prepared]
    if len({name.casefold() for name in names}) != len(names):
        raise PackageBuildError(f"target {target_id!r} has duplicate package names")
    _prevalidate_outputs(output_root, target_id, prepared)

    output_root.mkdir(parents=True, exist_ok=True)
    results = []
    for name, entries in prepared:
        package_root = output_root / target_id / name
        package_root.mkdir(parents=True, exist_ok=True)
        for source, destination in entries:
            target = package_root.joinpath(*destination.parts)
            target.parent.mkdir(parents=True, exist_ok=True)
            if source.is_dir():
                if destination.parts:
                    target.mkdir(parents=True, exist_ok=True)
                    shutil.copytree(
                        source,
                        target,
                        dirs_exist_ok=True,
                        ignore=shutil.ignore_patterns("__pycache__", "*.pyc", "*.pyo"),
                    )
                else:
                    shutil.copytree(
                        source,
                        package_root,
                        dirs_exist_ok=True,
                        ignore=shutil.ignore_patterns("__pycache__", "*.pyc", "*.pyo"),
                    )
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source, target)
        results.append(package_root)
    return results


def build_packages(repo_root: Path, target_id: str, output_root: Path) -> list[Path]:
    """Build one target, or all targets that have adapters/<id>/adapter.json."""
    repo_root = Path(repo_root).resolve()
    output_root = Path(output_root).resolve()
    if target_id == "all":
        registry = _load_registry(repo_root)
        known = {item.get("id") for item in registry.get("targets", []) if isinstance(item, dict)}
        available = sorted(path.parent.name for path in (repo_root / "adapters").glob("*/adapter.json"))
        results = []
        for available_id in available:
            if available_id not in known:
                raise PackageBuildError(f"adapter manifest target {available_id!r} is not in registry")
            results.extend(_build_target(repo_root, available_id, output_root))
        return results
    registry = _load_registry(repo_root)
    known = {item.get("id") for item in registry.get("targets", []) if isinstance(item, dict)}
    if target_id not in known:
        raise PackageBuildError(f"unknown target id: {target_id!r}")
    return _build_target(repo_root, target_id, output_root)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", required=True, help="target id or 'all'")
    parser.add_argument("--out", required=True, type=Path, help="output directory")
    args = parser.parse_args(argv)
    try:
        for path in build_packages(Path(__file__).resolve().parents[1], args.target, args.out):
            print(path)
    except PackageBuildError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
