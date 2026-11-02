---
title: "Top 15 integration candidates"
tags: [tools, research, campaign-2026-10-25, ranking, plan]
date: 2026-10-25
---

# Top 15 integration candidates

Related: [Track C index](INDEX.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior adoption plan](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/Priority%20and%20adoption%20plan.md)

This ranking is an original project prioritization. It extends the 2026-10-24 plan and does not replace it.

**How candidates were ranked:**
- risk removed per unit of effort;
- fit with current problems (animation twitch, VFX cleanup, loading speed, testing gap);
- whether owner money or accounts are needed.

**What this ranking authorizes:** nothing gets installed. Each step below needs the owner's approval, and each tool must pass its destination witness before adoption.

| Rank | Candidate | Action | Install cost | Why now |
| --- | --- | --- | --- | --- |
| 1 | [robloxstudio-mcp is unpinned on an archived package - pin or move to the Chrrxs fork](02%20robloxstudio-mcp%20is%20unpinned%20on%20an%20archived%20package%20-%20pin%20or%20move%20to%20the%20Chrrxs%20fork.md) | Pin the community Studio MCP or move to the maintained fork | Config edit (owner approves) | Removes an unpinned `@latest` on an archived npm package that has full Studio write access |
| 2 | [Plugin trust - paid clones and fake anti-backdoor scanners](26%20Plugin%20trust%20-%20paid%20clones%20and%20fake%20anti-backdoor%20scanners.md) | Plugin allowlist and post-install backdoor grep | Policy, no install | Paid clones and fake scanners were found live in the store on 2026-10-25 |
| 3 | [Roblox built-in Studio MCP as the single primary Studio route](01%20Roblox%20built-in%20Studio%20MCP%20as%20the%20single%20primary%20Studio%20route.md) | Route Studio work through the built-in Studio MCP | Already connected | Maintained by Roblox; enables multi-place `studio_id` safety and playtest evidence |
| 4 | [Open Cloud Luau Execution as the CI test runner](05%20Open%20Cloud%20Luau%20Execution%20as%20the%20CI%20test%20runner.md) | Open Cloud Luau Execution for headless tests | Owner creates a test universe and a scoped key | Stable API; first headless, Roblox-native test route |
| 5 | [Jest-Lua and jest-roblox replace archived TestEZ](41%20Jest-Lua%20and%20jest-roblox%20replace%20archived%20TestEZ.md) | Jest-Lua specs in a disposable test place | Vendored ModuleScripts | Replaces archived TestEZ; encodes the G-only control and grab-limit rules as tests |
| 6 | [Blender MCP pinning, telemetry and the official Blender Lab server](03%20Blender%20MCP%20pinning,%20telemetry%20and%20the%20official%20Blender%20Lab%20server.md) | Repair, pin and de-telemetry the Blender MCP; pilot Blender Lab later | Config edit; Blender 5.1 is a separate install | Blender's status probe failed in the prior audit; telemetry is on by default |
| 7 | [Roblox native animation stack 2025-2026 - Clip Editor Curve Editor Graphs](18%20Roblox%20native%20animation%20stack%202025-2026%20-%20Clip%20Editor%20Curve%20Editor%20Graphs.md) | Native Clip Editor as a neutral playback witness | Built in | Its preview now matches in-game playback, which helps diagnose twitches without touching sources |
| 8 | [Roblox profiling and performance analytics additions 2026](27%20Roblox%20profiling%20and%20performance%20analytics%20additions%202026.md) | 2026 profiling and CPU-by-category analytics | Built in | Gives a baseline from real devices before optimizing |
| 9 | [Roblox analytics 2026 - custom events Experiments and custom dashboards](46%20Roblox%20analytics%202026%20-%20custom%20events%20Experiments%20and%20custom%20dashboards.md) | Native custom events, Experiments and dashboards | Built in, test experience first | No third-party SDK; 100-name budget plan included |
| 10 | [Cleanup and signals - Trove Janitor GoodSignal](30%20Cleanup%20and%20signals%20-%20Trove%20Janitor%20GoodSignal.md) | Trove for ability and VFX lifecycle cleanup | One vendored module | Forge Finished-without-Clear makes cleanup ownership explicit |
| 11 | [Cmdr and Iris - debug console and immediate-mode debug UI](33%20Cmdr%20and%20Iris%20-%20debug%20console%20and%20immediate-mode%20debug%20UI.md) | Iris Studio-only combat tuning panel | One vendored module | Turns feel feedback into recorded numbers |
| 12 | [Cascadeur - physics-assisted keyframing with a Roblox export](42%20Cascadeur%20-%20physics-assisted%20keyframing%20with%20a%20Roblox%20export.md) | Cascadeur R6 physics plausibility check | Free tier for evaluation (owner installs) | Has a documented Roblox export and ships R6 rigs |
| 13 | [Open and free SFX sources - ChipTone jsfxr Freesound Sonniss Stable Audio Open](13%20Open%20and%20free%20SFX%20sources%20-%20ChipTone%20jsfxr%20Freesound%20Sonniss%20Stable%20Audio%20Open.md) | Licensed free SFX sources and a licence ledger | No install (web tools) | CC0 and Sonniss sources with clear terms; meets Roblox audio rules (note 14) |
| 14 | [Toolchain version refresh - Lune StyLua selene luau-lsp Rokit](40%20Toolchain%20version%20refresh%20-%20Lune%20StyLua%20selene%20luau-lsp%20Rokit.md) | Pin and refresh StyLua 2.6.0 and add Lune 0.11 | Rokit (owner approves) | Matches CI and local tool versions; Lune drives the CI runner |
| 15 | [stravant building suite - ResizeAlign GapFill Model Reflect Redupe](21%20stravant%20building%20suite%20-%20ResizeAlign%20GapFill%20Model%20Reflect%20Redupe.md) | Owner-side building plugins: stravant suite, Archimedes, Brushtool, AutoScale | Owner installs exact asset ids | Free, maintained, low risk; speeds up map and UI touch-ups (notes 22, 23) |

## Install and pilot plan

**Phase 0: configuration hygiene.** About 15 minutes. Owner approves each config edit.
1. Pin `robloxstudio-mcp@2.6.0` in `~/.claude.json`, which removes `@latest` ([robloxstudio-mcp is unpinned on an archived package - pin or move to the Chrrxs fork](02%20robloxstudio-mcp%20is%20unpinned%20on%20an%20archived%20package%20-%20pin%20or%20move%20to%20the%20Chrrxs%20fork.md)).
2. Pin `blender-mcp` to an exact version and set `DISABLE_TELEMETRY=true` ([Blender MCP pinning, telemetry and the official Blender Lab server](03%20Blender%20MCP%20pinning,%20telemetry%20and%20the%20official%20Blender%20Lab%20server.md)).
3. Apply the pin rule to every stdio server ([MCP hygiene - registry lag and reference servers we already have](49%20MCP%20hygiene%20-%20registry%20lag%20and%20reference%20servers%20we%20already%20have.md)).
4. Witness: the tool lists are unchanged after restarting Claude.

**Phase 1: policies and built-ins.** No installs.
1. Write the plugin allowlist from notes 17–25 and save a baseline backdoor grep ([Plugin trust - paid clones and fake anti-backdoor scanners](26%20Plugin%20trust%20-%20paid%20clones%20and%20fake%20anti-backdoor%20scanners.md)).
2. Make the built-in Studio MCP the default route and record the tool split in the handoff ([Roblox built-in Studio MCP as the single primary Studio route](01%20Roblox%20built-in%20Studio%20MCP%20as%20the%20single%20primary%20Studio%20route.md)).
3. Use the Clip Editor playback witness on the next twitch report ([Roblox native animation stack 2025-2026 - Clip Editor Curve Editor Graphs](18%20Roblox%20native%20animation%20stack%202025-2026%20-%20Clip%20Editor%20Curve%20Editor%20Graphs.md)).
4. Record a CPU-by-category baseline ([Roblox profiling and performance analytics additions 2026](27%20Roblox%20profiling%20and%20performance%20analytics%20additions%202026.md)) and draft the custom-event schema ([Roblox analytics 2026 - custom events Experiments and custom dashboards](46%20Roblox%20analytics%202026%20-%20custom%20events%20Experiments%20and%20custom%20dashboards.md)).

**Phase 2: disposable test place and test universe.**
1. The owner creates a test universe and a Luau-Execution-only key with IP restriction and expiry ([Open Cloud Luau Execution as the CI test runner](05%20Open%20Cloud%20Luau%20Execution%20as%20the%20CI%20test%20runner.md)).
2. Vendor Jest-Lua and write the first three rule specs ([Jest-Lua and jest-roblox replace archived TestEZ](41%20Jest-Lua%20and%20jest-roblox%20replace%20archived%20TestEZ.md)).
3. Add Lune and pin StyLua through Rokit ([Toolchain version refresh - Lune StyLua selene luau-lsp Rokit](40%20Toolchain%20version%20refresh%20-%20Lune%20StyLua%20selene%20luau-lsp%20Rokit.md)).
4. Pilot Trove on one ability ([Cleanup and signals - Trove Janitor GoodSignal](30%20Cleanup%20and%20signals%20-%20Trove%20Janitor%20GoodSignal.md)) and an Iris tuning panel ([Cmdr and Iris - debug console and immediate-mode debug UI](33%20Cmdr%20and%20Iris%20-%20debug%20console%20and%20immediate-mode%20debug%20UI.md)), both in the test place only.

**Phase 3: optional.** Owner chooses whether to spend money or create accounts.
- Cascadeur Free evaluation ([Cascadeur - physics-assisted keyframing with a Roblox export](42%20Cascadeur%20-%20physics-assisted%20keyframing%20with%20a%20Roblox%20export.md)).
- Owner-side Studio plugins by exact asset id ([stravant building suite - ResizeAlign GapFill Model Reflect Redupe](21%20stravant%20building%20suite%20-%20ResizeAlign%20GapFill%20Model%20Reflect%20Redupe.md)).
- Paid audio generation only if free sources fall short ([ElevenLabs hosted MCP for SFX and voice lines](12%20ElevenLabs%20hosted%20MCP%20for%20SFX%20and%20voice%20lines.md)).

**Exit criteria:** the same as the [prior plan](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/Priority%20and%20adoption%20plan.md). Record version, scope, artifact, failure cases, effort and recurring cost. A tool that fails its witness keeps its dossier with the failed gate.

## Honourable mentions
[Roblox Assistant Skills shared with Claude Code](04%20Roblox%20Assistant%20Skills%20shared%20with%20Claude%20Code.md) (a shared place-id guard), [ProfileStore and Replica versus SMASH's own session-leased store](29%20ProfileStore%20and%20Replica%20versus%20SMASH%27s%20own%20session-leased%20store.md) (as an audit reference), [Roblox Animation Capture from video - beta and R15 only](19%20Roblox%20Animation%20Capture%20from%20video%20-%20beta%20and%20R15%20only.md) (timing reference), [Promise and t - async cancellation and remote validation](31%20Promise%20and%20t%20-%20async%20cancellation%20and%20remote%20validation.md) (remote validation), [ElevenLabs hosted MCP for SFX and voice lines](12%20ElevenLabs%20hosted%20MCP%20for%20SFX%20and%20voice%20lines.md).
