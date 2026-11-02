---
title: "What we should NOT add"
tags: [tools, research, campaign-2026-10-25, policy, security]
date: 2026-10-25
---

# What we should NOT add

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [Prior adoption plan](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/Priority%20and%20adoption%20plan.md)

These are explicit rejections, each with a reason, so later sessions do not research them again. A rejection is reopened only when there is new primary-source evidence and a named SMASH need.

## Never: security, ToS or legal
| Item | Reason |
| --- | --- |
| Animation Spoofer or Animation Converter plugins | They re-upload animations you don't own, which is an IP and ToS risk. Their authors are unknown and the code is closed. Roblox's 2025 animation permission change removed the legitimate need ([Roblox native animation stack 2025-2026 - Clip Editor Curve Editor Graphs](18%20Roblox%20native%20animation%20stack%202025-2026%20-%20Clip%20Editor%20Curve%20Editor%20Graphs.md)). |
| Paid "Pro" or "Pro+" plugin clones (Velphyx_Elite1, VeltraxisStudio and others) | They are unauthorized copies of free plugins and carry backdoor risk ([Plugin trust - paid clones and fake anti-backdoor scanners](26%20Plugin%20trust%20-%20paid%20clones%20and%20fake%20anti-backdoor%20scanners.md)). |
| "Anti-backdoor" or "anti-virus" scanner plugins | Fake scanners are a known way to deliver backdoors. Claude's script grep is the scanner ([Plugin trust - paid clones and fake anti-backdoor scanners](26%20Plugin%20trust%20-%20paid%20clones%20and%20fake%20anti-backdoor%20scanners.md)). |
| Pirated Moon Animator copies (GitHub re-uploads) | Piracy, and untrusted code ([Moon Animator 2 - comparison benchmark not a replacement for Eclipse](17%20Moon%20Animator%202%20-%20comparison%20benchmark%20not%20a%20replacement%20for%20Eclipse.md)). |
| The in-game F3X building tool in a live game | Its Sync API remotes are known exploit targets ([Archimedes F3X Studio Build Suite and Brushtool](22%20Archimedes%20F3X%20Studio%20Build%20Suite%20and%20Brushtool.md)). |
| Packet networking library | Vulnerabilities were reported, and the changelog says only "Fixed vulnerability" ([Networking - Zap and Blink code generators over ByteNet and Packet](32%20Networking%20-%20Zap%20and%20Blink%20code%20generators%20over%20ByteNet%20and%20Packet.md)). |
| Hunyuan3D output in shipped assets | Its licence excludes the EU, UK and South Korea and adds other restrictions ([AI 3D generation via blender-mcp - Rodin Tripo Hunyuan licence matrix](10%20AI%203D%20generation%20via%20blender-mcp%20-%20Rodin%20Tripo%20Hunyuan%20licence%20matrix.md)). |
| CC BY-NC or ND assets and sounds, Monstercat rips, anime SFX rips | A monetized game counts as commercial use, and ripped audio gets moderation strikes ([Free asset libraries - Poly Haven Sketchfab Poly Pizza with a credits ledger](11%20Free%20asset%20libraries%20-%20Poly%20Haven%20Sketchfab%20Poly%20Pizza%20with%20a%20credits%20ledger.md), [Roblox audio upload rules and licensed music](14%20Roblox%20audio%20upload%20rules%20and%20licensed%20music.md)). |
| Voice cloning of real actors or characters | IP and likeness risk ([ElevenLabs hosted MCP for SFX and voice lines](12%20ElevenLabs%20hosted%20MCP%20for%20SFX%20and%20voice%20lines.md)). |
| Write-scoped Open Cloud MCP servers | They can wipe live data or publish the game. A `confirm` flag the agent sets itself is not approval ([Community Open Cloud MCP servers - read-only at most](07%20Community%20Open%20Cloud%20MCP%20servers%20-%20read-only%20at%20most.md)). |

## Not now: archived, stale or superseded
| Item | Replacement |
| --- | --- |
| Knit | Plain ModuleScripts ([Knit is archived - keep plain ModuleScripts](28%20Knit%20is%20archived%20-%20keep%20plain%20ModuleScripts.md)) |
| TestEZ | Jest-Lua ([Jest-Lua and jest-roblox replace archived TestEZ](41%20Jest-Lua%20and%20jest-roblox%20replace%20archived%20TestEZ.md)) |
| ProfileService, ReplicaService | ProfileStore and Replica, used as references only ([ProfileStore and Replica versus SMASH's own session-leased store](29%20ProfileStore%20and%20Replica%20versus%20SMASH%27s%20own%20session-leased%20store.md)) |
| Red; ByteNet (stale prerelease) | Blink, only if bandwidth is a measured problem ([Networking - Zap and Blink code generators over ByteNet and Packet](32%20Networking%20-%20Zap%20and%20Blink%20code%20generators%20over%20ByteNet%20and%20Packet.md)) |
| Flipper | spr or Ripple ([Springs and motion - Ripple and spr for UI and camera feel](34%20Springs%20and%20motion%20-%20Ripple%20and%20spr%20for%20UI%20and%20camera%20feel.md)) |
| Mantle | rbxcloud or raw Open Cloud ([rbxcloud CLI for scripted Open Cloud calls](06%20rbxcloud%20CLI%20for%20scripted%20Open%20Cloud%20calls.md)) |
| Roblox studio-rust-mcp-server | Built-in Studio MCP ([Roblox built-in Studio MCP as the single primary Studio route](01%20Roblox%20built-in%20Studio%20MCP%20as%20the%20single%20primary%20Studio%20route.md)) |
| Local elevenlabs-mcp | Hosted ElevenLabs MCP ([ElevenLabs hosted MCP for SFX and voice lines](12%20ElevenLabs%20hosted%20MCP%20for%20SFX%20and%20voice%20lines.md)) |
| "Perfect R6 Ragdoll" (deprecated) | The BallSocket method ([Ragdoll modules - Quenty ragdoll and the BallSocket method](38%20Ragdoll%20modules%20-%20Quenty%20ragdoll%20and%20the%20BallSocket%20method.md)) |
| Radical mocap | Closed on 2026-07-06 ([AI video mocap services - Rokoko Vision DeepMotion Move.ai Plask QuickMagic](44%20AI%20video%20mocap%20services%20-%20Rokoko%20Vision%20DeepMotion%20Move.ai%20Plask%20QuickMagic.md)) |
| Tag Editor plugin | Built-in tags and MCP tag tools ([Tag Editor and Reclass - built-ins now cover most needs](25%20Tag%20Editor%20and%20Reclass%20-%20built-ins%20now%20cover%20most%20needs.md)) |
| Load Character Lite | Rig Builder ([Rig tools - RigEdit Lite Load Character Lite Avatar Setup](20%20Rig%20tools%20-%20RigEdit%20Lite%20Load%20Character%20Lite%20Avatar%20Setup.md)) |

## Not needed: duplicates something we already have
- **Reference Filesystem, Git and Memory MCP servers, and Obsidian MCP.** Native tools and the vault already cover these ([MCP hygiene - registry lag and reference servers we already have](49%20MCP%20hygiene%20-%20registry%20lag%20and%20reference%20servers%20we%20already%20have.md)).
- **Codify, Figma importers and Interface Tools.** The Figma MCP plus `create_ui_tree` cover these ([UI plugins - AutoScale Lite Interface Tools Codify UI Labs](23%20UI%20plugins%20-%20AutoScale%20Lite%20Interface%20Tools%20Codify%20UI%20Labs.md), [Figma-to-Roblox importers - RoImport and alternatives](24%20Figma-to-Roblox%20importers%20-%20RoImport%20and%20alternatives.md)).
- **Cmdr.** The owner admin tools (`Admin134`) already exist ([Cmdr and Iris - debug console and immediate-mode debug UI](33%20Cmdr%20and%20Iris%20-%20debug%20console%20and%20immediate-mode%20debug%20UI.md)).
- **Roblox docs MCPs.** The `roblox-api` skill, the Studio MCP's `http_get` and the vault's official reference copy cover these.
- **Big dependencies and rewrites.** Nevermore as a dependency, Jecs or Matter ECS, a Fusion or React UI rewrite, and a new framework all carry migration cost with no measured need ([Nevermore npm packages - reference library not a dependency](39%20Nevermore%20npm%20packages%20-%20reference%20library%20not%20a%20dependency.md), [ECS - Jecs and Matter are not worth a migration](36%20ECS%20-%20Jecs%20and%20Matter%20are%20not%20worth%20a%20migration.md), [UI frameworks - Fusion Vide react-lua and Charm](35%20UI%20frameworks%20-%20Fusion%20Vide%20react-lua%20and%20Charm.md)).
- **Moon Animator 2 as a production tool.** The owner chose Eclipse ([Moon Animator 2 - comparison benchmark not a replacement for Eclipse](17%20Moon%20Animator%202%20-%20comparison%20benchmark%20not%20a%20replacement%20for%20Eclipse.md)).
- **Auto-Rig Pro, paid R6 rig suites and paid mocap subscriptions.** SMASH uses rigid R6 rigs, so free routes come first ([Blender retargeting - Retarget extension Expy Kit Rokoko add-on Auto-Rig Pro](43%20Blender%20retargeting%20-%20Retarget%20extension%20Expy%20Kit%20Rokoko%20add-on%20Auto-Rig%20Pro.md), [AI video mocap services - Rokoko Vision DeepMotion Move.ai Plask QuickMagic](44%20AI%20video%20mocap%20services%20-%20Rokoko%20Vision%20DeepMotion%20Move.ai%20Plask%20QuickMagic.md)).
- **Discord MCP.** There is no community workflow yet ([Discord MCP servers - skip until a community workflow exists](16%20Discord%20MCP%20servers%20-%20skip%20until%20a%20community%20workflow%20exists.md)).
- **Replacing SMASH's custom session-leased DataStore system.** It already implements the same design ([ProfileStore and Replica versus SMASH's own session-leased store](29%20ProfileStore%20and%20Replica%20versus%20SMASH%27s%20own%20session-leased%20store.md)).

## General rule
Don't add a tool because it is popular. Add one only when all of these hold:
1. there is a concrete SMASH bottleneck;
2. the existing route fails a witness test;
3. the new tool passes its own witness test in a disposable place.
