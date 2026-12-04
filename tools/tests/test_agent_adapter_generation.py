import json
import re
import tempfile
import unittest
from pathlib import Path

try:
    import tomllib
except ModuleNotFoundError:  # Python < 3.11
    import tomli as tomllib

from tools.generate_agent_adapter_roles import generate_roles


ROOT = Path(__file__).resolve().parents[2]
SOURCES = ROOT / "subagents"
ADAPTER = ROOT / "adapters" / "claude-code"


class AgentAdapterGenerationTests(unittest.TestCase):
    def test_every_generated_prompt_matches_toml_source_exactly(self):
        with tempfile.TemporaryDirectory() as directory:
            generated = generate_roles(SOURCES, Path(directory))
            self.assertEqual(len(generated), 25)
            by_name = {path.stem: path.read_text(encoding="utf-8") for path in generated}
        self.assertEqual(set(by_name), {tomllib.loads(path.read_text(encoding="utf-8"))["name"] for path in SOURCES.glob("*.toml")})
        for source in SOURCES.glob("*.toml"):
            role = tomllib.loads(source.read_text(encoding="utf-8"))
            document = by_name[role["name"]]
            frontmatter, body = document.split("---\n", 2)[1:]
            self.assertEqual(json.loads(re.search(r"(?m)^name: (.+)$", frontmatter).group(1)), role["name"])
            self.assertEqual(json.loads(re.search(r"(?m)^description: (.+)$", frontmatter).group(1)), role["description"])
            self.assertEqual(body, role["developer_instructions"])

    def test_generation_removes_stale_markdown_and_preserves_other_files(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source_dir = root / "sources"
            output_dir = root / "agents"
            source_dir.mkdir()
            output_dir.mkdir()
            (source_dir / "current.toml").write_text(
                'name = "current-role"\ndescription = "Current role"\n'
                'developer_instructions = """Current instructions\ncontinued"""\n',
                encoding="utf-8",
            )
            stale = output_dir / "renamed-role.md"
            stale.write_text("obsolete", encoding="utf-8")
            other = output_dir / "notes.txt"
            other.write_text("keep", encoding="utf-8")
            nested = output_dir / "archive"
            nested.mkdir()
            (nested / "older-role.md").write_text("keep nested content", encoding="utf-8")

            generated = generate_roles(source_dir, output_dir)

            self.assertEqual([path.name for path in generated], ["current-role.md"])
            self.assertFalse(stale.exists())
            self.assertEqual(other.read_text(encoding="utf-8"), "keep")
            self.assertEqual((nested / "older-role.md").read_text(encoding="utf-8"), "keep nested content")

    def test_antigravity_roles_allow_required_tools_and_run_in_sandbox(self):
        with tempfile.TemporaryDirectory() as directory:
            generated = generate_roles(SOURCES, Path(directory), host="antigravity")
            self.assertEqual(len(generated), 25)
            for path in generated:
                frontmatter = path.read_text(encoding="utf-8").split("---\n", 2)[1]
                self.assertIn("mainAgent: false", frontmatter)
                self.assertIn("subagent: true", frontmatter)
                self.assertIn("commandExecutionPolicy: sandbox", frontmatter)
                self.assertIn(
                    "tools:\n  - read_file\n  - edit_file\n  - write_file\n"
                    "  - run_command\n  - search_web\n  - send_message",
                    frontmatter,
                )


if __name__ == "__main__":
    unittest.main()
