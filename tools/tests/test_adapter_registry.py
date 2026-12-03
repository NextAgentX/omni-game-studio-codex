import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
REGISTRY_PATH = ROOT / "adapters" / "targets.json"
EXPECTED_IDS = {
    "claude-code", "antigravity", "codex-app", "codex-cli", "cursor",
    "devin-cli", "factory-droid", "gemini-cli", "github-copilot-cli",
    "grok-build-cli", "kimi-code", "opencode", "pi", "qwen-code",
    "hermes-agent", "muse", "dsh", "workbuddy", "trae",
}
REQUIRED_FIELDS = {
    "id", "display_name", "install_surface", "distribution", "skill_mode",
    "role_mode", "hook_mode", "mcp_mode", "adapter_manifest", "status",
    "source_urls",
}
VALID_STATUSES = {"planned", "packaged", "install-verified", "behavior-verified"}


class AdapterRegistryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with REGISTRY_PATH.open(encoding="utf-8") as registry_file:
            cls.registry = json.load(registry_file)

    def test_registry_schema_and_exact_target_set(self):
        self.assertEqual(self.registry["schema_version"], 1)
        targets = self.registry["targets"]
        ids = [target["id"] for target in targets]
        self.assertEqual(set(ids), EXPECTED_IDS)
        self.assertEqual(len(ids), len(set(ids)))

    def test_target_fields_and_status_values(self):
        for target in self.registry["targets"]:
            with self.subTest(target=target.get("id")):
                self.assertTrue(REQUIRED_FIELDS.issubset(target))
                self.assertIn(target["status"], VALID_STATUSES)
                for field in REQUIRED_FIELDS - {"source_urls"}:
                    self.assertTrue(target[field], f"{field} must be populated")
                self.assertIsInstance(target["source_urls"], list)
                self.assertTrue(target["source_urls"])

    def test_non_planned_targets_reference_existing_manifest(self):
        for target in self.registry["targets"]:
            if target["status"] == "planned":
                continue
            manifest = (ROOT / target["adapter_manifest"]).resolve()
            with self.subTest(target=target["id"]):
                self.assertTrue(manifest.is_relative_to(ROOT.resolve()))
                self.assertTrue(manifest.is_file(), str(manifest))


if __name__ == "__main__":
    unittest.main()
