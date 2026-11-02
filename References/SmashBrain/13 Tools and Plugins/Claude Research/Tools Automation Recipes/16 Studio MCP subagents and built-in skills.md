---
title: "Studio MCP subagents and built-in skills"
tags: [tools, studio, mcp, skills, subagents, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Studio MCP subagents and built-in skills

## Purpose
The official Studio MCP has two tools beyond the instance-level ones:
- `subagent`: delegates multi-step Studio investigations to a Roblox-side agent;
- `skill`: returns Roblox-authored playbooks.

This note says when they help, and how to brief them so their output can be checked.

## Mechanism
- **`subagent(subagent_type, task, description)`:** the schema's list has `explore` (search code, query game state through Luau, understand architecture). Its type field also mentions `screen_capture` and `unit_test`, and the docs page mentions `playtest`. A subagent returns one final text and can't be asked follow-up questions.
- **`skill(skill_name)`:** the available skills, from the schema, are:
  - `rbx-debug`: programmatic breakpoints and thread inspection;
  - `rbx-device-simulator-lua`: drive the Device Simulator with execute_luau plus screen_capture;
  - `rbx-docs-search`;
  - `rbx-perf-profiling`: MicroProfiler data through the LibMP Luau module;
  - `rbx-scene-analysis`;
  - `rbx-unit-test`: write and run Luau unit tests for ModuleScripts, explicitly not for playtests or visual checks;
  - `rbx-create-skill`.
- **`http_get`:** fetches only Roblox docs URLs ending in `.md` or `llms.txt`, plus the LibMP repo. It can search inside a page with `query`.

## When to use them
| Need | Use | Why |
| --- | --- | --- |
| "Where is combo state stored?" across 300 scripts | `subagent explore` | saves context; returns a summary with paths |
| A breakpoint in DuelClient158 to see a variable at hit time | `skill rbx-debug`, then follow it | the debugger APIs aren't otherwise documented in the vault |
| UI on phone versus desktop | `skill rbx-device-simulator-lua` | the official loop for device presets |
| A frame spike in an ultimate | `skill rbx-perf-profiling` | LibMP is the supported route |
| Unit tests for a pure module (combo math, damage tables) | `skill rbx-unit-test` | fits pure logic; not visuals |
| An API fact | `http_get` on the `.md` page | first-party, fresh |

## Briefing a subagent (template)
```text
Goal: find every place the G ultimate sets control-denial state.
Scope: scripts only; read-only; do not run require() on game modules; do not edit.
Return: a list of {script path, line, one-line summary}; anything uncertain marked "unverified".
Stop after: 25 findings or 10 minutes of work.
```
Then verify two or three of its findings yourself with `script_read` before acting. A summary from an agent isn't evidence.

## Applying it to SMASH
- **Skills come from the Studio build.** Their contents can change with a Studio update. Record the skill name and the date used in the receipt.
- **Device Simulator plus screen_capture** suits the owner's UI rules: readable text, safe areas, no AI look. The aesthetics still need the owner and the [E track checklists](../../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/INDEX.md).
- **`rbx-unit-test`** pairs with [42 Jest-Lua](42%20jest-roblox-cli%20and%20Jest-Lua%20backends.md) for pure modules.

## Failure checklist
- Letting a subagent edit. Brief it read-only.
- Accepting a summary without spot-checking it.
- Using `rbx-unit-test` to "test" a VFX.
- Asking `http_get` for a non-Roblox URL (rejected) or a page without `.md`.
- A briefing with no stop condition, which leads to long runs.

## Sources
- Schemas for `mcp__Roblox_Studio__subagent`, `skill` and `http_get`, read 2026-10-25: the skill names and descriptions and the URL allow-list.
- [Studio MCP docs](https://create.roblox.com/docs/studio/mcp): subagent types explore and playtest.
- [Assistant skills doc](https://create.roblox.com/docs/assistant/skills): downloaded, skimmed. Track C note 04 covers sharing skills with Claude Code.

## Evidence limits
None of these tools was called. The list of subagent types differs between the docs (explore, playtest) and the schema (explore; the type field also names screen_capture and unit_test). Check with a call.

## Next exercise
Call `skill rbx-debug` once in a read-only session and summarise the debugger API it describes into a vault note. Mark it as Roblox-provided guidance with the Studio version noted.

Related: [Track P index](INDEX.md) · [02 routes](02%20Three%20Studio%20MCP%20routes%20compared%20tool%20by%20tool.md) · [C04 Assistant skills](../Tools%20Plugins%20Integrations/04%20Roblox%20Assistant%20Skills%20shared%20with%20Claude%20Code.md) · [F subagent briefs](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/INDEX.md)
