---
title: Roblox engineering and optimization tools
tags: [index, research, roblox, tools, engineering]
date: 2026-10-24
---

# Roblox engineering and optimization tools

This lane assesses 20 concrete tools or built-in surfaces and provides five original integration workflows. It adds written research only. No software packages were downloaded, installed or run; no live game, configuration, credentials or CI settings were changed.

The strongest immediate route is to use available Studio/MCP inspection and profiling more deliberately, then evaluate a small pinned static-checking workflow. Do not replace the current pipeline. Rojo is an existing excluded-from-installation tool; Wally and Luau LSP have older archived download records that do not establish current installation. TestEZ is explicitly archived upstream; run-in-roblox has an old default-branch revision despite a newer repository push timestamp.

The coordinator's current read-only inventory additionally verifies Rojo 7.7.1, Selene 0.32.0 and StyLua 2.5.2 executable versions, an existing Rokit manifest/tool storage, and a reachable SMASH Studio session in Edit mode. Treat these as existing capabilities to validate, not missing installations. This helper received that handoff and did not independently rerun the executable checks. The structured receipt is in Records/local-inventory-handoff.json.

An MCP server is a connection, a CLI is an executable tool, a framework is runtime/library structure, and a built-in profiler is a diagnostic surface. These are not interchangeable “plugins.” The Luau LSP entry covers its optional Studio companion. Archimedes and F3X remain covered in the earlier tooling archive; no fresh need was established that overrides Blender-first map authoring. Eclipse Animator and VFX Forge belong to the parallel animation/VFX lane and are intentionally not duplicated here.

Every proposed pilot needs separate execution evidence. A recent commit is a maintenance signal, not a security audit, stable release or compatibility certificate. Cost statements distinguish open-source licensing, built-in features and hosted-service usage; no account-specific billing assumptions are made. Preserve BZ1 locomotion, unchanged flying characters, Theme089/Inked Steel, current scoped combat exceptions and non-mesh VFX requirements. Research does not authorize live edits or publication.

## Candidate assessments

| Assessment | Type | Disposition |
|---|---|---|
| [Official Studio MCP - verify the actual session](Candidates/01%20Official%20Studio%20MCP%20-%20verify%20the%20actual%20session.md) | Built-in MCP server | Use existing connection after identity and capability verification |
| [MicroProfiler - frame spikes before optimization](Candidates/02%20MicroProfiler%20-%20frame%20spikes%20before%20optimization.md) | Built-in client and Studio profiler | High-value existing tool; capture before proposing a fix |
| [Scene Analysis - resource ownership and repeated-use growth](Candidates/03%20Scene%20Analysis%20-%20resource%20ownership%20and%20repeated-use%20growth.md) | Built-in Studio resource inspector with engine API | High-value existing tool; use repeated lifecycle measurements |
| [Script Profiler - CPU attribution without confusing waiting](Candidates/04%20Script%20Profiler%20-%20CPU%20attribution%20without%20confusing%20waiting.md) | Built-in Developer Console profiler | Use for script CPU questions; pair with engine timelines |
| [Network Simulator - asymmetric latency and recovery](Candidates/05%20Network%20Simulator%20-%20asymmetric%20latency%20and%20recovery.md) | Built-in Studio test tool; documented beta | Conditional on installed availability; do not enable settings in research |
| [Rojo - preserve ownership before synchronizing](Candidates/06%20Rojo%20-%20preserve%20ownership%20before%20synchronizing.md) | CLI plus Studio synchronization plugin | Existing pipeline reference; do not reinstall or silently migrate |
| [Wally - review dependency closure not just a package name](Candidates/07%20Wally%20-%20review%20dependency%20closure%20not%20just%20a%20package%20name.md) | CLI and package registry ecosystem | Good fit if a real dependency need exists; prior archive already available |
| [pesde - evaluate cross-runtime packages without migrating blindly](Candidates/08%20pesde%20-%20evaluate%20cross-runtime%20packages%20without%20migrating%20blindly.md) | CLI package manager | Conditional experiment for a real Roblox plus offline-Luau need |
| [Rokit - pin tools before measuring reproducibility](Candidates/09%20Rokit%20-%20pin%20tools%20before%20measuring%20reproducibility.md) | CLI toolchain manager | Existing pinned toolchain; preserve and validate rather than install or migrate |
| [Lune - offline authoring automation with honest engine limits](Candidates/10%20Lune%20-%20offline%20authoring%20automation%20with%20honest%20engine%20limits.md) | Standalone Luau runtime and tooling libraries | Useful for pure logic and file tooling; not a Roblox game emulator |
| [Luau analyzer - catch type contracts before runtime](Candidates/11%20Luau%20analyzer%20-%20catch%20type%20contracts%20before%20runtime.md) | Official language CLI and static analyzer | High-value narrow checks with correct environment definitions |
| [StyLua - stable review diffs without semantic promises](Candidates/12%20StyLua%20-%20stable%20review%20diffs%20without%20semantic%20promises.md) | CLI formatter with editor and language-server options | Existing StyLua 2.5.2; evaluate scoped check-only use |
| [Selene - reproducible linting with pinned Roblox definitions](Candidates/13%20Selene%20-%20reproducible%20linting%20with%20pinned%20Roblox%20definitions.md) | CLI linter | Existing Selene 0.32.0; verify pinned definitions and file coverage |
| [TestEZ - legacy framework with an archived upstream](Candidates/14%20TestEZ%20-%20legacy%20framework%20with%20an%20archived%20upstream.md) | Roblox Lua test framework/library | Legacy compatibility only; not an actively maintained default |
| [roblox-ts - compiler choice with a migration cost](Candidates/15%20roblox-ts%20-%20compiler%20choice%20with%20a%20migration%20cost.md) | TypeScript-to-Luau compiler toolchain | Evaluate only for a justified new subsystem; no game-wide rewrite |
| [run-in-roblox - old runner requiring a compatibility gate](Candidates/16%20run-in-roblox%20-%20old%20runner%20requiring%20a%20compatibility%20gate.md) | CLI that launches Studio for script execution | Defer new adoption; compare existing official testing surfaces first |
| [darklua - transformation as a reviewed build step](Candidates/17%20darklua%20-%20transformation%20as%20a%20reviewed%20build%20step.md) | CLI source transformer and bundler | Conditional for a defined packaging need; preserve readable source |
| [Luau Language Server - editor intelligence tied to the real tree](Candidates/18%20Luau%20Language%20Server%20-%20editor%20intelligence%20tied%20to%20the%20real%20tree.md) | Language server, editor extension and optional Studio companion | High-value if source maps match; earlier packages already archived |
| [Open Cloud place publishing - gated release integration](Candidates/19%20Open%20Cloud%20place%20publishing%20-%20gated%20release%20integration.md) | Hosted Roblox API | Document only; no automatic publishing authorization |
| [GitHub Actions - reproducible checks separated from deployment](Candidates/20%20GitHub%20Actions%20-%20reproducible%20checks%20separated%20from%20deployment.md) | Hosted CI workflow service | Potential fit for source checks; current account and repository setup unverified |

## Applied workflows

- [Read-only to reviewed change - a small engineering evidence loop](Workflows/W01%20Read-only%20to%20reviewed%20change%20-%20a%20small%20engineering%20evidence%20loop.md)
- [Frame-time investigation across combat horror FPS and realistic scenes](Workflows/W02%20Frame-time%20investigation%20across%20combat%20horror%20FPS%20and%20realistic%20scenes.md)
- [Repeated ability lifecycle - separate useful caches from leaks](Workflows/W03%20Repeated%20ability%20lifecycle%20-%20separate%20useful%20caches%20from%20leaks.md)
- [Multiplayer ability evidence - late messages and legal cleanup](Workflows/W04%20Multiplayer%20ability%20evidence%20-%20late%20messages%20and%20legal%20cleanup.md)
- [Reproducible authoring build and a release that stays gated](Workflows/W05%20Reproducible%20authoring%20build%20and%20a%20release%20that%20stays%20gated.md)

Related: [Source ledger](SOURCE%20LEDGER.md) · [Machine-readable catalog](Records/catalog.json) · [Local validation](Records/validation.json) · [Earlier actual download evidence](../../../90%20Research%20Archive/Campaigns/Deep%20Archive/Tools/Plugins%20and%20tools.md)
