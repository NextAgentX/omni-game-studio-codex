import type { ExtensionAPI } from "@earendil-works/pi-coding-agent";

export default function (pi: ExtensionAPI) {
  pi.on("before_agent_start", async (event) => ({
    message: {
      customType: "omni-game-studio-bootstrap",
      content: "When a task matches a bundled skill, read its SKILL.md and follow its workflow. Bundled skills are available through Pi's native skill discovery.",
      display: false,
    },
  }));

  pi.on("session_before_compact", async () => {});
  pi.on("session_compact", async () => {});
  pi.on("session_compact_failed", async () => {});
}
