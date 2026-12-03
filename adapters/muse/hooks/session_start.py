import json


print(json.dumps({
    "hookSpecificOutput": {
        "hookEventName": "SessionStart",
        "additionalContext": "When a task matches a bundled Omni Game Studio skill, inspect and follow that skill's SKILL.md. Use the installed plugin root to resolve its references and resources.",
    }
}))
