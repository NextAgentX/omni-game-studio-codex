import json
import tempfile
import unittest
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO

from tools.validate_repo import Reporter, check_adapters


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

    def test_validator_accepts_repository_registry(self):
        rep = Reporter()
        with redirect_stdout(StringIO()):
            check_adapters(ROOT, rep)
        self.assertEqual(rep.errors, [])

    def _check_fixture(self, target, manifest_data=None):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            adapter_path = "adapters/sample/adapter.json"
            target["adapter_manifest"] = adapter_path
            (root / "adapters" / "sample").mkdir(parents=True)
            (root / "source.txt").write_text("source", encoding="utf-8")
            (root / "adapters" / "targets.json").write_text(
                json.dumps({"schema_version": 1, "targets": [target]}), encoding="utf-8"
            )
            if manifest_data is not None:
                (root / adapter_path).write_text(json.dumps(manifest_data), encoding="utf-8")
            rep = Reporter()
            with redirect_stdout(StringIO()):
                check_adapters(root, rep)
            return rep.errors

    def _packaged_target(self):
        return {
            "id": "sample", "display_name": "Sample", "install_surface": "CLI",
            "distribution": "package", "skill_mode": "skills", "role_mode": "agents",
            "hook_mode": "hooks", "mcp_mode": "MCP", "status": "packaged",
            "source_urls": ["https://example.com/docs"],
        }

    def _manifest(self, target_id="sample", destination="bundle", additional_destinations=()):
        files = [{"source": "source.txt", "destination": path}
                 for path in (destination, *additional_destinations)]
        return {"target_id": target_id, "packages": [{"name": "sample", "files": files}]}

    def test_unknown_manifest_target_is_rejected(self):
        errors = self._check_fixture(self._packaged_target(), self._manifest("other"))
        self.assertTrue(any("target_id" in error for error in errors), errors)

    def test_invalid_status_is_rejected(self):
        target = self._packaged_target()
        target["status"] = "ready-ish"
        errors = self._check_fixture(target, self._manifest())
        self.assertTrue(any("invalid status" in error for error in errors), errors)

    def test_missing_packaged_manifest_is_rejected(self):
        errors = self._check_fixture(self._packaged_target())
        self.assertTrue(any("manifest missing" in error for error in errors), errors)

    def test_unsafe_mapped_destination_is_rejected(self):
        errors = self._check_fixture(self._packaged_target(), self._manifest(destination="../escape"))
        self.assertTrue(any("unsafe destination" in error for error in errors), errors)

    def test_windows_invalid_destination_components_are_rejected(self):
        invalid_destinations = (
            "CON", "folder/NUL.txt", "COM1.log", "folder/name.", "folder/name ",
            "file:stream", "bad<name", "bad|name", "bad?name", "bad*name", "bad\x01name",
            "C:/absolute/path",
        )
        for destination in invalid_destinations:
            with self.subTest(destination=destination):
                errors = self._check_fixture(
                    self._packaged_target(), self._manifest(destination=destination)
                )
                self.assertTrue(any("unsafe destination" in error for error in errors), errors)

    def test_parent_child_destinations_are_rejected(self):
        for destinations in (("bundle", ("bundle/file.txt",)),
                              ("bundle/file.txt", ("bundle",))):
            with self.subTest(destinations=destinations):
                errors = self._check_fixture(
                    self._packaged_target(),
                    self._manifest(destination=destinations[0], additional_destinations=destinations[1]),
                )
                self.assertTrue(any("overlapping destinations" in error for error in errors), errors)

    def test_same_destination_in_independent_packages_is_allowed(self):
        manifest = self._manifest()
        manifest["packages"].append({"name": "second", "files": [
            {"source": "source.txt", "destination": "bundle"}
        ]})
        errors = self._check_fixture(self._packaged_target(), manifest)
        self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main()
