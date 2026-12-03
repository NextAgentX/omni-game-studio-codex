import json
import re
import tempfile
import tomllib
import unittest
from pathlib import Path

from tools.build_agent_packages import build_packages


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


class MarketplaceAdapterTests(unittest.TestCase):
    def check_package(
        self, target_id, manifest_path, *, role_dir="agents", role_suffix=".md",
        catalog_path=None, skill_entry=None, manifest_fields=None, notes=(),
    ):
        adapter = ROOT / "adapters" / target_id / "adapter.json"
        self.assertTrue(adapter.is_file(), f"Missing adapter manifest: {adapter}")
        registry = json.loads((ROOT / "adapters/targets.json").read_text(encoding="utf-8"))
        target = next(item for item in registry["targets"] if item["id"] == target_id)
        self.assertEqual(target["adapter_manifest"], f"adapters/{target_id}/adapter.json")
        self.assertIn(target["status"], {"packaged", "install-verified", "behavior-verified"})

        with tempfile.TemporaryDirectory() as directory:
            package, = build_packages(ROOT, target_id, Path(directory))
            plugin = package
            if catalog_path:
                catalog = json.loads((package / catalog_path).read_text(encoding="utf-8"))
                self.assertEqual(catalog["name"], package.name)
                entry, = catalog["plugins"]
                self.assertEqual(entry["name"], "omni-game-studio")
                plugin = (package / entry["source"]).resolve()
                self.assertTrue(plugin.is_relative_to(package))
                self.assertNotEqual(plugin, package)

            manifest = json.loads((plugin / manifest_path).read_text(encoding="utf-8"))
            self.assertEqual(manifest["name"], "omni-game-studio")
            self.assertRegex(manifest["version"], r"^\d+\.\d+\.\d+$")
            for key, value in (manifest_fields or {}).items():
                self.assertEqual(manifest[key], value)
            if skill_entry:
                self.assertEqual((plugin / manifest[skill_entry]).resolve(), plugin / "skills")

            shared = ROOT / "marketplace/plugins/omni-game-studio"
            skills = {path.parent.name for path in (shared / "skills").glob("*/SKILL.md")}
            self.assertTrue(skills)
            packaged_skills = list((plugin / "skills").glob("*/SKILL.md"))
            self.assertEqual({path.parent.name for path in packaged_skills}, skills)
            for skill in packaged_skills:
                for link in re.findall(r"\]\((\.\./\.\./(?:scripts|templates|references)/[^)]+)\)",
                                       skill.read_text(encoding="utf-8")):
                    self.assertTrue((skill.parent / link.split("#")[0]).exists(), link)
            for resource in ("scripts", "templates", "references"):
                paths = {path.relative_to(shared / resource) for path in (shared / resource).rglob("*")
                         if path.is_file() and "__pycache__" not in path.parts}
                self.assertTrue(paths)
                for path in paths:
                    self.assertTrue((plugin / resource / path).is_file(), str(path))

            roles = {path.stem: tomllib.loads(path.read_text(encoding="utf-8"))
                     for path in (ROOT / "subagents").glob("*.toml")}
            actual_roles = list((plugin / role_dir).glob("*.md"))
            self.assertEqual({path.name for path in actual_roles}, {name + role_suffix for name in roles})
            for path in actual_roles:
                role = roles[path.name.removesuffix(role_suffix)]
                frontmatter, body = path.read_text(encoding="utf-8").split("---\n", 2)[1:]
                self.assertIn(f'name: {json.dumps(role["name"], ensure_ascii=False)}', frontmatter)
                self.assertIn(f'description: {json.dumps(role["description"], ensure_ascii=False)}',
                              frontmatter)
                if target_id == "antigravity":
                    self.assertIn("subagent: true", frontmatter)
                    self.assertIn("mainAgent: false", frontmatter)
                    self.assertIn("commandExecutionPolicy: sandbox", frontmatter)
                    self.assertIn("tools:\n  - read_file\n  - edit_file\n  - write_file\n"
                                  "  - run_command\n  - search_web\n  - send_message", frontmatter)
                self.assertEqual(body, role["developer_instructions"])

            self.assertTrue({"hooks", "mcpServers", "sessionStart"}.isdisjoint(manifest))
            for inactive in ("hooks.json", "hooks/hooks.json", ".mcp.json", "mcp.json",
                             "mcp_config.json", "com.github.copilot/hooks/hooks.json"):
                self.assertFalse((plugin / inactive).exists(), inactive)
            readme = (plugin / "README.md").read_text(encoding="utf-8").casefold()
            capability_text = " ".join(target[field] for field in ("role_mode", "hook_mode", "mcp_mode"))
            for note in notes:
                self.assertIn(note.casefold(), readme)
                self.assertIn(note.casefold(), capability_text.casefold())
            for url in target["source_urls"]:
                self.assertIn(url.casefold(), readme)

    def test_antigravity(self):
        self.check_package("antigravity", "plugin.json", notes=("MCP variables",))

    def test_cursor(self):
        self.check_package("cursor", ".cursor-plugin/plugin.json", skill_entry="skills")

    def test_devin_cli(self):
        self.check_package("devin-cli", ".devin-plugin/plugin.json", skill_entry="skills",
                           manifest_fields={"platforms": ["local"]},
                           notes=("local Devin CLI/Desktop only", "fail open"))

    def test_factory_droid(self):
        self.check_package("factory-droid", ".factory-plugin/plugin.json", role_dir="droids",
                           catalog_path=".factory-plugin/marketplace.json", notes=("managed policy",))

    def test_gemini_cli(self):
        self.check_package("gemini-cli", "gemini-extension.json", notes=("preview", "workspace trust"))

    def test_github_copilot_cli(self):
        self.check_package("github-copilot-cli", "plugin.json", role_suffix=".agent.md",
                           role_dir="com.github.copilot/agents",
                           catalog_path=".github/plugin/marketplace.json",
                           manifest_fields={"$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"},
                           notes=("managed policy",))

    def test_grok_build_cli(self):
        self.check_package("grok-build-cli", "plugin.json", catalog_path=".grok-plugin/marketplace.json",
                           notes=("enabled", "trust"))

    def test_kimi_code(self):
        self.check_package("kimi-code", "kimi.plugin.json", skill_entry="skills",
                           notes=("beta", "experimental", "enabled"))


if __name__ == "__main__":
    unittest.main()


if __name__ == "__main__":
    unittest.main()
