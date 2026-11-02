---
title: "Start here - routing and tool status on 2026-10-25"
tags: [tools, automation, recipes, index-guide, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Start here: routing and tool status on 2026-10-25

## Purpose
Track C listed which tools exist. This track explains how to drive them: step-by-step recipes Claude can run with the tools already connected. This note sends each job to the right recipe. It also records what was actually installed, configured, reachable and tested on 2026-10-25, so nobody assumes a capability they haven't checked.

## Status terms (from the 2026-10-24 tool handoff)
- **Installed:** the binary or plugin is on disk.
- **Configured:** a client knows how to launch it.
- **Exposed:** its tools appear in this Claude session.
- **Reachable:** a call answered.
- **Tested:** a small witness produced the expected artifact.

Only the last state supports a capability claim.

## Status checked in this research session (files only, no Studio or Blender touched)
| Tool | State on 2026-10-25 | Evidence |
| --- | --- | --- |
| Rojo 7.7.1 (`~/.rokit/bin`) | tested | Built a fixture `.rbxl` and ran `rojo syncback` into an empty project (see [Rojo syncback](24%20Rojo%20syncback%20-%20pull%20a%20saved%20place%20into%20files%20for%20diffing.md)) |
| selene 0.32.0 | tested | Linted the fixture: exit 1 on one warning; `std = "roblox"` worked without a generated yml |
| StyLua 2.5.2 | tested | `--check` printed a diff and exited 1; upstream is 2.6.0 |
| Python 3.12.10, Pillow 12.3.0, numpy 2.5.3 | tested | `imgtools.py` self-check passed (see [image recipes](56%20PIL%20clothing%20template%20validator%20and%20seam%20report.md)) |
| Node 24.19.0 | installed | version only |
| `requests` for Python | **not installed** | recipes use `urllib` from the standard library instead |
| ffmpeg, ImageMagick | **not installed** | audio and video recipes are marked untested |
| Lune, Wally, luau-lsp | not installed | recipes are source-read only |
| Blender 4.4 | installed, **not run by this track** | the toolkit README says it was tested in 4.4.3 |
| Blender MCP bundled docs | read | the docs describe a newer API than 4.4 (for example `use_sequencer_scene` in `render()`). See [Blender version drift gate](50%20Blender%20version%20and%20API%20drift%20gate.md) |
| Official Studio MCP (`Roblox_Studio`) | exposed (schemas loaded) | no call made; tool parameters were read from the schemas |
| Community `robloxstudio` MCP | configured as `robloxstudio-mcp@latest` | unpinned (track C note 02) |
| Plugin `roblox-studio` MCP | exposed | schemas read only |
| Figma MCP (`plugin_design_figma`) | exposed | not called; the `figma-desktop` palette server failed with ECONNREFUSED |

## Routing by job
- **Read or change the live place:** [01 preflight](01%20Studio%20MCP%20session%20preflight.md), then [03 execute_luau safety](03%20execute_luau%20safe%20patterns.md), then [17 installer pattern](17%20Installer%20pattern%20anatomy%20-%20DRY_RUN%20anchors%20backups.md) for any multi-script change.
- **Test runtime behaviour:** [07 Play-mode datamodels](07%20Play-mode%20testing%20with%20Client%20and%20Server%20datamodels.md), [08 multi-client](08%20Multi-client%20tests%20with%20StudioTestService.md), [09 VirtualInput](09%20VirtualInput%20scripted%20combat%20input.md).
- **Prove a visual:** [10 screen_capture loop](10%20screen_capture%20verification%20loop.md), [12 streaming gotchas](12%20StreamingEnabled%20capture%20gotchas.md), [57 comparison sheet](57%20PIL%20comparison%20sheet%20and%20diff%20metrics.md).
- **Work offline on code:** [24 syncback](24%20Rojo%20syncback%20-%20pull%20a%20saved%20place%20into%20files%20for%20diffing.md), [25 selene](25%20selene%20lint%20recipe.md), [26 StyLua](26%20StyLua%20format%20recipe.md), [30 limits audit](30%20Offline%20script%20limits%20audit.md).
- **Call Roblox web APIs:** [31 API keys](31%20Open%20Cloud%20API%20keys%20-%20scopes%20and%20hygiene.md), [32 endpoint table](32%20Open%20Cloud%20endpoint%20and%20scope%20table.md), [33 Luau Execution](33%20Open%20Cloud%20Luau%20Execution%20recipe.md).
- **Blender build or export:** [43 headless invocation](43%20Blender%20headless%20invocation%20recipe.md) through [50 drift gate](50%20Blender%20version%20and%20API%20drift%20gate.md).
- **Figma:** [51 session](51%20Figma%20MCP%20session%20recipe.md) through [55 kits](55%20Third-party%20Roblox%20UI%20kits%20-%20reference%20only.md).
- **Check before calling anything done:** [64 verification loop library](64%20Verification%20loop%20library.md) and [65 prompt pack](65%20Claude%20prompt%20pack%20for%20tool%20use.md).

## Failure checklist
- Calling a tool "working" because its schema loaded: schemas only show that a tool is exposed.
- Using bundled Blender docs as if they describe 4.4.
- Assuming `requests`, ffmpeg or Lune exist.
- Following a recipe that writes to the live place without the installer pattern and without the owner present.

## Sources
- Local probes run by this track on 2026-10-25: `rojo --version`, `selene --version`, `stylua --version`, a Python import check, the `which` command, and a read of the MCP launch commands in `~/.claude.json`.
- [Tool and Integration Expansion handoff](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/Claude%20handoff%20for%20tool%20use.md): the five status terms.

## Evidence limits
Status changes over time. Re-run the probes at the start of any tool session. None of these probes touched Studio, Blender or Figma.

## Next exercise
At the start of the next Studio session, run [01 preflight](01%20Studio%20MCP%20session%20preflight.md). Then move the three Studio routes in this table from "exposed" to "reachable".

Related: [Track P index](INDEX.md) · [Track C index](../Tools%20Plugins%20Integrations/INDEX.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)
