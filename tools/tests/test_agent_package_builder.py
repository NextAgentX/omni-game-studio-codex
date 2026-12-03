import json
import tempfile
import unittest
from pathlib import Path

from tools.build_agent_packages import PackageBuildError, build_packages


class PackageBuilderTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "repo"
        self.root.mkdir()
        (self.root / "adapters").mkdir()
        self.output = Path(self.temp.name) / "out"
        self._registry(["sample", "empty"])
        (self.root / "payload").write_text("payload")
        self._manifest("sample", [{"name": "skill", "files": [{"source": "payload", "destination": "payload"}]}])

    def _registry(self, ids):
        path = self.root / "adapters" / "targets.json"
        path.write_text(json.dumps({"schema_version": 1, "targets": [{"id": item} for item in ids]}))

    def _manifest(self, target, packages):
        folder = self.root / "adapters" / target
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "adapter.json").write_text(json.dumps({"target_id": target, "packages": packages}))

    def test_copies_file_and_directory_and_builds_multiple_payloads(self):
        (self.root / "one.txt").write_text("one")
        (self.root / "tree").mkdir()
        (self.root / "tree" / "two.txt").write_text("two")
        self._manifest("sample", [
            {"name": "skill", "files": [
                {"source": "one.txt", "destination": "nested/one.txt"},
                {"source": "tree", "destination": "content"},
            ]},
            {"name": "expert", "files": [{"source": "one.txt", "destination": "copy.txt"}]},
        ])
        outputs = build_packages(self.root, "sample", self.output)
        self.assertEqual([p.name for p in outputs], ["skill", "expert"])
        self.assertEqual((outputs[0] / "nested/one.txt").read_text(), "one")
        self.assertEqual((outputs[0] / "content/two.txt").read_text(), "two")
        self.assertEqual((outputs[1] / "copy.txt").read_text(), "one")

    def test_rejects_missing_and_traversing_sources(self):
        for source in ("missing", "../outside"):
            with self.subTest(source=source):
                self._manifest("sample", [{"name": "skill", "files": [{"source": source, "destination": "x"}]}])
                with self.assertRaises(PackageBuildError):
                    build_packages(self.root, "sample", self.output)
                self.assertFalse((self.output / "sample").exists())

    def test_rejects_absolute_source(self):
        absolute = str(self.root / "thing")
        (self.root / "thing").write_text("x")
        self._manifest("sample", [{"name": "skill", "files": [{"source": absolute, "destination": "x"}]}])
        with self.assertRaises(PackageBuildError):
            build_packages(self.root, "sample", self.output)

    def test_rejects_destination_traversal_and_duplicate_normalized_paths(self):
        (self.root / "a").write_text("a")
        cases = [
            [{"source": "a", "destination": "../escape"}],
            [{"source": "a", "destination": "same"}, {"source": "a", "destination": "./same"}],
        ]
        for files in cases:
            with self.subTest(files=files):
                self._manifest("sample", [{"name": "skill", "files": files}])
                with self.assertRaises(PackageBuildError):
                    build_packages(self.root, "sample", self.output)
                self.assertFalse((self.output / "sample").exists())

    def test_prevalidates_all_sources_before_copying(self):
        (self.root / "valid").write_text("valid")
        self._manifest("sample", [{"name": "skill", "files": [
            {"source": "valid", "destination": "valid"},
            {"source": "missing", "destination": "missing"},
        ]}])
        with self.assertRaises(PackageBuildError):
            build_packages(self.root, "sample", self.output)
        self.assertFalse((self.output / "sample").exists())

    def test_rejects_windows_absolute_destination_and_casefold_duplicate(self):
        (self.root / "a").write_text("a")
        invalid_manifests = [
            [{"source": "a", "destination": "C:/escape"}],
            [{"source": "a", "destination": "same"}, {"source": "a", "destination": "SAME"}],
        ]
        for files in invalid_manifests:
            with self.subTest(files=files):
                self._manifest("sample", [{"name": "skill", "files": files}])
                with self.assertRaises(PackageBuildError):
                    build_packages(self.root, "sample", self.output)
                self.assertFalse((self.output / "sample").exists())

    def test_rejects_output_if_nonempty(self):
        (self.root / "a").write_text("a")
        self._manifest("sample", [{"name": "skill", "files": [{"source": "a", "destination": "a"}]}])
        output = self.output / "sample" / "skill"
        output.mkdir(parents=True)
        (output / "existing").write_text("keep")
        with self.assertRaises(PackageBuildError):
            build_packages(self.root, "sample", self.output)

    def test_unknown_target_rejected(self):
        with self.assertRaisesRegex(PackageBuildError, "unknown target"):
            build_packages(self.root, "unknown", self.output)

    def test_all_skips_targets_without_manifest_and_preserves_other_output(self):
        (self.root / "payload").write_text("ok")
        self._manifest("sample", [{"name": "skill", "files": [{"source": "payload", "destination": "payload"}]}])
        (self.output / "other" / "package").mkdir(parents=True)
        outputs = build_packages(self.root, "all", self.output)
        self.assertEqual(len(outputs), 1)
        self.assertTrue((self.output / "other/package").is_dir())



if __name__ == "__main__":
    unittest.main()
