import json
import re
import tomllib
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
ADAPTER = ROOT / "adapters" / "claude-code"
DSH_ADAPTER = ROOT / "adapters" / "dsh"
TRAE_ADAPTER = ROOT / "adapters" / "trae"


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


class DSHAdapterTests(unittest.TestCase):
    def test_package_contract_exposes_shared_skills_and_provider_routing(self):
        registry = json.loads((ROOT / "adapters" / "targets.json").read_text(encoding="utf-8"))
        target = next(item for item in registry["targets"] if item["id"] == "dsh")
        self.assertEqual(target["adapter_manifest"], "adapters/dsh/adapter.json")

        manifest = json.loads((DSH_ADAPTER / "adapter.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["target_id"], "dsh")
        files = manifest["packages"][0]["files"]
        mappings = {entry["destination"]: entry["source"] for entry in files}
        skill_destination = ".agents/skills"
        self.assertEqual(mappings[skill_destination], "marketplace/plugins/omni-game-studio/skills")
        self.assertTrue((ROOT / mappings[skill_destination]).is_dir())
        self.assertTrue((DSH_ADAPTER / "README.md").is_file())
        self.assertNotIn("agents", mappings)
        self.assertFalse(any("hook" in destination.casefold() for destination in mappings))
        self.assertFalse(any(destination.endswith((".toml", "hooks.json")) for destination in mappings))

        readme = (DSH_ADAPTER / "README.md").read_text(encoding="utf-8")
        self.assertIn("python tools/build_agent_packages.py --target dsh --out build/agent-packages-dsh-01", readme)
        self.assertIn("must be an immediate child", readme)
        self.assertIn("directly into", readme)
        self.assertNotIn(".agents/skills/omni-game-studio", readme)
        self.assertIn("@deepseek-ai/dsh-tool-subagent", readme)
        self.assertIn("@deepseek-ai/dsh-subagent", readme)
        self.assertIn("does not configure a provider", readme)
        self.assertIn("does not install hooks", readme)


class WorkBuddyAdapterTests(unittest.TestCase):
    def test_skill_only_manifest_is_registered_and_experts_are_deferred(self):
        registry = json.loads((ROOT / "adapters/targets.json").read_text(encoding="utf-8"))
        target = next(item for item in registry["targets"] if item["id"] == "workbuddy")
        self.assertEqual(target["adapter_manifest"], "adapters/workbuddy/adapter.json")
        self.assertIn("deferred", target["role_mode"].casefold())
        manifest = json.loads((ROOT / target["adapter_manifest"]).read_text(encoding="utf-8"))
        self.assertEqual([package["name"] for package in manifest["packages"]], ["omni-game-studio-skills"])
        readme = (ROOT / "adapters/workbuddy/README.md").read_text(encoding="utf-8")
        self.assertIn("deferred", readme)
        self.assertIn("not included", readme)
        self.assertIn("AgentTool", readme)
        self.assertIn("deferred", readme[readme.index("including"):].casefold())
        self.assertNotIn("MCP server is required", readme)


class TRAEAdapterTests(unittest.TestCase):
    def test_paths_and_package_manifest_match_documented_layout(self):
        registry = json.loads((ROOT / "adapters/targets.json").read_text(encoding="utf-8"))
        target = next(item for item in registry["targets"] if item["id"] == "trae")
        self.assertEqual(target["adapter_manifest"], "adapters/trae/adapter.json")
        self.assertEqual(target["status"], "packaged")
        manifest = json.loads((TRAE_ADAPTER / "adapter.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["target_id"], "trae")
        mappings = {item["destination"]: item["source"] for item in manifest["packages"][0]["files"]}
        self.assertEqual(mappings[".trae/skills"], "marketplace/plugins/omni-game-studio/skills")
        self.assertEqual(mappings[".trae/agents"], "adapters/trae/agents")
        self.assertTrue((TRAE_ADAPTER / "README.md").is_file())
        self.assertNotIn(".trae/mcp.json", mappings)
        self.assertFalse((TRAE_ADAPTER / "hooks.json").exists())

    def test_generated_roles_preserve_toml_metadata_and_instruction_body(self):
        agents = list((TRAE_ADAPTER / "agents").glob("*.md"))
        sources = {path.stem: tomllib.loads(path.read_text(encoding="utf-8")) for path in (ROOT / "subagents").glob("*.toml")}
        self.assertEqual(len(agents), 25)
        self.assertEqual({path.stem for path in agents}, set(sources))
        for path in agents:
            with self.subTest(agent=path.name):
                content = path.read_text(encoding="utf-8")
                role = sources[path.stem]
                self.assertIn(f'name: {json.dumps(role["name"], ensure_ascii=False)}', content)
                self.assertIn(f'description: {json.dumps(role["description"], ensure_ascii=False)}', content)
                self.assertEqual(content.split("---\n", 2)[2], role["developer_instructions"])

    def test_readme_documents_install_surfaces_beta_and_omitted_capabilities(self):
        readme = (TRAE_ADAPTER / "README.md").read_text(encoding="utf-8")
        for required in (".trae/skills", "~/.trae/skills", ".trae-cn/agents", "Subagents Directory", "beta", ".trae/mcp.json", "hooks.json", "payload", "runtime verification"):
            self.assertIn(required.casefold(), readme.casefold())


if __name__ == "__main__":
    unittest.main()


if __name__ == "__main__":
    unittest.main()
