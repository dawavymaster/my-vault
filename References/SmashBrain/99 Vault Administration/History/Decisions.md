---
title: Decisions
tags: [history, decisions]
date: 2026-10-10
---
# Decisions

| Decision | Why |
|---|---|
| Edit the place live in Studio through the MCP; never save or publish for the owner | The place file is the source of truth; the owner presses Ctrl+S and Publish himself. |
| No Rojo sync | Scripts exist only in Studio; a Rojo connect could wipe them. |
| Back up before every script edit (`UltimateBackups/<Name>_preNNN`) | Any change can be rolled back; the Gotham revert on 2026-10-09 relied on it. |
| Effects built from 3D geometry and Blender meshes, not picture sprites | Owner rejected the PNG Napalm Vomit and flat effects; wants Injustice-level quality. |
| Blender for models, Figma for flat art (PIL fallback) | Owner asked for both; Figma gives clean labels, logos and ads; Blender gives real depth. |
| Headless Blender for helper agents, never the live Blender MCP | Several agents can build at once without fighting over one window. |
| Parallel helper agents, each in its own folder, graded by a reviewer | Big jobs (Metropolis, Hall, cutscenes) finish faster; reviewers catch weak work. |
| Apply Blender true sizes (truth.json) after every import | Studio's importer scales 100x and turns models 180°; skipping it made the monorail 7.6x too big. |
| Real DC branding allowed | Owner never asked for "no real brands"; mention moderation risk once at most. |
| Strict text rules for every texture | A "STARLABS.MET" ad was flagged as an off-site link and gave the account a ToS warning. |
| Re-upload textures and meshes stuck in "pending review" | Pending assets draw black or vanish after the warning; fresh uploads went through. |
| Gotham detail as uploaded meshes, always full detail | Runtime-built meshes hit Roblox's mesh memory cap and dropped window frames. |
| When the owner says revert, go back to "before today", then change only what was asked | Owner's explicit instruction on 2026-10-09 after the Gotham loader broke lighting and floors. |
| Pre-place every map 6,000 studs apart | Owner wanted no load wait between matches. |
| Gotham lighting re-applied continuously and whenever the player is inside Gotham | Server lighting updates and the Test Arena were overwriting the dark look. |
| Keep the Crossroads internal name for the Metropolis map | Matchmaking, cutscenes and AI look the map up by that name. |
| Test ultimates with the QAUlt188 harness in Edit mode | The MCP cannot reach play sessions; the harness still catches crashes. |
| Never `require` game modules from MCP `execute_luau` | They yield on the game clock; the call times out and retries, duplicating clones. |

Related: [Owner feedback log](Owner%20feedback%20log.md), [Rules for Claude](../Rules/INDEX.md), [Figma textures and moderation](../../11%20UI%20and%20UX/Production%20Guides/Figma%20textures%20and%20moderation.md), [History](INDEX.md)
