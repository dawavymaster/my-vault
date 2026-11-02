---
title: "Verification-first prompting"
tags: [research, claude-campaign, track-f, prompting, verification, qa]
date: 2026-10-25
---
# Verification-first prompting

Related: [Track F index](INDEX.md) · [Eyes on the artifact](26%20Eyes%20on%20the%20artifact.md) · [Pre-ship visual acceptance checklist](30%20Pre-ship%20visual%20acceptance%20checklist.md) · [Visual regression baselines](35%20Visual%20regression%20baselines.md)

## Purpose

To design every task around a check Claude can run, so "looks done" is never the only signal.

## Mechanism

Claude Code's best-practice guide is blunt: Claude stops when the work looks done. Without a check it can run, the user becomes the verification loop, and every mistake waits for the user to notice. That is exactly what happened with the mirrored shield. The fix is a check that returns a readable pass or fail:
- a test suite or build exit code;
- a diff against a fixture;
- **a screenshot compared with the design or reference, with the differences listed and fixed.**

The guide's UI example: "implement this design, take a screenshot of the result, compare it to the original, list differences and fix them". Checks can be enforced at four strengths: in the prompt, as a session goal, as a deterministic hook, or by a fresh verification subagent. And Claude should show evidence (output, command, screenshot), not assert success.

## Application to SMASH

For each task type, decide the check before starting:

| Task | Check |
| --- | --- |
| Luau logic | assertion via `execute_luau` or `run_test`; Server & Clients run for replication |
| Skin or model | Play capture through the real dressing path, beside reference and approved example; asymmetric witness |
| UI | captures of each state at two sizes beside the Figma frame |
| Animation | exported clip at normal speed beside the reference at matched beats |
| VFX | target-camera clip, effects on and off |
| Map | player-height walk captures, route image |

"List the differences" is the important step. Write them down. If the list is empty on the first comparison, look again with zoom ([Vision limits and zoom](08%20Vision%20limits%20and%20zoom.md)).

When the check cannot run (the viewport is not rendering, the owner is playing), say so and stop at "unverified". Do not substitute a parser pass.

## Failure checklist

- [ ] I started work without deciding the check.
- [ ] My comparison produced no written difference list.
- [ ] I reported success with no evidence attached.
- [ ] A parser or QA script was presented as visual approval.

## Sources

- [official] Claude Code best practices, "Give Claude a way to verify its work", https://code.claude.com/docs/en/best-practices. Read in full.
- [official] Prompting best practices, "Provide verification tools" (multi-window workflows), https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices. Read.

## Evidence limits

Anthropic's guidance is general. The table is a SMASH adaptation. Hooks that enforce visual checks have not been built.

## Next exercise

Write a reusable Studio capture script (front, 3/4 left and right, side, gameplay distance, plus a 1-stud cube) and use it as the standard check for skin installs.
