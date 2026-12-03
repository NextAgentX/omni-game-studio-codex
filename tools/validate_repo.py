#!/usr/bin/env python3
"""Static validation for the Omni Game Studio marketplace repository.

Dependency-free (stdlib only) so CI and contributors can run the same gate:
    python tools/validate_repo.py

Exit codes: 0 = pass (warnings allowed), 1 = validation errors found.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path, PurePosixPath, PureWindowsPath
from urllib.parse import urlsplit

try:  # Python 3.11+
    import tomllib
except ModuleNotFoundError:  # pragma: no cover - older interpreters
    tomllib = None

PLUGIN_DIR = Path("marketplace/plugins/omni-game-studio")
MANIFEST_ROOTS = (
    Path(".agents/plugins/marketplace.json"),
    Path("marketplace/.agents/plugins/marketplace.json"),
)
REQUIRED_ROOT_FILES = (
    "README.md",
    "README.zh-CN.md",
    "INSTALL.md",
    "OPTIMIZATION.md",
)
REQUIRED_PLUGIN_KEYS = ("name", "version", "description", "author", "license", "skills")
SEMVER = re.compile(r"^\d+\.\d+\.\d+$")
KEBAB = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SANDBOX_MODES = {"read-only", "workspace-write", "danger-full-access"}
HARDCODED_KEY = re.compile(r"(sk-[A-Za-z0-9_\-]{20,}|AIza[0-9A-Za-z_\-]{30,})")
CAPABILITY_REQUIRED_FIELDS = (
    "skill", "role", "template", "family", "priority", "required_when",
    "verification_evidence", "status", "depends_on",
)

REF_TOKEN = re.compile(
    r"^(?:(?:references|scripts|templates)/[\w./-]+\.(?:md|py|json|tscn|gd|ts|cs)|\w+/SKILL\.md)$"
)


class Reporter:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.checked = 0

    def ok(self, msg: str) -> None:
        self.checked += 1
        print(f"ok   {msg}")

    def warn(self, msg: str) -> None:
        self.warnings.append(msg)
        print(f"warn {msg}")

    def fail(self, msg: str) -> None:
        self.errors.append(msg)
        print(f"FAIL {msg}")

    def section(self, title: str) -> None:
        print(f"\n## {title}")


def load_json(path: Path, rep: Reporter) -> dict | None:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        rep.fail(f"{path}: missing")
        return None
    except json.JSONDecodeError as exc:
        rep.fail(f"{path}: invalid JSON ({exc})")
        return None
    if not isinstance(data, dict):
        rep.fail(f"{path}: expected a JSON object")
        return None
    return data


def parse_frontmatter(text: str) -> dict[str, str] | None:
    """Parse the small YAML subset used by SKILL.md (flat key: value pairs)."""
    if not text.startswith("---"):
        return None
    lines = text.splitlines()
    try:
        end = lines.index("---", 1)
    except ValueError:
        return None
    data: dict[str, str] = {}
    key = None
    for raw in lines[1:end]:
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        if raw.startswith((" ", "\t")) and key:
            data[key] += " " + raw.strip()
            continue
        if ":" not in raw:
            return None
        key, _, value = raw.partition(":")
        key = key.strip()
        data[key] = value.strip().strip("'\"")
    return data


def check_root(root: Path, rep: Reporter) -> None:
    rep.section("repository root")
    for name in REQUIRED_ROOT_FILES:
        if (root / name).is_file():
            rep.ok(name)
        else:
            rep.fail(f"{name}: missing")
    if (root / PLUGIN_DIR).is_dir():
        rep.ok(f"{PLUGIN_DIR.as_posix()} present")
    else:
        rep.fail(f"{PLUGIN_DIR.as_posix()}: missing")
    if not (root / "tools" / "validate_repo.py").is_file():
        rep.warn("tools/validate_repo.py not found (running from a copy?)")


def check_manifests(root: Path, rep: Reporter) -> None:
    rep.section("marketplace manifests")
    docs = []
    for rel in MANIFEST_ROOTS:
        doc = load_json(root / rel, rep)
        if doc is None:
            continue
        docs.append((rel, doc))
        if not str(doc.get("name", "")).strip():
            rep.fail(f"{rel}: missing marketplace name")
        plugins = doc.get("plugins")
        if not isinstance(plugins, list) or not plugins:
            rep.fail(f"{rel}: 'plugins' must be a non-empty list")
            continue
        for entry in plugins:
            source = (entry or {}).get("source") or {}
            if source.get("source") != "local":
                rep.warn(f"{rel}: plugin source is not 'local' ({source.get('source')!r})")
            target = None
            raw_path = str(source.get("path", ""))
            # Codex resolves source paths against the directory holding .agents/,
            # but accept the manifest directory and repo root too.
            base_dirs = (rel.parent, rel.parent.parent, rel.parent.parent.parent, root)
            target = None
            for base in base_dirs:
                candidate = (root / base / raw_path).resolve()
                if candidate.is_dir():
                    target = candidate
                    break
            if target is None:
                rep.fail(f"{rel}: source path {raw_path!r} does not resolve")
            else:
                rep.ok(f"{rel}: plugin path resolves")
            if not str(entry.get("name", "")).strip():
                rep.fail(f"{rel}: plugin entry missing name")
    if len(docs) == 2:
        (n1, d1), (n2, d2) = docs
        if d1.get("name") != d2.get("name"):
            rep.fail(f"{n1} and {n2} declare different marketplace names")
        else:
            rep.ok("root and nested marketplaces agree on marketplace name")
        names1 = {p.get("name") for p in d1.get("plugins", [])}
        names2 = {p.get("name") for p in d2.get("plugins", [])}
        if names1 != names2:
            rep.fail(f"plugin name mismatch between manifests: {names1} vs {names2}")
        else:
            rep.ok("root and nested marketplaces list the same plugins")


ADAPTER_STATUSES = {"planned", "packaged", "install-verified", "behavior-verified"}
ADAPTER_ID = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
WINDOWS_RESERVED_NAMES = {"con", "prn", "aux", "nul"}
WINDOWS_RESERVED_NAMES.update(f"com{number}" for number in range(1, 10))
WINDOWS_RESERVED_NAMES.update(f"lpt{number}" for number in range(1, 10))
WINDOWS_RESERVED_NAMES.update(f"com{number}" for number in "¹²³")
WINDOWS_RESERVED_NAMES.update(f"lpt{number}" for number in "¹²³")
WINDOWS_INVALID_PATH_CHARS = set('<>:"/\\|?*')


def _safe_repo_path(root: Path, raw: object) -> Path | None:
    if not isinstance(raw, str) or not raw.strip() or "\\" in raw:
        return None
    relative = Path(raw)
    if relative.is_absolute() or any(part in ("", ".", "..") for part in raw.split("/")):
        return None
    candidate = (root / relative).resolve()
    try:
        candidate.relative_to(root.resolve())
    except ValueError:
        return None
    return candidate


def _safe_adapter_destination(raw: object) -> str | None:
    """Return the builder-normalized portable destination, or None if unsafe."""
    if not isinstance(raw, str) or not raw:
        return None
    posix_path = PurePosixPath(raw)
    windows_path = PureWindowsPath(raw)
    if posix_path.is_absolute() or windows_path.is_absolute() or windows_path.drive:
        return None
    parts = []
    for component in raw.split("/"):
        if component in ("", "."):
            continue
        if (component == ".." or component.endswith((".", " "))
                or any(char in WINDOWS_INVALID_PATH_CHARS or ord(char) < 32 for char in component)):
            return None
        device_stem = component.split(".", 1)[0].rstrip(" .").casefold()
        if device_stem in WINDOWS_RESERVED_NAMES or re.fullmatch(r"(?:com|lpt)[1-9]", device_stem):
            return None
        parts.append(component)
    return PurePosixPath(*parts).as_posix()


def check_adapters(root: Path, rep: Reporter) -> None:
    """Validate adapter registry and package mappings without network or writes."""
    rep.section("agent adapters")
    registry = load_json(root / "adapters" / "targets.json", rep)
    if registry is None:
        return
    if registry.get("schema_version") != 1:
        rep.fail("adapters/targets.json: schema_version must be 1")
    targets = registry.get("targets")
    if not isinstance(targets, list) or not targets:
        rep.fail("adapters/targets.json: targets must be a non-empty list")
        return
    ids: set[str] = set()
    manifests: set[str] = set()
    for index, target in enumerate(targets):
        label = f"adapters/targets.json: targets[{index}]"
        if not isinstance(target, dict):
            rep.fail(f"{label}: expected an object")
            continue
        target_id = target.get("id")
        if not isinstance(target_id, str) or not ADAPTER_ID.fullmatch(target_id):
            rep.fail(f"{label}: invalid target id {target_id!r}")
            continue
        if target_id in ids:
            rep.fail(f"{label}: duplicate target id {target_id!r}")
        ids.add(target_id)
        for field in ("display_name", "install_surface", "distribution", "skill_mode", "role_mode", "hook_mode", "mcp_mode"):
            if not isinstance(target.get(field), str) or not target[field].strip():
                rep.fail(f"{label}: {field} must be a non-empty string")
        status = target.get("status")
        if not isinstance(status, str) or status not in ADAPTER_STATUSES:
            rep.fail(f"{label}: invalid status {status!r}")
        else:
            rep.ok(f"{target_id}: status {status}")
        urls = target.get("source_urls")
        if not isinstance(urls, list) or not urls:
            rep.fail(f"{label}: source_urls must be a non-empty list")
        else:
            for url in urls:
                try:
                    parsed = urlsplit(url) if isinstance(url, str) else None
                    valid = parsed is not None and parsed.scheme == "https" and bool(parsed.hostname)
                except ValueError:
                    valid = False
                if valid:
                    rep.ok(f"{target_id}: HTTPS source URL")
                else:
                    rep.fail(f"{label}: invalid HTTPS source URL {url!r}")
        manifest = _safe_repo_path(root, target.get("adapter_manifest"))
        if manifest is None:
            rep.fail(f"{label}: adapter_manifest must be a safe repository-relative path")
            continue
        key = manifest.relative_to(root.resolve()).as_posix().casefold()
        if key in manifests:
            rep.fail(f"{label}: duplicate adapter_manifest path")
        manifests.add(key)
        if status == "planned":
            rep.ok(f"{target_id}: planned manifest path reserved")
            continue
        if not manifest.is_file():
            rep.fail(f"{target_id}: packaged adapter manifest missing: {key}")
            continue
        adapter = load_json(manifest, rep)
        if adapter is None:
            continue
        if adapter.get("target_id") != target_id:
            rep.fail(f"{manifest.relative_to(root)}: target_id must be {target_id!r}")
        packages = adapter.get("packages")
        if not isinstance(packages, list) or not packages:
            rep.fail(f"{manifest.relative_to(root)}: packages must be a non-empty list")
            continue
        for p_index, package in enumerate(packages):
            p_label = f"{manifest.relative_to(root)}: packages[{p_index}]"
            if not isinstance(package, dict) or not isinstance(package.get("name"), str) or not package["name"].strip():
                rep.fail(f"{p_label}: name must be a non-empty string")
                continue
            files = package.get("files")
            if not isinstance(files, list) or not files:
                rep.fail(f"{p_label}: files must be a non-empty list")
                continue
            destinations: list[tuple[tuple[str, ...], str]] = []
            for f_index, mapping in enumerate(files):
                f_label = f"{p_label}: files[{f_index}]"
                if not isinstance(mapping, dict):
                    rep.fail(f"{f_label}: expected an object")
                    continue
                source = _safe_repo_path(root, mapping.get("source"))
                if source is None:
                    rep.fail(f"{f_label}: source must be a safe repository-relative path")
                elif not source.exists():
                    rep.fail(f"{f_label}: source does not exist: {mapping.get('source')!r}")
                else:
                    rep.ok(f"{target_id}: mapped source exists")
                raw_destination = mapping.get("destination")
                destination = _safe_adapter_destination(raw_destination)
                if destination is None:
                    rep.fail(f"{f_label}: unsafe destination path {raw_destination!r}")
                    continue
                parts = tuple(part.casefold() for part in PurePosixPath(destination).parts)
                overlap = next((previous for previous, previous_path in destinations
                                if (parts == previous[:len(parts)] or previous == parts[:len(previous)])), None)
                if overlap is not None:
                    previous_path = next(path for previous, path in destinations if previous == overlap)
                    rep.fail(f"{f_label}: overlapping destinations {previous_path!r} and {destination!r}")
                destinations.append((parts, destination))
                rep.ok(f"{target_id}: destination is safe")


def check_plugin(plugin: Path, rep: Reporter) -> str | None:
    rep.section("plugin manifest")
    manifest = load_json(plugin / ".codex-plugin" / "plugin.json", rep)
    if manifest is None:
        return None
    for key in REQUIRED_PLUGIN_KEYS:
        if key not in manifest:
            rep.fail(f"plugin.json: missing key {key!r}")
    version = str(manifest.get("version", ""))
    if SEMVER.match(version):
        rep.ok(f"plugin.json version {version}")
    else:
        rep.fail(f"plugin.json: version {version!r} is not semver (MAJOR.MINOR.PATCH)")
    if manifest.get("name") != plugin.name:
        rep.fail(f"plugin.json name {manifest.get('name')!r} != directory {plugin.name!r}")
    else:
        rep.ok("plugin name matches directory")
    if not isinstance(manifest.get("author"), dict) or not manifest["author"].get("name"):
        rep.fail("plugin.json: author.name is required")
    interface = manifest.get("interface") or {}
    for key in ("displayName", "shortDescription"):
        if not str(interface.get(key, "")).strip():
            rep.fail(f"plugin.json: interface.{key} is required")
    prompts = interface.get("defaultPrompt") or []
    if not isinstance(prompts, list) or not all(isinstance(p, str) and p.strip() for p in prompts):
        rep.fail("plugin.json: interface.defaultPrompt must be a list of strings")
    for asset_key in ("composerIcon", "logo"):
        asset = interface.get(asset_key)
        if asset and not (plugin / asset).is_file():
            rep.fail(f"plugin.json: interface.{asset_key} -> {asset} not found")
        elif asset:
            rep.ok(f"interface.{asset_key} exists")
    skills_ref = str(manifest.get("skills", "./skills/"))
    if not (plugin / skills_ref).is_dir():
        rep.fail(f"plugin.json: skills path {skills_ref!r} not found")
    return version


def check_plugin_hooks(plugin: Path, root: Path, rep: Reporter) -> None:
    rep.section("plugin lifecycle hooks")
    manifest = load_json(plugin / ".codex-plugin" / "plugin.json", rep)
    if manifest is None:
        return
    hooks_ref = manifest.get("hooks")
    if not isinstance(hooks_ref, str) or not hooks_ref.startswith("./"):
        rep.fail("plugin.json: hooks must be a ./-prefixed path")
        return
    relative = Path(hooks_ref[2:])
    if ".." in relative.parts:
        rep.fail("plugin.json: hooks path must stay inside the plugin")
        return
    hooks_path = plugin / relative
    if not hooks_path.is_file():
        rep.fail(f"plugin.json: hooks path {hooks_ref!r} not found")
        return
    config = load_json(hooks_path, rep)
    if config is None:
        return
    events = config.get("hooks")
    required_events = ("UserPromptSubmit", "Stop")
    if not isinstance(events, dict):
        rep.fail(f"{hooks_path.relative_to(root)}: hooks must be an object")
        return
    for event_name in required_events:
        groups = events.get(event_name)
        handlers = [
            handler
            for group in groups if isinstance(group, dict)
            for handler in (group.get("hooks") or []) if isinstance(handler, dict)
        ] if isinstance(groups, list) else []
        if not any(
            handler.get("type") == "command"
            and "assessment_hooks.py" in str(handler.get("command", ""))
            and "assessment_hooks.py" in str(handler.get("commandWindows", ""))
            for handler in handlers
        ):
            rep.fail(f"{hooks_path.relative_to(root)}: {event_name} must invoke assessment_hooks.py on all supported hosts")
    script = plugin / "hooks" / "assessment_hooks.py"
    if not script.is_file():
        rep.fail(f"{script.relative_to(root)}: missing")
    else:
        try:
            compile(script.read_text(encoding="utf-8"), str(script), "exec")
        except SyntaxError as exc:
            rep.fail(f"{script.relative_to(root)}: SyntaxError line {exc.lineno}: {exc.msg}")
        else:
            rep.ok("Codex assessment hooks are configured and syntactically valid")


def check_skills(plugin: Path, root: Path, rep: Reporter) -> None:
    rep.section("skills")
    skills_dir = plugin / "skills"
    dirs = sorted(p for p in skills_dir.iterdir() if p.is_dir()) if skills_dir.is_dir() else []
    if not dirs:
        rep.fail("skills/: no skill directories found")
        return
    rep.ok(f"{len(dirs)} skill directories")
    seen: dict[str, Path] = {}
    for skill_dir in dirs:
        rel = skill_dir.relative_to(root).as_posix()
        doc = skill_dir / "SKILL.md"
        if not doc.is_file():
            rep.fail(f"{rel}: missing SKILL.md")
            continue
        text = doc.read_text(encoding="utf-8")
        meta = parse_frontmatter(text)
        if meta is None:
            rep.fail(f"{rel}/SKILL.md: missing or malformed YAML frontmatter")
            continue
        name = meta.get("name", "")
        if not name:
            rep.fail(f"{rel}/SKILL.md: frontmatter missing 'name'")
        elif name != skill_dir.name:
            rep.fail(f"{rel}/SKILL.md: name {name!r} != directory {skill_dir.name!r}")
        elif not KEBAB.match(name):
            rep.fail(f"{rel}/SKILL.md: name {name!r} is not lower-kebab-case")
        else:
            seen[name] = doc
        desc = meta.get("description", "")
        if len(desc) < 40:
            rep.fail(f"{rel}/SKILL.md: description too short ({len(desc)} chars, need >= 40)")
        elif len(desc) > 1024:
            rep.fail(f"{rel}/SKILL.md: description too long ({len(desc)} chars, max 1024)")
        body = text.split("---", 2)[-1].strip()
        if len(body) < 200:
            rep.warn(f"{rel}/SKILL.md: body is only {len(body)} chars")
        # Stale local references: skills legitimately point at sibling skills,
        # so resolve against every skill dir plus the plugin and repo roots.
        bases = (skill_dir, plugin, root, *dirs)
        for token in set(re.findall(r"`([^`\s]+)`", body)):
            if not REF_TOKEN.match(token):
                continue
            if token.startswith(f"{skill_dir.name}/"):
                token = token.split("/", 1)[1]
            if not any((base / token).exists() for base in bases):
                rep.fail(f"{rel}/SKILL.md: dangling reference `{token}`")
        rep.ok(f"{skill_dir.name}")
    if len(seen) != len(dirs):
        rep.fail("some skills failed basic validation")


def check_subagents(root: Path, rep: Reporter) -> None:
    rep.section("subagents")
    agent_dir = root / "subagents"
    files = sorted(agent_dir.glob("*.toml")) if agent_dir.is_dir() else []
    if not files:
        rep.warn("subagents/: no .toml profiles found")
        return
    if tomllib is None:
        rep.warn(f"subagents/: tomllib unavailable, parsed {len(files)} files as text only")
        return
    for path in files:
        rel = path.relative_to(root).as_posix()
        try:
            data = tomllib.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001 - report parser message verbatim
            rep.fail(f"{rel}: invalid TOML ({exc})")
            continue
        if data.get("name") != path.stem:
            rep.fail(f"{rel}: name {data.get('name')!r} != file name {path.stem!r}")
        for key in ("description", "developer_instructions"):
            if not str(data.get(key, "")).strip():
                rep.fail(f"{rel}: missing {key!r}")
        mode = data.get("sandbox_mode")
        if mode is not None and mode not in SANDBOX_MODES:
            rep.fail(f"{rel}: sandbox_mode {mode!r} not in {sorted(SANDBOX_MODES)}")
        if not str(data.get("description", "")).strip():
            pass
        rep.ok(path.stem)


def check_scripts(plugin: Path, root: Path, rep: Reporter) -> None:
    rep.section("scripts")
    scripts_dir = plugin / "scripts"
    files = sorted(scripts_dir.glob("*.py")) if scripts_dir.is_dir() else []
    if not files:
        rep.fail("scripts/: no Python scripts found")
        return
    for path in files:
        rel = path.relative_to(root).as_posix()
        source = path.read_text(encoding="utf-8")
        try:
            compile(source, str(path), "exec")
        except SyntaxError as exc:
            rep.fail(f"{rel}: SyntaxError line {exc.lineno}: {exc.msg}")
            continue
        if HARDCODED_KEY.search(source):
            rep.fail(f"{rel}: looks like a hardcoded API key")
        rep.ok(path.name)
    if not (scripts_dir / "README.md").is_file():
        rep.warn("scripts/README.md missing")


def check_capabilities(plugin: Path, root: Path, rep: Reporter) -> None:
    """Validate the machine-readable capability inventory and README counts."""
    rep.section("capability inventory")
    path = plugin / "capabilities" / "capabilities.json"
    data = load_json(path, rep)
    if data is None:
        return
    if data.get("schema") != "omni-capability-inventory/v1":
        rep.fail(f"{path.relative_to(root)}: unsupported schema {data.get('schema')!r}")
    counts = data.get("counts")
    if not isinstance(counts, dict):
        rep.fail(f"{path.relative_to(root)}: counts must be an object")
        counts = {}
    skill_dirs = sorted(p for p in (plugin / "skills").iterdir() if p.is_dir())
    agent_files = sorted((root / "subagents").glob("*.toml"))
    doc_files = sorted((plugin / "templates" / "docs").glob("*.md"))
    actual = {
        "skills": len(skill_dirs),
        "subagents": len(agent_files),
        "production_templates": len(doc_files),
        "scripts": len(list((plugin / "scripts").glob("*.py"))),
    }
    for key, value in actual.items():
        recorded = counts.get(key)
        if recorded == value:
            rep.ok(f"{key} count {value}")
        else:
            rep.fail(f"{path.relative_to(root)}: counts.{key}={recorded!r}, repository has {value}")
    copyright_skills = sum(p.name.startswith(("copyright-", "software-name-")) for p in skill_dirs)
    game_skills = len(skill_dirs) - copyright_skills
    copyright_agents = sum(p.stem.startswith("copyright-") for p in agent_files)
    game_agents = len(agent_files) - copyright_agents
    for key, value in (
        ("game_skills", game_skills), ("copyright_skills", copyright_skills),
        ("game_subagents", game_agents), ("copyright_subagents", copyright_agents),
        ("copyright_templates", len(list((plugin / "templates" / "copyright").glob("*")))),
    ):
        if counts.get(key) == value:
            rep.ok(f"{key} count {value}")
        else:
            rep.fail(f"{path.relative_to(root)}: counts.{key}={counts.get(key)!r}, repository has {value}")
    if counts.get("document_templates") == counts.get("production_templates", -1) + counts.get("copyright_templates", -1):
        rep.ok(f"document_templates count {counts.get('document_templates')}")
    else:
        rep.fail(f"{path.relative_to(root)}: document_templates must equal production_templates + copyright_templates")
    capabilities = data.get("optional_capabilities")
    if not isinstance(capabilities, list) or not capabilities:
        rep.fail(f"{path.relative_to(root)}: optional_capabilities must be a non-empty list")
        return
    seen = set()
    for index, item in enumerate(capabilities):
        label = f"{path.relative_to(root)}: optional_capabilities[{index}]"
        if not isinstance(item, dict):
            rep.fail(f"{label}: expected an object")
            continue
        missing = [field for field in CAPABILITY_REQUIRED_FIELDS if field not in item]
        if missing:
            rep.fail(f"{label}: missing {missing}")
            continue
        skill = str(item.get("skill", ""))
        role = str(item.get("role", ""))
        template = str(item.get("template", ""))
        if skill in seen:
            rep.fail(f"{label}: duplicate skill {skill!r}")
        seen.add(skill)
        checks = (
            (plugin / "skills" / skill / "SKILL.md", "skill"),
            (root / "subagents" / f"{role}.toml", "role"),
            (plugin / template, "template"),
            (plugin / str(item.get("verification_evidence", "")), "verification evidence"),
        )
        for target, kind in checks:
            if target.is_file():
                rep.ok(f"{skill}: {kind} exists")
            else:
                rep.fail(f"{label}: {kind} target missing: {target.relative_to(root).as_posix()}")
        depends = item.get("depends_on")
        if not isinstance(depends, list) or not depends:
            rep.fail(f"{label}: depends_on must be a non-empty list")
        elif not all(isinstance(dep, str) and (plugin / "skills" / dep / "SKILL.md").is_file() for dep in depends):
            rep.fail(f"{label}: depends_on contains a missing skill")
        if not str(item.get("required_when", "")).strip():
            rep.fail(f"{label}: required_when must explain activation")
        if not str(item.get("status", "")).startswith("implemented_repository"):
            rep.fail(f"{label}: status must distinguish repository implementation from runtime validation")
    required_skills = {"game-online-backend", "game-telemetry-engineering", "game-account-security",
                       "game-accessibility", "wechat-minigame-operations"}
    missing_skills = sorted(required_skills - seen)
    if missing_skills:
        rep.fail(f"{path.relative_to(root)}: required capability skills missing from inventory: {missing_skills}")
    boundary = ("NOT ASSESSED: repository inventory only; deployed services, collectors, devices, "
                "representative players, builds, and platform approval require target-project evidence")
    if boundary in (root / "README.md").read_text(encoding="utf-8") or boundary in (
        root / "README.zh-CN.md"
    ).read_text(encoding="utf-8"):
        rep.ok("runtime boundary is documented")
    else:
        rep.fail("README must document the capability inventory runtime boundary")
    readme_zh = root / "README.zh-CN.md"
    readme_en = root / "README.md"
    for readme in (readme_zh, readme_en):
        if not readme.is_file():
            continue
        source = readme.read_text(encoding="utf-8")
        expected = f"{len(skill_dirs)} " + ("个技能" if readme == readme_zh else "Codex skills")
        if expected in source:
            rep.ok(f"{readme.name}: skill count {len(skill_dirs)}")
        else:
            rep.fail(f"{readme.name}: skill count is stale; expected {expected}")


def check_tests(plugin: Path, root: Path, rep: Reporter) -> None:
    rep.section("tests")
    tests_dir = plugin / "tests"
    files = sorted(tests_dir.glob("test_*.py")) if tests_dir.is_dir() else []
    if not files:
        rep.fail("tests/: no test_*.py files found")
        return
    for path in files:
        rel = path.relative_to(root).as_posix()
        text = path.read_text(encoding="utf-8")
        if "unittest" not in text and "pytest" not in text:
            rep.warn(f"{rel}: no unittest/pytest import detected")
        try:
            compile(text, str(path), "exec")
        except SyntaxError as exc:
            rep.fail(f"{rel}: SyntaxError line {exc.lineno}: {exc.msg}")
            continue
        rep.ok(path.name)


def check_version_docs(root: Path, plugin: Path, version: str | None, rep: Reporter) -> None:
    rep.section("version consistency")
    if not version:
        return
    docs = {
        "INSTALL.md": root / "INSTALL.md",
        "OPTIMIZATION.md latest heading": root / "OPTIMIZATION.md",
        "plugin README.md": plugin / "README.md",
    }
    for label, path in docs.items():
        if not path.is_file():
            rep.fail(f"{label}: missing; expected current version v{version}")
            continue
        first_line = next(
            (line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()),
            "",
        )
        marker = rf"(?<![\w.])v{re.escape(version)}(?![\w.])"
        if first_line.startswith("# ") and re.search(marker, first_line):
            rep.ok(f"{label} heading matches v{version}")
        else:
            rep.fail(f"{label} heading does not match current plugin version v{version}: {first_line!r}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=Path(__file__).resolve().parents[1], type=Path)
    args = parser.parse_args()
    root = args.root.resolve()
    rep = Reporter()

    print(f"validating {root}")
    check_root(root, rep)
    check_manifests(root, rep)
    check_adapters(root, rep)
    plugin = root / PLUGIN_DIR
    version = check_plugin(plugin, rep) if plugin.is_dir() else None
    if plugin.is_dir():
        check_plugin_hooks(plugin, root, rep)
        check_skills(plugin, root, rep)
        check_capabilities(plugin, root, rep)
        check_scripts(plugin, root, rep)
        check_tests(plugin, root, rep)
    check_subagents(root, rep)
    check_version_docs(root, plugin, version, rep)

    print(f"\n{rep.checked} checks passed, {len(rep.warnings)} warnings, {len(rep.errors)} errors")
    for err in rep.errors:
        print(f"  ERROR {err}")
    for warn in rep.warnings:
        print(f"  WARN  {warn}")
    return 1 if rep.errors else 0


if __name__ == "__main__":
    sys.exit(main())
