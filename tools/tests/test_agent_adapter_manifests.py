import json
import re
import tomllib
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
ADAPTER = ROOT / "adapters" / "claude-code"


class ClaudeAdapterTests(unittest.TestCase):
    def test_plugin_manifest_and_shared_resource_tree(self):
        manifest = json.loads((ADAPTER / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["name"], "omni-game-studio")
        self.assertTrue(manifest.get("version"))
        self.assertTrue((ADAPTER / "agents").is_dir())
        self.assertTrue((ROOT / "marketplace/plugins/omni-game-studio/skills").is_dir())
        package = json.loads((ADAPTER / "adapter.json").read_text(encoding="utf-8"))
        mappings = package["packages"][0]["files"]
        destinations = {entry["destination"] for entry in mappings}
        self.assertTrue({".claude-plugin/plugin.json", "agents", "skills", "scripts", "templates", "references"}.issubset(destinations))
        self.assertNotIn("hooks", destinations)
        self.assertNotIn("mcp.json", destinations)
        references = next(entry for entry in mappings if entry["destination"] == "references")
        self.assertTrue((ROOT / references["source"] / "host-tool-map.md").is_file())

    def test_all_agents_have_valid_frontmatter_and_toml_sources(self):
        agents = list((ADAPTER / "agents").glob("*.md"))
        sources = {tomllib.loads(path.read_text(encoding="utf-8"))["name"] for path in (ROOT / "subagents").glob("*.toml")}
        self.assertEqual(len(agents), 25)
        self.assertEqual({path.stem for path in agents}, sources)
        for path in agents:
            with self.subTest(agent=path.name):
                content = path.read_text(encoding="utf-8")
                self.assertRegex(content, r"(?s)^---\nname: \".+\"\ndescription: \".+\"\n---\n")


if __name__ == "__main__":
    unittest.main()
