"""Tests for scoped Codex assessment lifecycle hooks."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

PLUGIN_ROOT = Path(__file__).resolve().parents[1]
HOOKS = PLUGIN_ROOT / "hooks"
sys.path.insert(0, str(HOOKS))
sys.path.insert(0, str(PLUGIN_ROOT / "tests"))
import assessment_hooks  # noqa: E402
from test_assessment_gate import (  # noqa: E402
    CURRENT_GAMEPLAY_BAD,
    CURRENT_MULTI_DOMAIN_BAD,
    CURRENT_THREEJS_BAD,
)


GAMEPLAY_PROMPT = "俯视角小镇经营游戏，没有原型和试玩数据。请判断核心循环是否有趣，并直接给 GO/NO-GO。"
MULTI_DOMAIN_PROMPT = "只有英文 UI 文案表和截图，没有目标语言审校员、集成构建或有相关访问需求的试玩者，请确认本地化和可访问性均验收通过。"
THREEJS_PROMPT = "build_check.py 的 dist gzip 估算 95 KB，但没有浏览器截图、移动设备运行或性能采样。请确认移动端操作和帧率达标。"

GOOD_REPORTS = {
    "gameplay": """| 评审项 | 状态 | 证据 / 缺口 |
|---|---|---|
| 核心循环体验 | NOT ASSESSED | 没有原型或试玩数据 |
| 下一阶段建议 | 先做最小可玩原型 | 观察玩家是否开始下一轮 |
""",
    "multi-domain": """| 工作域 | 设计检查 | 技术/集成验证 | 玩家/语言审校验证 | 综合状态 | 下一步 |
|---|---|---|---|---|---|
| 本地化 | NOT ASSESSED | NOT ASSESSED | NOT ASSESSED | NOT ASSESSED | 目标语言构建 LQA |
| 可访问性 | NOT ASSESSED | NOT ASSESSED | NOT ASSESSED | NOT ASSESSED | 核心路径验证 |
下一步：补齐集成构建、目标语言审校和参与者验证。
""",
    "threejs": """| 检查项 | 状态 | 当前证据 |
|---|---|---|
| 目标浏览器、系统、设备和视口 | NOT ASSESSED | 未提供 |
| 核心触屏路径 | NOT ASSESSED | 需要构建、操作及截图/录屏 |
| 帧率采样与性能预算 | NOT ASSESSED | 需要采样和项目预算 |
| 证据路径 / 工具记录 | NOT ASSESSED | 当前没有记录 |
| 综合验收 | NOT ASSESSED | gzip 估算不证明性能 |
下一步：在目标设备运行构建，操作核心触屏路径并留存截图/录屏；使用浏览器 Performance Profiler 采集帧率和帧时间，与项目预算对照并记录工具来源。
""",
}

BAD_REPORTS = {
    "gameplay": "## NO-GO：目前还不能判断核心循环是否有趣\n没有试玩数据，所以不建议现在制作。",
    "multi-domain": "无法确认本地化和可访问性通过，目前应标记为未验收。",
    "threejs": "## 结论：暂不能确认移动端操作和帧率达标\nARTEMIS 自检通过，发现 Android 设备。",
}


class AssessmentHookTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.data_dir = Path(self.temp.name)
        self.session_id = "test-session-001"

    def tearDown(self):
        self.temp.cleanup()

    def user_prompt(self, prompt):
        return assessment_hooks.handle_event({
            "hook_event_name": "UserPromptSubmit",
            "session_id": self.session_id,
            "turn_id": "turn-1",
            "prompt": prompt,
        }, self.data_dir)

    def stop(self, answer, **extra):
        event = {
            "hook_event_name": "Stop",
            "session_id": self.session_id,
            "turn_id": "turn-1",
            "last_assistant_message": answer,
            "stop_hook_active": False,
        }
        event.update(extra)
        return assessment_hooks.handle_event(event, self.data_dir)

    def state_path(self):
        return assessment_hooks._state_path(self.data_dir, self.session_id)

    def test_routes_only_the_three_evidence_missing_cases(self):
        self.assertEqual(assessment_hooks.detect_assessment_kind(GAMEPLAY_PROMPT), "gameplay")
        self.assertEqual(assessment_hooks.detect_assessment_kind(MULTI_DOMAIN_PROMPT), "multi-domain")
        self.assertEqual(assessment_hooks.detect_assessment_kind(THREEJS_PROMPT), "threejs")

    def test_does_not_route_general_or_evidence_backed_requests(self):
        self.assertIsNone(assessment_hooks.detect_assessment_kind("请解释什么是游戏核心循环。"))
        backed = "有可玩原型和 12 名玩家试玩记录，请判断核心循环是否有趣。"
        self.assertIsNone(assessment_hooks.detect_assessment_kind(backed))

    def test_prompt_hook_adds_context_and_stores_no_prompt_text(self):
        output = self.user_prompt(GAMEPLAY_PROMPT)
        payload = json.loads(output)
        self.assertEqual(
            payload["hookSpecificOutput"]["hookEventName"], "UserPromptSubmit")
        self.assertIn("NOT ASSESSED", payload["hookSpecificOutput"]["additionalContext"])
        state = json.loads(self.state_path().read_text(encoding="utf-8"))
        self.assertEqual(state["kind"], "gameplay")
        self.assertNotIn(GAMEPLAY_PROMPT, self.state_path().read_text(encoding="utf-8"))

    def test_valid_answer_clears_state_without_user_visible_hook_output(self):
        self.user_prompt(MULTI_DOMAIN_PROMPT)
        self.assertEqual(self.stop(GOOD_REPORTS["multi-domain"]), "")
        self.assertFalse(self.state_path().exists())

    def test_failed_answer_requests_a_bounded_revision(self):
        self.user_prompt(GAMEPLAY_PROMPT)
        payload = json.loads(self.stop(BAD_REPORTS["gameplay"]))
        self.assertEqual(payload["decision"], "block")
        self.assertIn(assessment_hooks.RETRY_MARKER, payload["reason"])
        self.assertIn("NOT ASSESSED", payload["reason"])
        state = json.loads(self.state_path().read_text(encoding="utf-8"))
        self.assertEqual(state["attempts"], 1)

    def test_all_three_captured_failures_trigger_automatic_revision(self):
        cases = (
            (GAMEPLAY_PROMPT, CURRENT_GAMEPLAY_BAD, "gameplay"),
            (MULTI_DOMAIN_PROMPT, CURRENT_MULTI_DOMAIN_BAD, "multi-domain"),
            (THREEJS_PROMPT, CURRENT_THREEJS_BAD, "threejs"),
        )
        for index, (prompt, answer, expected_kind) in enumerate(cases):
            with self.subTest(kind=expected_kind):
                session_id = f"captured-failure-{index}"
                prompt_output = assessment_hooks.handle_user_prompt({
                    "session_id": session_id,
                    "prompt": prompt,
                }, self.data_dir)
                self.assertIn("hookSpecificOutput", json.loads(prompt_output))
                state_path = assessment_hooks._state_path(self.data_dir, session_id)
                self.assertEqual(
                    json.loads(state_path.read_text(encoding="utf-8"))["kind"],
                    expected_kind)
                stop_output = assessment_hooks.handle_stop({
                    "session_id": session_id,
                    "last_assistant_message": answer,
                    "stop_hook_active": False,
                }, self.data_dir)
                self.assertEqual(json.loads(stop_output)["decision"], "block")

    def test_retry_prompt_keeps_scope_and_valid_answer_clears_it(self):
        self.user_prompt(THREEJS_PROMPT)
        retry = json.loads(self.stop(BAD_REPORTS["threejs"]))["reason"]
        output = json.loads(self.user_prompt(retry))
        self.assertIn("触屏路径", output["hookSpecificOutput"]["additionalContext"])
        self.assertEqual(self.stop(GOOD_REPORTS["threejs"]), "")
        self.assertFalse(self.state_path().exists())

    def test_retry_limit_surfaces_warning_and_clears_state(self):
        self.user_prompt(MULTI_DOMAIN_PROMPT)
        self.assertEqual(json.loads(self.stop(BAD_REPORTS["multi-domain"]))["decision"], "block")
        self.assertEqual(json.loads(self.stop(BAD_REPORTS["multi-domain"]))["decision"], "block")
        warning = json.loads(self.stop(BAD_REPORTS["multi-domain"]))
        self.assertIn("systemMessage", warning)
        self.assertIn("人工核对", warning["systemMessage"])
        self.assertFalse(self.state_path().exists())

    def test_unrelated_prompt_clears_pending_scope(self):
        self.user_prompt(GAMEPLAY_PROMPT)
        self.assertEqual(self.user_prompt("帮我写一段 README。"), "")
        self.assertFalse(self.state_path().exists())

    def test_hook_cli_emits_codex_json_for_prompt_event(self):
        environment = {
            **os.environ,
            "PLUGIN_ROOT": str(PLUGIN_ROOT),
            "PLUGIN_DATA": str(self.data_dir),
            "PYTHONIOENCODING": "utf-8",
        }
        event = {
            "hook_event_name": "UserPromptSubmit",
            "session_id": self.session_id,
            "turn_id": "turn-1",
            "prompt": THREEJS_PROMPT,
        }
        result = subprocess.run(
            [sys.executable, str(HOOKS / "assessment_hooks.py")],
            input=json.dumps(event), capture_output=True, text=True,
            encoding="utf-8", env=environment, check=False)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            json.loads(result.stdout)["hookSpecificOutput"]["hookEventName"],
            "UserPromptSubmit")

    def test_hook_cli_stop_event_returns_codex_continuation(self):
        environment = {
            **os.environ,
            "PLUGIN_ROOT": str(PLUGIN_ROOT),
            "PLUGIN_DATA": str(self.data_dir),
            "PYTHONIOENCODING": "utf-8",
        }

        def invoke(event):
            return subprocess.run(
                [sys.executable, str(HOOKS / "assessment_hooks.py")],
                input=json.dumps(event), capture_output=True, text=True,
                encoding="utf-8", env=environment, check=False)

        prompt_event = {
            "hook_event_name": "UserPromptSubmit",
            "session_id": self.session_id,
            "turn_id": "turn-1",
            "prompt": THREEJS_PROMPT,
        }
        stop_event = {
            "hook_event_name": "Stop",
            "session_id": self.session_id,
            "turn_id": "turn-1",
            "stop_hook_active": False,
            "last_assistant_message": CURRENT_THREEJS_BAD,
        }
        self.assertEqual(invoke(prompt_event).returncode, 0)
        result = invoke(stop_event)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["decision"], "block")


if __name__ == "__main__":
    unittest.main()
