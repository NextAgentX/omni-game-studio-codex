from pathlib import Path


def _after_compaction(**_event):
    """Observe a committed compaction; observer return values are ignored."""


def register(ctx):
    skills_dir = Path(__file__).parent / "skills"
    for skill_dir in sorted(skills_dir.iterdir()):
        skill_md = skill_dir / "SKILL.md"
        if skill_dir.is_dir() and skill_md.is_file():
            ctx.register_skill(skill_dir.name, skill_md)
    ctx.register_hook("post_compaction", _after_compaction)
