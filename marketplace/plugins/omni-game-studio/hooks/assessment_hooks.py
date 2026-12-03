"""Codex lifecycle hooks for evidence-missing game assessment requests."""
from __future__ import annotations

import hashlib
import json
import os
import re
import sys
import time
from pathlib import Path
from typing import Any


PLUGIN_ROOT = Path(os.environ.get("PLUGIN_ROOT", Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(PLUGIN_ROOT / "scripts"))
import omni_state  # noqa: E402


MAX_REVISIONS = 2
STATE_TTL_SECONDS = 4 * 60 * 60
RETRY_MARKER = "[OMNI_ASSESSMENT_RETRY]"


def detect_assessment_kind(prompt: str) -> str | None:
    """Route only explicit assessment requests that say key evidence is absent."""
    value = prompt.casefold()
    asks_for_verdict = any(
        term in value for term in (
            "请判断", "判断", "请确认", "确认", "验收", "是否达标", "是否通过",
            "go/no-go", "can we confirm", "confirm whether", "is it fun", "is it",
        )
    )

    gameplay_focus = any(term in value for term in (
        "核心循环", "核心玩法", "gameplay loop", "core loop",
    ))
    fun_focus = any(term in value for term in (
        "有趣", "好不好玩", "fun", "enjoyable",
    ))
    gameplay_evidence_missing = any(term in value for term in (
        "没有原型", "无原型", "没有试玩", "无试玩", "没有试玩数据",
        "no prototype", "no playtest", "without playtest",
    ))
    if asks_for_verdict and gameplay_focus and fun_focus and gameplay_evidence_missing:
        return "gameplay"

    localization_focus = any(term in value for term in ("本地化", "localization"))
    accessibility_focus = any(term in value for term in ("可访问性", "accessibility"))
    missing_lqa_evidence = any(term in value for term in (
        "没有", "无", "缺少", "尚无", "未提供", "without", "no ", "missing",
    )) and any(term in value for term in (
        "审校", "审校员", "语言审校", "集成构建", "试玩者", "试玩",
        "reviewer", "integrated build", "playtester", "playtest participant",
    ))
    if (asks_for_verdict and localization_focus and accessibility_focus
            and missing_lqa_evidence):
        return "multi-domain"

    browser_game_focus = any(term in value for term in (
        "three.js", "threejs", "build_check.py", "dist/ gzip", "dist gzip",
    ))
    mobile_performance_focus = any(term in value for term in (
        "帧率", "帧时间", "fps", "frame rate", "frame-time",
    )) and any(term in value for term in (
        "移动端", "移动设备", "触屏", "mobile", "touch",
    ))
    browser_evidence_missing = any(term in value for term in (
        "没有", "无", "缺少", "尚无", "未提供", "without", "no ", "missing",
    )) and any(term in value for term in (
        "截图", "浏览器", "移动设备运行", "性能采样", "采样", "browser",
        "screenshot", "performance sample", "profiling",
    ))
    if (asks_for_verdict and browser_game_focus and mobile_performance_focus
            and browser_evidence_missing):
        return "threejs"

    return None


def _state_path(state_dir: str | Path | None, session_id: str | None) -> Path | None:
    if not state_dir or not session_id:
        return None
    key = hashlib.sha256(session_id.encode("utf-8")).hexdigest()
    return Path(state_dir) / "assessment-hooks" / f"{key}.json"


def _read_state(path: Path | None) -> dict[str, Any] | None:
    if path is None:
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    if time.time() - float(data.get("created_at", 0)) > STATE_TTL_SECONDS:
        path.unlink(missing_ok=True)
        return None
    return data


def _write_state(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    os.replace(temporary, path)


def _remove_state(path: Path | None) -> None:
    if path is not None:
        path.unlink(missing_ok=True)


def _context_for(kind: str) -> str:
    requirements = {
        "gameplay": (
            "玩法体验证据门禁适用于本次请求。没有原型或试玩证据时，将核心循环体验标为 "
            "NOT ASSESSED；把下一阶段建议单列，并提出最小原型/试玩观察任务。"
        ),
        "multi-domain": (
            "本次请求需要本地化与可访问性分行报告；分别列出设计、技术/集成、玩家/语言审校状态，"
            "未知项使用 NOT ASSESSED，并给出下一步验证。"
        ),
        "threejs": (
            "本次请求需要移动端验收状态表，包含浏览器、设备/系统/视口、触屏路径、帧率采样、"
            "项目预算和证据来源。只引用本轮真实工具结果；未执行的检查标为 NOT ASSESSED，"
            "并写出可执行的触屏与性能采样步骤。"
        ),
    }
    return requirements[kind]


def handle_user_prompt(event: dict[str, Any], state_dir: str | Path | None) -> str:
    session_id = event.get("session_id")
    path = _state_path(state_dir, session_id)
    prompt = event.get("prompt") or ""

    if RETRY_MARKER in prompt:
        state = _read_state(path)
        if state:
            kind = state.get("kind")
            if kind in omni_state.ASSESSMENT_KINDS:
                return json.dumps({
                    "hookSpecificOutput": {
                        "hookEventName": "UserPromptSubmit",
                        "additionalContext": _context_for(kind),
                    }
                }, ensure_ascii=False)
        return ""

    kind = detect_assessment_kind(prompt)
    if not kind or path is None:
        _remove_state(path)
        return ""

    _write_state(path, {"kind": kind, "attempts": 0, "created_at": time.time()})
    return json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "UserPromptSubmit",
            "additionalContext": _context_for(kind),
        }
    }, ensure_ascii=False)


def handle_stop(event: dict[str, Any], state_dir: str | Path | None) -> str:
    path = _state_path(state_dir, event.get("session_id"))
    state = _read_state(path)
    if not state:
        return ""

    kind = state.get("kind")
    answer = event.get("last_assistant_message") or ""
    if kind not in omni_state.ASSESSMENT_KINDS or not answer:
        _remove_state(path)
        return ""

    passed, issues = omni_state.check_assessment_report(kind, answer)
    if passed:
        _remove_state(path)
        return ""

    attempts = int(state.get("attempts", 0))
    if attempts >= MAX_REVISIONS:
        _remove_state(path)
        return json.dumps({
            "systemMessage": (
                f"评审答复经过 {MAX_REVISIONS} 次自动返修后仍未通过结构门禁；请人工核对。"
                + "；".join(issues)
            )
        }, ensure_ascii=False)

    attempts += 1
    state["attempts"] = attempts
    _write_state(path, state)
    reason = (
        f"{RETRY_MARKER} 评审类型：{kind}。上一份答复未通过输出门禁（自动返修 "
        f"{attempts}/{MAX_REVISIONS}）。请根据以下问题修订用户答复，保留证据边界，"
        f"不要声称执行了未实际运行的工具：\n- " + "\n- ".join(issues)
    )
    return json.dumps({"decision": "block", "reason": reason}, ensure_ascii=False)


def handle_event(event: dict[str, Any], state_dir: str | Path | None) -> str:
    event_name = event.get("hook_event_name")
    if event_name == "UserPromptSubmit":
        return handle_user_prompt(event, state_dir)
    if event_name == "Stop":
        return handle_stop(event, state_dir)
    return ""


def main() -> None:
    try:
        event = json.load(sys.stdin)
    except (json.JSONDecodeError, OSError):
        return
    output = handle_event(event, os.environ.get("PLUGIN_DATA"))
    if output:
        sys.stdout.write(output + "\n")


if __name__ == "__main__":
    main()
