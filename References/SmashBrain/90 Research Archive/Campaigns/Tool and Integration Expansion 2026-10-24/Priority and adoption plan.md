---
title: "Priority and adoption plan"
date: 2026-10-24
tags: [tools, integrations, research, production]
---

# Priority and adoption plan

Related: [Research index](INDEX.md) · [Current audit](Current%20connection%20audit.md) · [Adoption plan](Priority%20and%20adoption%20plan.md)

The most useful expansion is a connected development loop: reference → author → transfer → capture → inspect → revise → verify. The tools below are ranked by their likely value for this project's current animation, VFX and performance problems. This is an original project prioritization, not a vendor ranking or proof that a proposed tool improves quality.

| Order | Tool or workflow | Decision | Cost/setup basis | Study | First acceptance evidence |
| --- | --- | --- | --- | --- | --- |
| 1 | Existing Studio profiling and scene analysis | Use the existing route | No new account | [Profiler](../../../10%20Optimization%20and%20QA/Tool%20Research/Roblox%20Engineering%20and%20Optimization/Candidates/02%20MicroProfiler%20-%20frame%20spikes%20before%20optimization.md) / [Scene Analysis](../../../10%20Optimization%20and%20QA/Tool%20Research/Roblox%20Engineering%20and%20Optimization/Candidates/03%20Scene%20Analysis%20-%20resource%20ownership%20and%20repeated-use%20growth.md) | One controlled ability lifecycle capture with workload, device and evidence labels; inspect before proposing optimization. |
| 2 | Blender connection repair | Repair first | Existing application | [Diagnostics](../../../13%20Tools%20and%20Plugins/Tool%20Research/Connections%20and%20Knowledge/C04%20-%20MCP%20Inspector%20connection%20diagnostics.md) | Confirm application/addon/bridge; read a disposable scene; retain the exact error until a real response succeeds. |
| 3 | Eclipse Blender and Eclipse Video | Versioned pilot | Creator terms and installed version require check | [Blender bridge](../../../13%20Tools%20and%20Plugins/Tool%20Research/Art%20Animation%20and%20Media/14%20Eclipse%20Blender%20bridge%20with%20explicit%20direction%20and%20outputs.md) / [Video companion](../../../13%20Tools%20and%20Plugins/Tool%20Research/Art%20Animation%20and%20Media/13%20Eclipse%20Video%20for%20synchronized%20reference%20review.md) | A short R6 transfer witness with source/destination pose, root, timing, camera and audio comparisons. |
| 4 | OBS native WebSocket and FFmpeg | Capture pilot | Check installed apps; local workflow | [OBS](../../../13%20Tools%20and%20Plugins/Tool%20Research/Art%20Animation%20and%20Media/20%20OBS%20native%20WebSocket%20for%20repeatable%20capture.md) / [FFmpeg](../../../13%20Tools%20and%20Plugins/Tool%20Research/Art%20Animation%20and%20Media/21%20FFmpeg%20and%20ffprobe%20as%20the%20media%20evidence%20layer.md) | A repeatable capture with stable frame timing, sound synchronization and source timestamps; no silent frame interpolation. |
| 5 | Krita plus one material authoring lane | Small authoring pilot | Free or paid depends on selected lane | [Krita](../../../13%20Tools%20and%20Plugins/Tool%20Research/Art%20Animation%20and%20Media/15%20Krita%20for%20authored%20flipbooks%20and%20image%20automation.md) / [Material Maker](../../../13%20Tools%20and%20Plugins/Tool%20Research/Art%20Animation%20and%20Media/16%20Material%20Maker%20for%20reproducible%20procedural%20textures.md) | One authored impact atlas and one material swatch; verify output appearance in the actual destination. |
| 6 | Luau Language Server plus current lint/format tools | Editor pilot | Review packages; existing Selene and StyLua | [Language Server](../../../10%20Optimization%20and%20QA/Tool%20Research/Roblox%20Engineering%20and%20Optimization/Candidates/18%20Luau%20Language%20Server%20-%20editor%20intelligence%20tied%20to%20the%20real%20tree.md) | Correct diagnostics against the actual project tree; detect a seeded contract issue without changing unrelated scripts. |
| 7 | Native Studio scripted testing | Capability present; runtime pilot pending | Built-in | [Native testing](../../../10%20Optimization%20and%20QA/Tool%20Research/Production%20Testing%20and%20Services/C19%20Roblox%20native%20test%20modes%20and%20scripted%20test%20services.md) | Disposable test place; two clients, one ability lifecycle, controlled exit and restored editor state. |
| 8 | Context7 | Bounded documentation pilot | Start with confirmed free allocation | [Documentation retrieval](../../../13%20Tools%20and%20Plugins/Tool%20Research/Connections%20and%20Knowledge/C01%20-%20Context7%20documentation%20retrieval.md) | Ten known-answer questions; require correct publisher and version. Public HTTP success alone is insufficient. |
| 9 | Firecrawl | Bounded research intake pilot | Start with confirmed free allocation | [Structured intake](../../../13%20Tools%20and%20Plugins/Tool%20Research/Connections%20and%20Knowledge/C02%20-%20Firecrawl%20structured%20research%20intake.md) | Twenty approved pages, canonical URL/hash manifest, code fidelity sample and measured quota use. |
| 10 | GitHub Actions with existing local checks | Repository-specific pilot | Hosted runner usage varies | [Continuous checks](../../../10%20Optimization%20and%20QA/Tool%20Research/Production%20Testing%20and%20Services/C08%20GitHub%20Actions%20for%20scoped%20repeatable%20checks.md) | Run checks on a disposable branch/fixture without deploying or publishing the game. |
| 11 | Roblox AnalyticsService or GameAnalytics | Select against an actual product question | Native/SDK terms vary | [Native analytics](../../../10%20Optimization%20and%20QA/Tool%20Research/Production%20Testing%20and%20Services/C11%20Roblox%20AnalyticsService%20for%20native%20gameplay%20questions.md) / [GameAnalytics](../../../10%20Optimization%20and%20QA/Tool%20Research/Production%20Testing%20and%20Services/C06%20GameAnalytics%20Roblox%20SDK%20as%20a%20native%20integration%20candidate.md) | Confirm a meaningful event contract and delivery in the correct environment; no blanket player-data collection. |
| 12 | Linear, Sentry and PostHog | Conditional on existing relevant projects | Account and plan dependent | [Linear](../../../10%20Optimization%20and%20QA/Tool%20Research/Production%20Testing%20and%20Services/C07%20Linear%20MCP%20for%20evidence-based%20issue%20triage.md) / [Sentry](../../../10%20Optimization%20and%20QA/Tool%20Research/Production%20Testing%20and%20Services/C04%20Sentry%20MCP%20for%20existing%20error%20investigation.md) / [PostHog](../../../10%20Optimization%20and%20QA/Tool%20Research/Production%20Testing%20and%20Services/C05%20PostHog%20MCP%20for%20existing%20product%20evidence.md) | Connect only if the relevant issue/error/product evidence already exists; verify read-only scope first. |


## Keep the pipeline understandable

Use one primary tool for each job until a concrete limitation justifies another. Eclipse remains the main animation/camera authoring environment; VFX Forge remains the main effect authoring environment; Blender serves modeling and qualified interchange; Figma remains the approved UI design route. A new editor does not override approved locomotion, UI or combat behavior.

For materials, compare a single free lane with the actual requirements before buying a suite. A sophisticated Blender node graph is not automatically transferable to Roblox. Bake or export only the channels and structures the destination supports, then inspect that result. A successful source render is not a destination acceptance test.

For code, preserve the current language and source-of-truth arrangement. Installing roblox-ts or a new package manager is a migration choice, not a universal optimization. Rojo, Selene and StyLua are already present; learn their correct scope before adding more binaries.

## Connect now versus defer

Documentation and structured public research are reasonable new connector pilots because they address a recurring workflow. Context7 requires source/version filtering; Firecrawl requires extraction and quota checks. Neither replaces actual visual study or game testing.

Analytics and error services become useful only after the right evidence exists. A browser analytics connector cannot infer why a native Roblox ability feels bad without valid instrumentation or player evidence. A project-management connector can organize a bug, but cannot reproduce it. Keep these conditional rather than opening accounts for the sake of having integrations.

Local semantic retrieval, Zotero and a new general agent framework are lower priority. The existing vault search, source ledgers and Claude skills already cover much of that ground. Evaluate documented retrieval misses or citation failures first, then choose the smallest addition that fixes them.

## Exit criteria for a pilot

Record the version and scope, the original bottleneck, the artifact or measurement produced, the failure cases tested, the elapsed effort and any recurring cost. Adopt only when the workflow is easier to reproduce and preserves the intended quality. If a tool fails, keep its dossier with a concrete failed gate so later sessions can revisit it without pretending it passed.

No new software, paid plan, telemetry stream, account connection or live-game change was made by this research pass. Connection suggestions, if shown in the chat, are invitations to connect selected tools; they are not installation receipts.
