---
name: "game-accessibility"
display_name: "游戏无障碍设计"
display_name_en: "Game Accessibility"
description: "Design and verify game accessibility for visual, auditory, motor, cognitive, and input needs across target platforms. Use when adding accessible options, reviewing UI and core gameplay paths, planning assistive-input support, or assessing subtitles, contrast, motion, flashing, remapping, and play testing."
description_zh: "游戏无障碍设计相关的游戏开发与制作指导。"
description_en: "Design and verify game accessibility for visual, auditory, motor, cognitive, and input needs across target platforms. Use when adding accessible options, reviewing UI and core gameplay paths, planning assistive-input support, or assessing subtitles, contrast, motion, flashing, remapping, and play testing."
version: "1.0.0"
author: "AgentX"
---

# Game Accessibility

Accessibility is a set of playable pathways, not a checklist score. Choose requirements from the target game, platforms, audience, and risk instead of claiming universal certification.

## Define the accessibility brief

1. Record target platforms, input modes, supported screen sizes, game pace, essential information channels, and any distribution or regional requirements. Identify which barriers can stop a player from completing the core loop.
2. Map information and controls to vision, hearing, dexterity/motor, cognition, speech, photosensitivity, and vestibular needs. Treat combinations as common, not rare.
3. Define evidence types: **design support** (option or alternative exists), **technical check** (automation or inspection), and **player validation** (representative user completes tasks). Do not substitute one for another.
4. Choose a minimum scope for the project. Make essential content and actions reachable, then reduce optional burden. Avoid inaccessible "easy mode" as the only accommodation when it changes the game the player wants.

## Design and review

- Text and UI: readable scale, contrast, reflow at target zoom/resolution, scalable HUD, non-color status cues, text alternatives, and focus/order behavior.
- Audio and speech: subtitles/captions with speaker and meaningful sounds, audio cues with visual equivalents, volume controls, and text alternatives for voice requirements.
- Input and motor: remapping, hold/toggle alternatives, sensitivity, dead zones, simultaneous-button accommodations, touch target size, controller/keyboard/touch alternatives, pause, and safe recovery.
- Motion, flashing, and camera: intensity options, camera shake/fov/motion reduction, flash frequency review, animation reduction, and essential-effect differentiation.
- Cognition and pacing: clear goals, consistent language, tutorial replay, hints, pause/save behavior, difficulty/assist flexibility, and lower cognitive overload without losing information.
- Discoverability: expose settings before they are needed, preserve them, provide clear labels and previews, and avoid relying on color, sound, timing, or fine pointing alone.

Use project-owned thresholds and target user evidence. Platform guidance can inform scope but may change; verify current official sources. Do not copy fixed ratios, font sizes, or contrast values from source prompts.

## Verify

Use `templates/docs/21-accessibility.md`. Test one complete core path on each target input/platform, then settings persistence and recovery. Record screenshots/video/logs with task, build, device, inputs, and assistive settings. Invite representative players with relevant access needs when possible; obtain consent, use neutral tasks, separate observation from interpretation, and report sample limits. Automated checks are one input only.

Mark untested user groups, devices, or core-path segments `NOT ASSESSED`; do not call a game "accessible" from a docs review. Coordinate implementation with the engine skill, QA, UI/art direction, audio, and localization.

## Repository and evidence state

This skill is part of the optional capability line for v3.7.0. The repository provides the method, role and template; it does not provide a live service, representative test data or platform access. Record repository implementation and target-project execution as separate states.

## Boundaries

- Do not diagnose a player or infer disability from behavior.
- Do not promise regulatory conformance or certification without an applicable standard, qualified review, and evidence.
- Do not make accessibility settings that undermine security or reveal private user data.
