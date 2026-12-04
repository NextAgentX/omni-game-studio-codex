import json
import re
import tempfile
import unittest
from pathlib import Path

from tools.generate_workbuddy_packages import WorkBuddyGenerationError, _resource_links, generate_skills


ROOT = Path(__file__).resolve().parents[2]


class WorkBuddyPackageGenerationTests(unittest.TestCase):
    def _symlink_or_skip(self, link, target, is_dir=False):
        try:
            link.symlink_to(target, target_is_directory=is_dir)
        except (OSError, NotImplementedError) as exc:
            self.skipTest(f"symlink creation unavailable: {exc}")

    def _single_skill_fixture(self, root, body):
        source = root / "plugin/skills/demo-skill"
        source.mkdir(parents=True)
        (source / "SKILL.md").write_text(
            f"---\nname: demo-skill\ndescription: Symlink safety fixture\n---\n{body}\n",
            encoding="utf-8",
        )
        metadata = root / "metadata.json"
        metadata.write_text(json.dumps({"demo-skill": {
            "display_name": "演示", "display_name_en": "Demo Skill",
            "description_zh": "符号链接测试", "description_en": "Symlink safety fixture",
            "version": "1.0.0", "author": "AgentX",
        }}, ensure_ascii=False), encoding="utf-8")
        return root / "plugin/skills", metadata, root / "generated/skills"

    def test_generated_skill_layout_metadata_and_canonical_body(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "out"
            generated = generate_skills(
                ROOT / "marketplace/plugins/omni-game-studio/skills",
                ROOT / "adapters/workbuddy/skill-metadata.json",
                output,
            )
            self.assertEqual(len(generated), len(list((ROOT / "marketplace/plugins/omni-game-studio/skills").glob("*/SKILL.md"))))
            for target in generated:
                source = ROOT / "marketplace/plugins/omni-game-studio/skills" / target.parent.name / "SKILL.md"
                original = source.read_text(encoding="utf-8")
                canonical_description = re.search(r"(?m)^description: (.+)$", original).group(1)
                body = re.fullmatch(r"---\n.*?\n---\n?(.*)", original, re.DOTALL).group(1)
                rendered = target.read_text(encoding="utf-8")
                self.assertEqual(target.relative_to(output).as_posix(), f"{target.parent.name}/SKILL.md")
                self.assertIn('display_name: "', rendered)
                self.assertIn('display_name_en: "', rendered)
                rendered_description = re.search(r"(?m)^description: (.+)$", rendered).group(1)
                self.assertEqual(json.loads(rendered_description), canonical_description)
                self.assertIn('description_zh: "', rendered)
                self.assertIn('description_en: "', rendered)
                self.assertIn('version: "', rendered)
                self.assertIn('author: "AgentX"', rendered)
                self.assertEqual(re.fullmatch(r"---\n.*?\n---\n?(.*)", rendered, re.DOTALL).group(1), body)

    def test_generated_resource_trees_exclude_python_cache_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source, metadata, output = self._single_skill_fixture(root, "Use scripts/ for source code.")
            scripts = source.parent / "scripts"
            cache = scripts / "__pycache__"
            cache.mkdir(parents=True)
            (scripts / "keep.py").write_text("print('ok')\n", encoding="utf-8")
            (scripts / "loose.pyc").write_bytes(b"bytecode")
            (cache / "cached.cpython-312.pyc").write_bytes(b"cached bytecode")

            generate_skills(source, metadata, output)

            packaged_scripts = output / "demo-skill/scripts"
            self.assertTrue((packaged_scripts / "keep.py").is_file())
            self.assertFalse((packaged_scripts / "__pycache__").exists())
            self.assertFalse((packaged_scripts / "loose.pyc").exists())

    def test_generation_replaces_previously_managed_skill_tree_and_refuses_unmarked_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "out"
            output.mkdir()
            (output / "unrelated.txt").write_text("preserve", encoding="utf-8")
            with self.assertRaises(WorkBuddyGenerationError):
                generate_skills(ROOT / "marketplace/plugins/omni-game-studio/skills", ROOT / "adapters/workbuddy/skill-metadata.json", output)
            (output / "unrelated.txt").unlink()
            generate_skills(ROOT / "marketplace/plugins/omni-game-studio/skills", ROOT / "adapters/workbuddy/skill-metadata.json", output)
            stale = output / "removed-skill"
            stale.mkdir()
            (stale / "SKILL.md").write_text("stale", encoding="utf-8")
            marker = output.parent / ".out.workbuddy-generated.json"
            ownership = json.loads(marker.read_text(encoding="utf-8"))
            ownership["skills"].append("removed-skill")
            marker.write_text(json.dumps(ownership), encoding="utf-8")
            # Also add an obsolete resource to a currently generated skill.
            resource = output / "cocos-engineering" / "scripts" / "stale.py"
            resource.parent.mkdir(parents=True)
            resource.write_text("stale", encoding="utf-8")
            generate_skills(ROOT / "marketplace/plugins/omni-game-studio/skills", ROOT / "adapters/workbuddy/skill-metadata.json", output)
            self.assertFalse(stale.exists())
            self.assertFalse(resource.exists())
            self.assertTrue((output / "cocos-engineering/SKILL.md").is_file())

    def test_changed_sources_metadata_remove_stale_bundle_and_resources_without_touching_outside(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "plugin" / "skills"
            output = root / "generated" / "skills"
            outside = root / "outside.txt"
            outside.write_text("keep", encoding="utf-8")
            (source / "old-skill").mkdir(parents=True)
            (source / "old-skill/SKILL.md").write_text(
                '---\nname: old-skill\ndescription: Old purpose\n---\nUse templates/old.txt\n\nOld body.\n', encoding="utf-8")
            (source / "retained-skill").mkdir()
            (source / "retained-skill/SKILL.md").write_text(
                '---\nname: retained-skill\ndescription: Before update\n---\nUse templates/obsolete.txt\n\nBefore body.\n', encoding="utf-8")
            (root / "plugin/templates").mkdir()
            (root / "plugin/templates/old.txt").write_text("old resource", encoding="utf-8")
            (root / "plugin/templates/obsolete.txt").write_text("obsolete resource", encoding="utf-8")
            metadata = root / "metadata.json"
            old_meta = {"display_name":"旧技能","display_name_en":"Old Skill","description_zh":"旧用途","description_en":"Old purpose","version":"1.0.0","author":"AgentX"}
            retained_meta = {"display_name":"保留技能","display_name_en":"Retained Skill","description_zh":"更新前","description_en":"Before update","version":"1.0.0","author":"AgentX"}
            metadata.write_text(json.dumps({"old-skill":old_meta,"retained-skill":retained_meta}, ensure_ascii=False), encoding="utf-8")
            generate_skills(source, metadata, output)
            self.assertTrue((output / "old-skill/templates/old.txt").is_file())
            self.assertTrue((output / "retained-skill/templates/obsolete.txt").is_file())

            (source / "old-skill/SKILL.md").unlink()
            (source / "old-skill").rmdir()
            (source / "retained-skill/SKILL.md").write_text(
                '---\nname: retained-skill\ndescription: Updated canonical trigger\n---\nUpdated canonical body.\n', encoding="utf-8")
            (source / "new-skill").mkdir()
            (source / "new-skill/SKILL.md").write_text(
                '---\nname: new-skill\ndescription: Updated canonical trigger\n---\nNew canonical body.\n', encoding="utf-8")
            new_meta = {"display_name":"新技能","display_name_en":"New Skill","description_zh":"新用途","description_en":"Updated canonical trigger","version":"2.0.0","author":"AgentX"}
            retained_updated = {"display_name":"保留技能","display_name_en":"Retained Skill","description_zh":"更新后","description_en":"Updated canonical trigger","version":"2.0.0","author":"AgentX"}
            metadata.write_text(json.dumps({"new-skill":new_meta,"retained-skill":retained_updated}, ensure_ascii=False), encoding="utf-8")
            generate_skills(source, metadata, output)

            self.assertFalse((output / "old-skill").exists())
            self.assertFalse((output / "retained-skill/templates/obsolete.txt").exists())
            self.assertFalse((output / "new-skill/templates/old.txt").exists())
            rendered = (output / "new-skill/SKILL.md").read_text(encoding="utf-8")
            self.assertIn('description: "Updated canonical trigger"\n', rendered)
            self.assertTrue(rendered.endswith("New canonical body.\n"))
            retained = (output / "retained-skill/SKILL.md").read_text(encoding="utf-8")
            self.assertTrue(retained.endswith("Updated canonical body.\n"))
            self.assertEqual(outside.read_text(encoding="utf-8"), "keep")

    def test_committed_generated_tree_matches_fresh_generation(self):
        with tempfile.TemporaryDirectory() as tmp:
            fresh = Path(tmp) / "skills"
            generate_skills(ROOT / "marketplace/plugins/omni-game-studio/skills", ROOT / "adapters/workbuddy/skill-metadata.json", fresh)
            committed = ROOT / "adapters/workbuddy/generated/skills"
            snapshot = lambda base: {
                p.relative_to(base).as_posix(): p.read_bytes()
                for p in base.rglob("*")
                if p.is_file() and "__pycache__" not in p.parts and p.suffix not in {".pyc", ".pyo"}
            }
            self.assertEqual(snapshot(committed), snapshot(fresh))
            self.assertTrue(all(path.is_dir() for path in committed.iterdir()))
            self.assertTrue(all(path.is_dir() for path in fresh.iterdir()))
            self.assertFalse(any(path.name.startswith(".") for path in committed.iterdir()))
            self.assertFalse(any(path.name.startswith(".") for path in fresh.iterdir()))

            canonical = ROOT / "marketplace/plugins/omni-game-studio/skills"
            for source in canonical.glob("*/SKILL.md"):
                for linked in _resource_links(source.read_text(encoding="utf-8").split("---", 2)[-1]):
                    self.assertTrue((fresh / source.parent.name).joinpath(*linked.split("/")).exists(), (source.parent.name, linked))
            self.assertTrue((fresh / "game-production-pipeline/references/production-cycle.md").is_file())
            self.assertTrue((fresh / "game-production-pipeline/references/host-tool-map.md").is_file())
            self.assertTrue((fresh / "multiplatform-release/references/engine-matrix.md").is_file())
            self.assertTrue((fresh / "omni-game-studio/skills/multiplatform-release/references/engine-matrix.md").is_file())

    def test_resource_traversal_and_malformed_paths_are_rejected(self):
        invalid = (
            "references/../outside.txt",
            "../references/outside.txt",
            "/references/outside.txt",
            r"references\..\outside.txt",
            "references//outside.txt",
            "[resource](../../references/../../outside.txt)",
            r"[resource](C:\\tmp\\references\\outside.txt)",
        )
        for link in invalid:
            with self.subTest(link=link), self.assertRaises(WorkBuddyGenerationError):
                _resource_links(f"Use {link}")

    def test_missing_referenced_resource_is_an_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "plugin/skills/missing-skill"
            source.mkdir(parents=True)
            (source / "SKILL.md").write_text(
                "---\nname: missing-skill\ndescription: Missing resource test\n---\nSee references/missing.md\n",
                encoding="utf-8",
            )
            metadata = root / "metadata.json"
            metadata.write_text(json.dumps({"missing-skill": {"display_name":"缺失","display_name_en":"Missing","description_zh":"缺失资源","description_en":"Missing resource test","version":"1.0.0","author":"AgentX"}}), encoding="utf-8")
            with self.assertRaisesRegex(WorkBuddyGenerationError, "not found"):
                generate_skills(root / "plugin/skills", metadata, root / "generated/skills")

    def test_skill_local_resource_symlink_cannot_read_outside_allowed_root(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source_dir, metadata, output = self._single_skill_fixture(root, "See references/outside.md")
            outside = root / "outside.md"
            outside.write_text("keep external source", encoding="utf-8")
            link = source_dir / "demo-skill/references/outside.md"
            link.parent.mkdir()
            self._symlink_or_skip(link, outside)
            with self.assertRaisesRegex(WorkBuddyGenerationError, "escapes its canonical root"):
                generate_skills(source_dir, metadata, output)
            self.assertEqual(outside.read_text(encoding="utf-8"), "keep external source")

    def test_recursive_resource_tree_symlink_cannot_copy_outside_content(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source_dir, metadata, output = self._single_skill_fixture(root, "See templates/docs/")
            docs = root / "plugin/templates/docs"
            docs.mkdir(parents=True)
            (docs / "local.md").write_text("local", encoding="utf-8")
            outside = root / "outside.md"
            outside.write_text("keep external tree target", encoding="utf-8")
            self._symlink_or_skip(docs / "escape.md", outside)
            with self.assertRaisesRegex(WorkBuddyGenerationError, "symlink"):
                generate_skills(source_dir, metadata, output)
            self.assertEqual(outside.read_text(encoding="utf-8"), "keep external tree target")

    def test_managed_output_skill_directory_symlink_cannot_touch_outside_target(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source_dir, metadata, output = self._single_skill_fixture(root, "No external resources.")
            generate_skills(source_dir, metadata, output)
            outside = root / "outside-bundle"
            outside.mkdir()
            keep = outside / "keep.txt"
            keep.write_text("keep external bundle", encoding="utf-8")
            generated_skill = output / "demo-skill"
            for child in generated_skill.iterdir():
                child.unlink()
            generated_skill.rmdir()
            self._symlink_or_skip(generated_skill, outside, is_dir=True)
            with self.assertRaisesRegex(WorkBuddyGenerationError, "symlink"):
                generate_skills(source_dir, metadata, output)
            self.assertEqual(keep.read_text(encoding="utf-8"), "keep external bundle")

    def test_manifest_and_registry_defer_experts_and_have_no_mcp_dependency(self):
        manifest = json.loads((ROOT / "adapters/workbuddy/adapter.json").read_text(encoding="utf-8"))
        registry = json.loads((ROOT / "adapters/targets.json").read_text(encoding="utf-8"))
        target = next(row for row in registry["targets"] if row["id"] == "workbuddy")
        self.assertEqual(target["adapter_manifest"], "adapters/workbuddy/adapter.json")
        self.assertIn("deferred", target["role_mode"].casefold())
        self.assertEqual(len(manifest["packages"]), 1)
        destinations = {item["destination"] for item in manifest["packages"][0]["files"]}
        self.assertEqual(destinations, {"skills", "README.md"})
        self.assertFalse(any("expert" in path.casefold() or "mcp" in path.casefold() for path in destinations))

    def test_generation_is_reproducible(self):
        with tempfile.TemporaryDirectory() as tmp:
            first, second = Path(tmp) / "first", Path(tmp) / "second"
            generate_skills(ROOT / "marketplace/plugins/omni-game-studio/skills", ROOT / "adapters/workbuddy/skill-metadata.json", first)
            generate_skills(ROOT / "marketplace/plugins/omni-game-studio/skills", ROOT / "adapters/workbuddy/skill-metadata.json", second)
            relative = [p.relative_to(first) for p in first.rglob("*") if p.is_file()]
            self.assertEqual({p.as_posix(): (first / p).read_bytes() for p in relative}, {p.relative_to(second).as_posix(): p.read_bytes() for p in second.rglob("*") if p.is_file()})

    def test_sibling_outputs_have_independent_ownership_markers(self):
        with tempfile.TemporaryDirectory() as tmp:
            parent = Path(tmp)
            source = ROOT / "marketplace/plugins/omni-game-studio/skills"
            metadata = ROOT / "adapters/workbuddy/skill-metadata.json"
            first, second = parent / "first", parent / "second"
            generate_skills(source, metadata, first)
            first_marker = parent / ".first.workbuddy-generated.json"
            second_marker = parent / ".second.workbuddy-generated.json"
            self.assertTrue(first_marker.is_file())
            self.assertFalse(second_marker.exists())

            second.mkdir()
            (second / "unowned-data").mkdir()
            with self.assertRaises(WorkBuddyGenerationError):
                generate_skills(source, metadata, second)
            self.assertTrue((second / "unowned-data").is_dir())

            (second / "unowned-data").rmdir()
            generate_skills(source, metadata, second)
            stale = first / "stale-bundle"
            stale.mkdir()
            generate_skills(source, metadata, second)
            self.assertTrue(stale.is_dir())
            self.assertTrue(first_marker.is_file())
            self.assertTrue(second_marker.is_file())

    def test_marker_directory_is_rejected_before_reading(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "skills"
            output.mkdir()
            (output.parent / ".skills.workbuddy-generated.json").mkdir()
            with self.assertRaises(WorkBuddyGenerationError):
                generate_skills(ROOT / "marketplace/plugins/omni-game-studio/skills", ROOT / "adapters/workbuddy/skill-metadata.json", output)


if __name__ == "__main__":
    unittest.main()
