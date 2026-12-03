import json
import re
import tempfile
import tomllib
import unittest
from pathlib import Path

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


if __name__ == "__main__":
    unittest.main()
