import json
import re
import tempfile
import unittest
from pathlib import Path

from tools.generate_workbuddy_packages import generate_skills


ROOT = Path(__file__).resolve().parents[2]


class WorkBuddyPackageGenerationTests(unittest.TestCase):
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
                body = re.fullmatch(r"---\n.*?\n---\n?(.*)", original, re.DOTALL).group(1)
                rendered = target.read_text(encoding="utf-8")
                self.assertEqual(target.relative_to(output).as_posix(), f"{target.parent.name}/SKILL.md")
                self.assertIn('display_name: "', rendered)
                self.assertIn('display_name_en: "', rendered)
                self.assertIn('description_zh: "', rendered)
                self.assertIn('description_en: "', rendered)
                self.assertIn('version: "', rendered)
                self.assertIn('author: "AgentX"', rendered)
                self.assertEqual(re.fullmatch(r"---\n.*?\n---\n?(.*)", rendered, re.DOTALL).group(1), body)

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


if __name__ == "__main__":
    unittest.main()
