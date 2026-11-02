---
title: "Kdenlive for trailer assembly and render handoff"
tags: [tool-research, art-pipeline, candidate]
date: 2026-10-24
evidence: source-reviewed-proposed-workflow
implementation_tested: false
---

# Kdenlive for trailer assembly and render handoff

Related: [Art animation and media index](INDEX.md) · [REAPER and ReaScript for cue-based sound production](19%20REAPER%20and%20ReaScript%20for%20cue-based%20sound%20production.md) · [OBS native WebSocket for repeatable capture](20%20OBS%20native%20WebSocket%20for%20repeatable%20capture.md) · [FFmpeg and ffprobe as the media evidence layer](21%20FFmpeg%20and%20ffprobe%20as%20the%20media%20evidence%20layer.md)

| Decision field | Evidence |
| --- | --- |
| Tool type | Native nonlinear editor with generated render scripts |
| Version | Official KDE release 26.08.2dated 2026-10-08 |
| Blender 4.4.3 | Independent Windows app; consumes Blender/game footage |
| License | GPL 3-only per KDE application page |
| Cost | Free application |
| Maintenance | Current 26.08manual and recent stable release inspected |
| Recommendation | Shortlist if no suitable editor already present |

Kdenlive provides nonlinear editing, proxy workflows and a documented Generate Script render option. Its proxy documentation says reduced editing media is replaced by originals for final rendering. That helps a large reference library remain usable without pretending low-resolution preview images are the delivery master.

Use it for assembling directed cutscene reviews and trailers after animation shots are understandable on their own. Build a sequence with an explicit promise, progression and payoff. Do not use constant speed ramps, flashes and rapid cuts to conceal weak contacts. Keep the game footage honest about what the player will actually experience, and distinguish cinematic shots from ordinary gameplay when they communicate different behavior.

Adoption plan: inspect any existing editor first. If Kdenlive is selected later, use the official Windows release and a dedicated project folder with source media references. Set project frame rate and delivery dimensions before editing. Preserve the generated render script as a tool-produced artifact rather than inventing undocumented command-line flags. External MLT automation needs its own version-specific verification.

Acceptance experiment: assemble a twenty-second trailer witness from existing authorized clips: establishment, character promise, one clear action and a readable ending. Enable proxies, close and reopen the project, then render the selected zone from original media. Check missing-media warnings, cut positions, audio sync, title readability and final frame duration. Reopen the delivered file independently and inspect it at normal speed.

The pass condition is a coherent edit and a reproducible render, not a folder full of transitions. Claude should keep a shot list linking every edit decision to the intended viewer response. Figma may supply the flat title artwork while Eclipse remains the shot-authoring tool. No editor was installed, timeline assembled or render script executed in this research pass.

## Primary evidence

- [KDE Kdenlive application page](https://apps.kde.org/kdenlive/)
- [Kdenlive proxy settings](https://docs.kdenlive.org/en/project_and_asset_management/project_settings/proxy_settings.html)
- [Kdenlive rendering](https://docs.kdenlive.org/en/exporting/render.html)
