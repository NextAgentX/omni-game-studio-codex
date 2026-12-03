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

    def _symlink_or_skip(self, link, target, is_dir=False):
        try:
            link.symlink_to(target, target_is_directory=is_dir)
        except (OSError, NotImplementedError) as exc:
            self.skipTest(f"symlink creation unavailable: {exc}")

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

    def test_directory_copy_excludes_python_bytecode_and_cache_directories(self):
        source = self.root / "script-tree"
        (source / "__pycache__").mkdir(parents=True)
        (source / "main.py").write_text("print('ok')", encoding="utf-8")
        (source / "__pycache__" / "main.cpython-314.pyc").write_bytes(b"cached")
        (source / "main.pyc").write_bytes(b"cached")
        (source / "main.pyo").write_bytes(b"cached")
        self._manifest("sample", [{"name": "skill", "files": [
            {"source": "script-tree", "destination": "scripts"},
        ]}])

        [package] = build_packages(self.root, "sample", self.output)

        packaged = package / "scripts"
        self.assertTrue((packaged / "main.py").is_file())
        self.assertFalse((packaged / "__pycache__").exists())
        self.assertEqual(list(packaged.rglob("*.pyc")), [])
        self.assertEqual(list(packaged.rglob("*.pyo")), [])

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

    def test_rejects_parent_child_destination_overlap_including_package_root(self):
        (self.root / "tree").mkdir()
        (self.root / "tree" / "nested.txt").write_text("nested")
        (self.root / "payload.txt").write_text("payload")
        invalid_mappings = (
            [
                {"source": "tree", "destination": "assets"},
                {"source": "payload.txt", "destination": "assets/file.txt"},
            ],
            [
                {"source": "tree", "destination": "."},
                {"source": "payload.txt", "destination": "another.txt"},
            ],
        )
        for files in invalid_mappings:
            with self.subTest(files=files):
                self._manifest("sample", [{"name": "skill", "files": files}])
                with self.assertRaisesRegex(PackageBuildError, "overlapping package destinations"):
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

    def test_rejects_windows_ambiguous_destination_components(self):
        (self.root / "a").write_text("a")
        for destination in ("nested/C:/escape", "nested/name.", "nested/CON.txt", "nested/name "):
            with self.subTest(destination=destination):
                self._manifest("sample", [{"name": "skill", "files": [
                    {"source": "a", "destination": destination},
                ]}])
                with self.assertRaises(PackageBuildError):
                    build_packages(self.root, "sample", self.output)
                self.assertFalse((self.output / "sample").exists())

    def test_prevalidates_recursive_directory_links(self):
        outside_file = Path(self.temp.name) / "outside.txt"
        outside_file.write_text("outside")
        outside_dir = Path(self.temp.name) / "outside-dir"
        outside_dir.mkdir()
        (outside_dir / "secret.txt").write_text("secret")
        source_dir = self.root / "tree"
        source_dir.mkdir()
        (source_dir / "safe.txt").write_text("safe")
        links = (
            (source_dir / "escape-file", outside_file, False),
            (source_dir / "dangling", self.root / "missing.txt", False),
            (source_dir / "escape-dir", outside_dir, True),
        )
        for link, target, is_dir in links:
            self._symlink_or_skip(link, target, is_dir)
            self._manifest("sample", [{"name": "skill", "files": [
                {"source": "payload", "destination": "first.txt"},
                {"source": "tree", "destination": "tree"},
            ]}])
            with self.subTest(link=link.name), self.assertRaises(PackageBuildError):
                build_packages(self.root, "sample", self.output)
            self.assertFalse((self.output / "sample").exists())
            link.unlink()

    def test_rejects_output_inside_directory_reached_by_source_link(self):
        source_dir = self.root / "tree"
        source_dir.mkdir()
        linked_dir = self.root / "linked-dir"
        linked_dir.mkdir()
        nested_output = linked_dir / "generated"
        self._symlink_or_skip(source_dir / "portal", linked_dir, is_dir=True)
        self._manifest("sample", [{"name": "skill", "files": [
            {"source": "tree", "destination": "."},
        ]}])
        with self.assertRaisesRegex(PackageBuildError, "inside mapped source"):
            build_packages(self.root, "sample", nested_output)
        self.assertFalse(nested_output.exists())

    def test_normalizes_relative_destination_separators_and_dot_segments(self):
        cases = (("./assets", "assets"), ("assets/", "assets"), ("a//b", "a/b"))
        for index, (destination, expected) in enumerate(cases):
            with self.subTest(destination=destination):
                output = Path(self.temp.name) / f"normalized-{index}"
                self._manifest("sample", [{"name": "skill", "files": [
                    {"source": "payload", "destination": destination},
                ]}])
                [package] = build_packages(self.root, "sample", output)
                self.assertEqual((package / expected).read_text(), "payload")

    def test_rejects_output_nested_in_mapped_source(self):
        source_dir = self.root / "source-tree"
        source_dir.mkdir()
        (source_dir / "file.txt").write_text("payload")
        nested_output = source_dir / "generated"
        self._manifest("sample", [{"name": "skill", "files": [
            {"source": "source-tree", "destination": "."},
        ]}])
        with self.assertRaisesRegex(PackageBuildError, "inside mapped source"):
            build_packages(self.root, "sample", nested_output)
        self.assertFalse(nested_output.exists())

    def test_rejects_target_and_package_output_links_outside_output_root(self):
        outside_target = Path(self.temp.name) / "external-target"
        outside_package = Path(self.temp.name) / "external-package"
        outside_target.mkdir()
        outside_package.mkdir()

        target_link_root = Path(self.temp.name) / "target-link-output"
        target_link_root.mkdir()
        self._symlink_or_skip(target_link_root / "sample", outside_target, is_dir=True)
        with self.assertRaises(PackageBuildError):
            build_packages(self.root, "sample", target_link_root)
        self.assertEqual(list(outside_target.iterdir()), [])

        package_link_root = Path(self.temp.name) / "package-link-output"
        (package_link_root / "sample").mkdir(parents=True)
        self._symlink_or_skip(package_link_root / "sample" / "skill", outside_package, is_dir=True)
        with self.assertRaises(PackageBuildError):
            build_packages(self.root, "sample", package_link_root)
        self.assertEqual(list(outside_package.iterdir()), [])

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
