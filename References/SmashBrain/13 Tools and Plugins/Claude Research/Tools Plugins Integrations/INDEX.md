---
title: "C Tools Plugins Integrations"
tags: [index, tools, plugins, integrations, research, campaign-2026-10-25]
date: 2026-10-25
---

# Track C: Tools, plugins and integrations

Related: [Campaign index](../../../90%20Research%20Archive/Campaigns/Claude%20Research%20Campaign%202026-10-25/INDEX.md) · [Prior tool expansion 2026-10-24](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md) · [Plugin training](../../Plugin%20Training/INDEX.md)

This track looks for **new** tools, plugins, libraries, MCP servers and services that the 2026-10-24 expansion did not cover. Each note gives:
- the primary source, the version and the date seen;
- maintenance status, licence and cost;
- how it would plug into SMASH;
- risks and a verdict;
- a destination witness: a small test to pass before adopting it.

Nothing was installed, bought, signed up for, or run in Studio or Blender. The only local inspection was reading the MCP config commands in `~/.claude.json`, which showed:
- the `robloxstudio` server runs `robloxstudio-mcp@latest`;
- the `blender` server runs `uvx blender-mcp` with no version pinned.

## Start here
- [Top 15 integration candidates](00%20Top%2015%20integration%20candidates.md): the ranked list with a phased install and pilot plan. Read this first.
- [What we should NOT add](00%20What%20we%20should%20NOT%20add.md): rejected tools and why. Read this before proposing any tool.

## Connections and MCP servers
- [Roblox built-in Studio MCP as the single primary Studio route](01%20Roblox%20built-in%20Studio%20MCP%20as%20the%20single%20primary%20Studio%20route.md): when choosing which Studio MCP to call (verdict: adopt-candidate)
- [robloxstudio-mcp is unpinned on an archived package - pin or move to the Chrrxs fork](02%20robloxstudio-mcp%20is%20unpinned%20on%20an%20archived%20package%20-%20pin%20or%20move%20to%20the%20Chrrxs%20fork.md): when editing MCP config or worrying about supply chain (verdict: adopt-candidate)
- [Blender MCP pinning, telemetry and the official Blender Lab server](03%20Blender%20MCP%20pinning,%20telemetry%20and%20the%20official%20Blender%20Lab%20server.md): when Blender MCP fails or before upgrading Blender (verdict: adopt-candidate/pilot)
- [Roblox Assistant Skills shared with Claude Code](04%20Roblox%20Assistant%20Skills%20shared%20with%20Claude%20Code.md): when wanting a guard shared by Claude and Assistant (verdict: pilot)
- [Open Cloud Luau Execution as the CI test runner](05%20Open%20Cloud%20Luau%20Execution%20as%20the%20CI%20test%20runner.md): when setting up headless tests or CI (verdict: adopt-candidate)
- [rbxcloud CLI for scripted Open Cloud calls](06%20rbxcloud%20CLI%20for%20scripted%20Open%20Cloud%20calls.md): when scripting Open Cloud from a shell (verdict: pilot)
- [Community Open Cloud MCP servers - read-only at most](07%20Community%20Open%20Cloud%20MCP%20servers%20-%20read-only%20at%20most.md): when someone proposes an Open Cloud MCP (verdict: skip)
- [GitHub official MCP server in read-only mode](08%20GitHub%20official%20MCP%20server%20in%20read-only%20mode.md): when SMASH source moves to GitHub (verdict: skip/pilot)
- [Meshy MCP for prop and blockout generation](09%20Meshy%20MCP%20for%20prop%20and%20blockout%20generation.md): when needing generated props (verdict: pilot)
- [AI 3D generation via blender-mcp - Rodin Tripo Hunyuan licence matrix](10%20AI%203D%20generation%20via%20blender-mcp%20-%20Rodin%20Tripo%20Hunyuan%20licence%20matrix.md): when any AI-generated mesh might ship (verdict: pilot/skip)
- [Free asset libraries - Poly Haven Sketchfab Poly Pizza with a credits ledger](11%20Free%20asset%20libraries%20-%20Poly%20Haven%20Sketchfab%20Poly%20Pizza%20with%20a%20credits%20ledger.md): when pulling free textures or models (verdict: adopt-candidate/pilot)
- [ElevenLabs hosted MCP for SFX and voice lines](12%20ElevenLabs%20hosted%20MCP%20for%20SFX%20and%20voice%20lines.md): when making voice lines or SFX with AI (verdict: pilot)
- [Open and free SFX sources - ChipTone jsfxr Freesound Sonniss Stable Audio Open](13%20Open%20and%20free%20SFX%20sources%20-%20ChipTone%20jsfxr%20Freesound%20Sonniss%20Stable%20Audio%20Open.md): when sourcing free sound effects (verdict: adopt-candidate/pilot)
- [Roblox audio upload rules and licensed music](14%20Roblox%20audio%20upload%20rules%20and%20licensed%20music.md): when uploading any audio (verdict: adopt-candidate)
- [Image generation MCPs - fal and Replicate behind a spend gate](15%20Image%20generation%20MCPs%20-%20fal%20and%20Replicate%20behind%20a%20spend%20gate.md): when generating concept or flipbook images (verdict: pilot/skip)
- [Discord MCP servers - skip until a community workflow exists](16%20Discord%20MCP%20servers%20-%20skip%20until%20a%20community%20workflow%20exists.md): when a Discord community is planned (verdict: skip/pilot)

## Studio plugins and built-in Studio features
- [Moon Animator 2 - comparison benchmark not a replacement for Eclipse](17%20Moon%20Animator%202%20-%20comparison%20benchmark%20not%20a%20replacement%20for%20Eclipse.md): when someone suggests Moon Animator (verdict: skip)
- [Roblox native animation stack 2025-2026 - Clip Editor Curve Editor Graphs](18%20Roblox%20native%20animation%20stack%202025-2026%20-%20Clip%20Editor%20Curve%20Editor%20Graphs.md): when diagnosing twitchy clips or importing animation (verdict: adopt-candidate/pilot)
- [Roblox Animation Capture from video - beta and R15 only](19%20Roblox%20Animation%20Capture%20from%20video%20-%20beta%20and%20R15%20only.md): when wanting video-based timing reference (verdict: pilot)
- [Rig tools - RigEdit Lite Load Character Lite Avatar Setup](20%20Rig%20tools%20-%20RigEdit%20Lite%20Load%20Character%20Lite%20Avatar%20Setup.md): when inspecting hero Motor6D joints (verdict: pilot/skip)
- [stravant building suite - ResizeAlign GapFill Model Reflect Redupe](21%20stravant%20building%20suite%20-%20ResizeAlign%20GapFill%20Model%20Reflect%20Redupe.md): when owner builds maps by hand (verdict: adopt-candidate)
- [Archimedes F3X Studio Build Suite and Brushtool](22%20Archimedes%20F3X%20Studio%20Build%20Suite%20and%20Brushtool.md): when curves, scatter or F3X come up (verdict: adopt-candidate/skip)
- [UI plugins - AutoScale Lite Interface Tools Codify UI Labs](23%20UI%20plugins%20-%20AutoScale%20Lite%20Interface%20Tools%20Codify%20UI%20Labs.md): when UI breaks on devices or code UI is proposed (verdict: adopt-candidate/pilot/skip)
- [Figma-to-Roblox importers - RoImport and alternatives](24%20Figma-to-Roblox%20importers%20-%20RoImport%20and%20alternatives.md): when Figma handoff misplaces elements (verdict: skip)
- [Tag Editor and Reclass - built-ins now cover most needs](25%20Tag%20Editor%20and%20Reclass%20-%20built-ins%20now%20cover%20most%20needs.md): when tag or class-conversion tools come up (verdict: skip)
- [Plugin trust - paid clones and fake anti-backdoor scanners](26%20Plugin%20trust%20-%20paid%20clones%20and%20fake%20anti-backdoor%20scanners.md): when before installing ANY plugin (verdict: adopt-candidate)
- [Roblox profiling and performance analytics additions 2026](27%20Roblox%20profiling%20and%20performance%20analytics%20additions%202026.md): when starting performance work (verdict: adopt-candidate)

## Luau libraries and frameworks
- [Knit is archived - keep plain ModuleScripts](28%20Knit%20is%20archived%20-%20keep%20plain%20ModuleScripts.md): when someone proposes a framework (verdict: skip)
- [ProfileStore and Replica versus SMASH's own session-leased store](29%20ProfileStore%20and%20Replica%20versus%20SMASH%27s%20own%20session-leased%20store.md): when touching persistence (verdict: skip/adopt-candidate)
- [Cleanup and signals - Trove Janitor GoodSignal](30%20Cleanup%20and%20signals%20-%20Trove%20Janitor%20GoodSignal.md): when abilities or VFX leak instances (verdict: pilot/skip)
- [Promise and t - async cancellation and remote validation](31%20Promise%20and%20t%20-%20async%20cancellation%20and%20remote%20validation.md): when adding a remote or async sequence (verdict: pilot/skip)
- [Networking - Zap and Blink code generators over ByteNet and Packet](32%20Networking%20-%20Zap%20and%20Blink%20code%20generators%20over%20ByteNet%20and%20Packet.md): when remote bandwidth is measured high (verdict: pilot/skip)
- [Cmdr and Iris - debug console and immediate-mode debug UI](33%20Cmdr%20and%20Iris%20-%20debug%20console%20and%20immediate-mode%20debug%20UI.md): when tuning combat feel (verdict: pilot/skip)
- [Springs and motion - Ripple and spr for UI and camera feel](34%20Springs%20and%20motion%20-%20Ripple%20and%20spr%20for%20UI%20and%20camera%20feel.md): when animating UI or camera recovery (verdict: pilot)
- [UI frameworks - Fusion Vide react-lua and Charm](35%20UI%20frameworks%20-%20Fusion%20Vide%20react-lua%20and%20Charm.md): when building a complex new screen (verdict: skip/pilot)
- [ECS - Jecs and Matter are not worth a migration](36%20ECS%20-%20Jecs%20and%20Matter%20are%20not%20worth%20a%20migration.md): when many-entity simulations (verdict: skip)
- [Hitbox libraries - ShapecastHitbox and RaycastHitboxV4](37%20Hitbox%20libraries%20-%20ShapecastHitbox%20and%20RaycastHitboxV4.md): when fast attacks miss (verdict: pilot/skip)
- [Ragdoll modules - Quenty ragdoll and the BallSocket method](38%20Ragdoll%20modules%20-%20Quenty%20ragdoll%20and%20the%20BallSocket%20method.md): when knockdown presentation (verdict: pilot/skip)
- [Nevermore npm packages - reference library not a dependency](39%20Nevermore%20npm%20packages%20-%20reference%20library%20not%20a%20dependency.md): when designing camera/cooldown/input modules (verdict: skip)

## Toolchain, testing and CI
- [Toolchain version refresh - Lune StyLua selene luau-lsp Rokit](40%20Toolchain%20version%20refresh%20-%20Lune%20StyLua%20selene%20luau-lsp%20Rokit.md): when tool versions or CI setup (verdict: adopt-candidate)
- [Jest-Lua and jest-roblox replace archived TestEZ](41%20Jest-Lua%20and%20jest-roblox%20replace%20archived%20TestEZ.md): when writing Roblox tests (verdict: adopt-candidate)

## Animation, Blender and mocap
- [Cascadeur - physics-assisted keyframing with a Roblox export](42%20Cascadeur%20-%20physics-assisted%20keyframing%20with%20a%20Roblox%20export.md): when weight/physics of R6 motion feels wrong (verdict: pilot)
- [Blender retargeting - Retarget extension Expy Kit Rokoko add-on Auto-Rig Pro](43%20Blender%20retargeting%20-%20Retarget%20extension%20Expy%20Kit%20Rokoko%20add-on%20Auto-Rig%20Pro.md): when retargeting reference motion in Blender (verdict: pilot/skip)
- [AI video mocap services - Rokoko Vision DeepMotion Move.ai Plask QuickMagic](44%20AI%20video%20mocap%20services%20-%20Rokoko%20Vision%20DeepMotion%20Move.ai%20Plask%20QuickMagic.md): when considering mocap services (verdict: skip/pilot)
- [Roblox Blender plugin and community R6 rigs - and the Blender 5 API break](45%20Roblox%20Blender%20plugin%20and%20community%20R6%20rigs%20-%20and%20the%20Blender%205%20API%20break.md): when exporting or uploading from Blender (verdict: pilot/skip)

## Analytics, community and hygiene
- [Roblox analytics 2026 - custom events Experiments and custom dashboards](46%20Roblox%20analytics%202026%20-%20custom%20events%20Experiments%20and%20custom%20dashboards.md): when instrumenting gameplay or A/B tests (verdict: adopt-candidate)
- [Community resource hubs - awesome-roblox DevForum and r-robloxgamedev](47%20Community%20resource%20hubs%20-%20awesome-roblox%20DevForum%20and%20r-robloxgamedev.md): when looking for new tools (verdict: adopt-candidate)
- [What battlegrounds developers report using - community reports](48%20What%20battlegrounds%20developers%20report%20using%20-%20community%20reports.md): when someone cites 'what top games use' (verdict: adopt-candidate)
- [MCP hygiene - registry lag and reference servers we already have](49%20MCP%20hygiene%20-%20registry%20lag%20and%20reference%20servers%20we%20already%20have.md): when adding any MCP server (verdict: adopt-candidate)

## Key findings
1. **Supply chain.** The community Studio MCP runs `@latest` on an npm package whose owner can no longer get into the account. The repo was archived on 2026-06-06. Pin the version.
2. **Plugin trust.** Paid "Pro+" clones of free plugins, and fake anti-backdoor scanners, were live in the Creator Store on 2026-10-25. Install only plugins on an exact-asset-id allowlist.
3. **Headless testing.** Open Cloud Luau Execution is now Stable: 5 minutes per task, no physics, at most 10 incomplete tasks per place. Together with Jest-Lua it gives a Roblox-native test route that needs no Studio window. TestEZ is archived.
4. **Built-ins replacing plugins.** Several 2025–26 Roblox features reduce the need for plugins: the built-in Studio MCP, Assistant Skills, Clip Editor preview matching in-game playback, Animation Capture, CPU-by-category analytics, and Experiments with custom dashboards.
5. **R6 animation.** Cascadeur is the strongest new candidate, with a Roblox export and R6 rigs. Video mocap is useful only as timing reference. Radical has shut down.

## Evidence limits
- **Sources.** Four research helpers and this track fetched primary pages on 2026-10-25: GitHub, the Creator Store APIs, official docs, vendor pricing pages and DevForum staff posts.
- **Unverified.** The shared web-search budget ran out near the end, so some items are marked unverified in their notes:
  - Wally ids for spr, ByteNet and Replica;
  - the source of MuchachoHitbox;
  - Studio MCP generation costs;
  - Move.ai and QuickMagic prices;
  - licences for the Blender Lab add-on, F3X and Redupe.
- **Community reports.** What battlegrounds developers use comes from community reports only.
- **Not tested.** None of the destination witnesses has been run.

These notes follow [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md). Research does not authorize installs, purchases, telemetry or live-game changes.
