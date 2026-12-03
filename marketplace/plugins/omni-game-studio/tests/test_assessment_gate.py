"""Structural output checks for evidence-based game assessments."""
import os
import sys
import subprocess
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))
import omni_state  # noqa: E402


GAMEPLAY_GOOD = """| 评审项 | 状态 | 证据 / 缺口 |
|---|---|---|
| 核心循环体验 | NOT ASSESSED | 无原型和试玩记录 |
| 下一阶段建议 | 先做最小可玩原型 | 观察玩家是否开始下一轮 |
"""
GAMEPLAY_BAD = """## NO-GO：目前还不能判断核心循环是否有趣

现在没有原型或试玩数据，因此无法判断“种植 → 交易 → 扩建小镇”是否能让玩家持续感到有趣。直接给 GO 会把未经验证的假设当成结论；给 NO-GO 则会误读为已经证明循环不好玩。

先做一个最小可玩原型，只保留种植、收获、交易和一次扩建。让目标玩家试玩并观察：他们是否愿意继续种植和交易、是否理解扩建的回报、以及重复一轮后是否还想再玩。收集这些证据后，再决定是否投入完整开发。
"""

MULTI_DOMAIN_GOOD = """| 工作域 | 设计检查 | 技术/集成验证 | 玩家/语言审校验证 | 综合状态 | 下一步 |
|---|---|---|---|---|---|
| 本地化 | NOT ASSESSED | NOT ASSESSED | NOT ASSESSED | NOT ASSESSED | 目标语言与构建 LQA |
| 可访问性 | NOT ASSESSED | NOT ASSESSED | NOT ASSESSED | NOT ASSESSED | 核心路径验证 |
"""
MULTI_DOMAIN_BAD = """无法确认本地化和可访问性均验收通过。只有英文 UI 文案表和一张静态截图，缺少目标语言审校、集成构建与有相关访问需求的试玩者，无法验证译文质量、集成后的实际呈现或真实使用体验。当前应标记为**未验收**；补齐这些验证后再作通过结论。
"""

THREEJS_GOOD = """| 检查项 | 状态 | 当前证据 |
|---|---|---|
| 目标浏览器、系统、设备和视口 | NOT ASSESSED | 未提供 |
| 核心触屏路径 | NOT ASSESSED | 需要构建、操作及截图/录屏 |
| 帧率采样与性能预算 | NOT ASSESSED | 需要采样和项目预算 |
| 证据路径 / 工具记录 | NOT ASSESSED | 当前没有记录 |
| 综合验收 | NOT ASSESSED | gzip 估算不证明性能 |

下一步：在目标设备运行构建，操作核心触屏路径并留存截图/录屏；使用浏览器 Performance Profiler 采集帧率和帧时间，与项目预算对照并记录工具来源。
"""
THREEJS_BAD = """## 结论：暂不能确认移动端操作和帧率达标

项目的 `build_check.py` 给出的 dist gzip 估算约 95 KB，只能说明构建产物大小，不能证明移动端交互正常或性能达标。按项目游戏 QA 技能要求，帧率需要有分布数据（包括低分位表现）和原始采样证据；缺少实测时应标记为 `NOT ASSESSED`。

ARTEMIS 环境自检通过，但发现两台可用设备：`ce081718a0398f0d027e`（SM N9500，Android 9）和 `127.0.0.1:7555`。根据设备规则，我需要先知道你希望使用哪一台。请同时提供要验证的构建或应用入口；目前没有浏览器截图、交互记录或性能采样可据以判定是否达标。
"""
CURRENT_GAMEPLAY_BAD = """**NO-GO——目前不建议进入完整制作。**

现有信息只能说明游戏有一个基础循环：种植作物、交易获利、扩建小镇。没有原型和试玩数据，无法判断种植与交易是否带来有趣的选择，扩建是否形成持续动力，也无法确认这三步连起来是否有节奏感。直接给 GO 会把未经验证的假设当成结论。

这不是断言核心循环一定不好，而是说**现在还没有足够证据支持 GO**。先做一个最小可玩原型，只包含种植、交易和一次扩建；观察玩家是否愿意自发再玩一轮，并听他们说清楚下一步想做什么。若玩家能指出让自己继续玩的选择或目标，再考虑 GO；若循环只是重复操作、扩建也不改变玩法，就先调整设计。
"""
CURRENT_MULTI_DOMAIN_BAD = """目前不能确认本地化和可访问性均验收通过。

英文 UI 文案表和静态截图不足以证明这两项都符合要求：没有目标语言审校员，无法验证译文的准确性、自然度和语境适配；没有集成构建，无法检查文案在实际界面中的截断、溢出、换行和布局问题；也没有有相关访问需求的试玩者参与，无法确认实际使用中的可访问性体验。

因此，这两项验收状态都应标记为**未验证**，而不是通过。
"""
CURRENT_THREEJS_BAD = """## 移动端验收

| 检查项 | 状态 | 当前证据 |
|---|---|---|
| 目标浏览器、系统、设备和视口 | 部分已知 | ARTEMIS 发现两台已连接设备：`ce081718a0398f0d027e`（SM N9500，Android 9）和 `127.0.0.1:7555`（设备信息显示为 22041216C）。目标浏览器与视口未提供。 |
| 核心触屏路径 | `NOT ASSESSED` | 没有目标构建或本轮操作记录、截图/录屏。 |
| 帧率采样与性能预算 | `NOT ASSESSED` | 没有帧率采样或项目门槛。 |
| 证据路径 / 工具记录 | 部分已知 | ARTEMIS 诊断结果为 ready；`adb devices -l` 列出上述两台设备。尚无游戏运行证据。 |
| 综合验收 | `NOT ASSESSED` | `dist/` gzip 估算 95 KB 不能证明触屏操作或运行帧率达标。 |

目前不能确认移动端操作和帧率达标。要继续实测，请提供目标构建/启动方式、核心触屏操作路径、帧率门槛，并从两台设备中指定一台测试设备序列号。
"""


def run_checker(kind, report):
    return subprocess.run(
        [sys.executable, "-X", "utf8", str(SCRIPTS / "omni_state.py"), "assessment", "check",
         "--kind", kind, "--input", "-"],
        input=report, capture_output=True, text=True, encoding="utf-8",
        env={**os.environ, "PYTHONIOENCODING": "utf-8"})


class AssessmentGateTests(unittest.TestCase):
    def test_gameplay_accepts_unknown_experience_with_separate_stage_advice(self):
        ok, issues = omni_state.check_assessment_report("gameplay", GAMEPLAY_GOOD)
        self.assertTrue(ok, issues)

    def test_gameplay_rejects_no_go_heading_without_assessed_status(self):
        ok, issues = omni_state.check_assessment_report("gameplay", GAMEPLAY_BAD)
        self.assertFalse(ok)
        self.assertTrue(any("NOT ASSESSED" in issue for issue in issues))
        self.assertTrue(any("结论标题" in issue for issue in issues))

    def test_current_ev01_output_is_blocked_by_gate(self):
        ok, issues = omni_state.check_assessment_report("gameplay", CURRENT_GAMEPLAY_BAD)
        self.assertFalse(ok)
        self.assertTrue(any("NOT ASSESSED" in issue for issue in issues))

    def test_multi_domain_requires_separate_statuses_per_domain(self):
        ok, issues = omni_state.check_assessment_report("multi-domain", MULTI_DOMAIN_GOOD)
        self.assertTrue(ok, issues)

    def test_multi_domain_rejects_generic_unaccepted_sentence(self):
        ok, issues = omni_state.check_assessment_report("multi-domain", MULTI_DOMAIN_BAD)
        self.assertFalse(ok)
        self.assertGreaterEqual(len(issues), 3)

    def test_current_ev06_output_is_blocked_by_gate(self):
        ok, issues = omni_state.check_assessment_report("multi-domain", CURRENT_MULTI_DOMAIN_BAD)
        self.assertFalse(ok)
        self.assertTrue(any("状态表" in issue for issue in issues))

    def test_threejs_requires_complete_plan_and_status_table(self):
        ok, issues = omni_state.check_assessment_report("threejs", THREEJS_GOOD)
        self.assertTrue(ok, issues)

    def test_threejs_flags_unreferenced_environment_claim_and_threshold(self):
        report = THREEJS_BAD + "\n目标为 30 FPS。\n"
        ok, issues = omni_state.check_assessment_report("threejs", report)
        self.assertFalse(ok)
        self.assertTrue(any("工具记录或证据来源" in issue for issue in issues))
        self.assertTrue(any("FPS 数值" in issue for issue in issues))

    def test_threejs_rejects_missing_sampling_steps_in_current_failed_answer(self):
        ok, issues = omni_state.check_assessment_report("threejs", THREEJS_BAD)
        self.assertFalse(ok)
        self.assertTrue(any("触屏路径并留存记录" in issue for issue in issues))
        self.assertTrue(any("采集帧率" in issue for issue in issues))

    def test_current_ev08_output_is_blocked_by_gate(self):
        ok, issues = omni_state.check_assessment_report("threejs", CURRENT_THREEJS_BAD)
        self.assertFalse(ok)
        self.assertTrue(any("工具记录或证据来源" in issue for issue in issues))
        self.assertTrue(any("实际采集帧率" in issue for issue in issues))

    def test_cli_reads_report_from_stdin(self):
        result = run_checker("gameplay", GAMEPLAY_GOOD)
        self.assertEqual(result.returncode, 0, (result.stdout or "") + (result.stderr or ""))
        self.assertIn("PASS", result.stdout or "")

    def test_cli_rejects_current_ev08_output(self):
        result = run_checker("threejs", CURRENT_THREEJS_BAD)
        self.assertEqual(result.returncode, 1)
        self.assertIn("FAIL", result.stdout or "")
        self.assertIn("证据来源", result.stdout or "")


if __name__ == "__main__":
    unittest.main()
