---
title: Tooling and plugins for quality production
tags: [research, workflow, plugins, roblox, blender, figma, claude, codex]
date: 2026-10-14
---
# Tooling and plugins for quality production

Research and recommendations only. No plugin was installed, updated, purchased, enabled, or granted additional access during this expansion. Availability was checked through the current plugin catalog, local file inventory, and primary vendor documentation. A file being present is not proof that its plugin is active or compatible. A documented capability is not proof that it has passed a SMASH Universe test.

## What the project already has

The current Codex session exposes Roblox Studio, Blender, Figma, GitHub, browser/computer-use, and local filesystem capabilities. The plugin catalog specifically confirmed Figma and GitHub as installed. A catalog search for Roblox Studio and Blender returned no listing even though their tools are available in the session; catalog discovery is not exhaustive and must not override observed tool availability. The current Obsidian connector points to an older vault according to the project instructions, so direct filesystem access to SmashBrain remains the correct route.

Read-only inspection found three local Roblox plugin files: `forge-v2.4.0-rc1.rbxm`, `MCPPlugin.rbxmx`, and `RojoManagedPlugin.rbxm`. The first was 1,309,462 bytes, the MCP file 267,399 bytes, and the Rojo file 504,236 bytes. The filenames were inspected without executing their code. The active versions and enabled states were not re-established in Studio during this research. The existing [VFX deep dive](../../../03%20VFX/Production%20Guides/VFX%20deep%20dive.md) contains the more detailed prior Forge runtime audit.

The shell found Rojo, Selene, and StyLua executables under the user's Rokit tools directory. Wally and luau-lsp were not found on PATH; that does not prove they are absent elsewhere. The project documents a Blender 4.4 pipeline, and its executable path exists. Recommendations below must respect that pipeline instead of assuming documentation for a newer Blender release applies unchanged.

## Priority decisions

| Priority | Tool or capability | Why it matters here | Decision |
|---|---|---|---|
| First | Existing Studio connection and native testing tools | Verify the real game, client/server behavior, UI and performance | Use current connection; do not add a duplicate bridge by default |
| First | Existing Blender workflow | Controlled rig, animation, asset and camera authoring | Improve repeatability and export validation |
| First | Existing Figma integration | Editable UI components, tokens, prototypes and handoff | Use it before adding another design generator |
| First | Existing VFX Forge | Author and coordinate mesh and non-mesh effect layers | Match authoring and runtime versions before relying on features |
| High | Luau Language Server | Better navigation and diagnostics in filesystem code | Candidate if not already installed; pilot on a copied module |
| High | Add Camera Rigs | Readable dolly/crane camera controls in Blender | Candidate for an isolated cinematic test |
| Conditional | Wally | Reproducible external package versions | Add only when the project intentionally adopts managed dependencies |
| Conditional | Moon Animator 2 | Studio-native sequence inspection or staging | Optional; Blender remains the requested animation source |
| Conditional | Rigify or Rigi-All | More usable authoring controls on compatible rigs | Prove the export skeleton and scale contract first |
| Low | Product Design or Linear plugins | Prototyping or production tracking | Useful only if their workflow solves an identified gap |

## ChatGPT and Codex extension model

Current official documentation describes plugins as packages that can combine skills, MCP tools, and optional interfaces. Skills guide repeatable work; MCP servers expose actions or data. These are different contributions. A skill can tell an agent how to inspect a cutscene, but it does not create a Blender connection. A connection can execute an operation, but it does not establish good cinematography. Use both only where their roles are clear. [OpenAI plugin architecture](https://developers.openai.com/plugins/concepts/plugins).

The most valuable custom addition would be a small SMASH quality workflow that retrieves the relevant vault notes, requires a concrete before-and-after comparison, and records validation. It should route to existing tools instead of bundling redundant servers. Its first version should cover a narrow task such as reviewing a cinematic shot or validating a UI component. A universal instruction file containing the whole research library would be expensive and difficult to maintain. Keep the index compact and retrieve detailed notes when needed.

Do not confuse this knowledge base with model fine-tuning. The notes improve the information and constraints available during a task. Their usefulness depends on retrieval, source quality, clear instructions, and verification. A future assistant still needs to inspect the current game before implementation. The owner's newest instruction outranks an old design preference or a research proposal. Reverted animation work must not be revived merely because a workflow note describes an appealing technique.

The plugin catalog returned Product Design as available but not installed. Its description emphasizes turning briefs and existing screens into reviewable prototypes. That can help with early UI flow exploration, but Figma is already installed and the current task does not require another design surface. The same search returned Linear as available but not installed. Linear can help track production work if the owner wants a dedicated issue system; it does not directly improve animation or VFX. Catalog status is a dated observation, not a permanent account guarantee.

Canva, MagicPath, and Webflow also appeared in catalog results, but they are not priorities for the Roblox production pipeline. Their strongest advertised uses concern marketing assets, web interfaces, or website delivery. Adding them would not automatically improve rig contact, gameplay readability, or Studio testing. More plugins create more configuration and context to manage. Choose a tool by the missing capability and a measurable pilot task, not by the number of integrations available.

## Claude integration

Claude Code documentation supports plugins that package skills, subagents, hooks, and MCP configuration. Those components can also be used independently. A project does not need a large plugin bundle merely to maintain a focused skill or connect an existing server. Keep the research retrieval workflow separate from powerful execution permissions, so reading a character dossier does not imply permission to alter the game. [Claude Code plugins](https://code.claude.com/docs/en/plugins).

Claude Code can connect to external tools through MCP, including remote HTTP servers and local transports supported by the chosen server. Use the vendor's current connection instructions rather than copying an old configuration fragment from a forum. The project-specific value is access to the same authoritative Blender, Figma, Studio, and filesystem context that Codex uses. A second client should not write to the same live scene concurrently without clear ownership. [Claude Code MCP documentation](https://code.claude.com/docs/en/mcp).

A sensible Claude setup has three narrow specialist roles: visual analyst, asset or animation author, and validation reviewer. The analyst records observations and references. The author creates a bounded artifact in an isolated file or folder. The reviewer checks contact, timing, camera continuity, performance implications, and the owner's constraints. Shared filenames and live Studio edits remain under one coordinator. Subagents increase useful parallelism when they have distinct outputs; several agents editing the same rig or script increase the chance of conflict.

The proposed reusable prompt should begin by identifying whether the user asked for research, a prompt, a prototype, or live implementation. This distinction is especially important in this project because a previous request intended for Obsidian notes was mistaken for authorization to change animations. The workflow should carry out the requested mode fully, but it should not convert research into a game-wide rewrite. That is a project-specific lesson from the conversation, not a limitation of either model platform.

## Roblox Studio's native capabilities

Roblox now documents a built-in Studio MCP server that lets supported clients inspect the data model, work with scripts, run Luau, and test through the active Studio session. Its documentation includes connection guidance and tool categories. This is worth evaluating against the existing bridge when a connection problem occurs, but the current research does not justify replacing a working setup. Verify the active Studio version and the exact exposed tools before planning a migration. [Studio MCP documentation](https://create.roblox.com/docs/studio/mcp).

Native testing tools are a higher priority than another visual-effects generator. Multi-client testing reveals how one player sees another. Device simulation exposes UI and viewport problems. Network simulation can reproduce latency, jitter, and packet loss. These capabilities directly address earlier concerns about remote-player smoothness and combat feedback. A cinematic that looks good in a local editor still needs a deliberate runtime path and cleanup behavior. [Studio testing modes](https://create.roblox.com/docs/studio/testing-modes).

The MicroProfiler and Developer Console help distinguish frame-time, memory, network, and loading problems. Use them to identify the cause before adding interpolation, reducing random assets, or rewriting animations. A smooth animation clip can look snappy because the root position arrives irregularly; a correct network stream can look poor because local rendering stalls. The tool must answer the actual diagnostic question. [Performance diagnosis](https://create.roblox.com/docs/performance-optimization/identify), [MicroProfiler walkthrough](https://create.roblox.com/docs/performance-optimization/microprofiler/use-microprofiler).

## VFX Forge: use the existing investment accurately

The relevant product is VFX Forge by zilibobi, not similarly named Unity or unrelated packages. The creator's current page lists particles, beams, trails, mesh and decal flipbooks, beam flipbooks, paths, lightning, property animation, debris, spin, camera shake, and screen effects. This breadth makes it useful for coordinating different rendering techniques. It does not mean every effect should use every category. [Official VFX Forge product page](https://zili.dev/forge).

The earlier vault audit distinguishes the local authoring file, the live EmitModule, the current public runtime, and the integration code. Preserve that distinction. A new authoring feature can generate attributes that an older runtime does not understand. A runtime update can alter duration or cleanup behavior. Before adopting a preset, create one isolated effect, play it through the actual game runtime, and verify start, impact, interruption, and cleanup. Record the tested version and the effect's required attributes.

Use Forge to express an effect's visual grammar. A lightning strike needs a readable path and endpoint; a beam needs a stable connection; a trail records motion; a mesh supplies changing three-dimensional silhouette; particles provide fine breakup. Choose layers by those jobs. The tool's retiming and curve features can improve iteration, but they cannot decide where the viewer should look. The new [VFX and modeling guide](VFX%20and%20modeling%20quality.md) and R051–R075 provide concrete visual studies for that decision.

## Rojo, Selene, StyLua, Luau LSP, and Wally

Rojo is already present locally. Its value is a clear filesystem-to-Studio mapping that makes code review and version control practical. Its official documentation also lists live-sync limitations for some properties and binary data. Do not assume that a script sync pipeline fully captures terrain, mesh assets, or every Studio-authored object. Establish which parts of SMASH are filesystem-owned and which remain Studio-owned before syncing. [Rojo v7 sync details](https://rojo.space/docs/v7/sync-details/).

Selene is already present on PATH. It is a Lua linter, useful for catching classes of mistakes before a gameplay test. Configure it for the actual Roblox/Luau environment and project conventions. A linter warning is not proof of a gameplay bug, and a clean lint result is not proof that an ability works. Use it as one layer in the validation process. [Selene repository](https://github.com/Kampfkarren/selene).

StyLua is also present. It provides deterministic formatting and supports Luau. Its practical benefit is readable, stable diffs, especially when several agents contribute code. Keep formatting configuration explicit and avoid mixing a repository-wide reformat with a focused gameplay fix. Review the actual changed behavior separately from whitespace. [StyLua repository](https://github.com/JohnnyMorganz/StyLua).

Luau Language Server was not found on PATH. Its official repository describes diagnostics, navigation, completion, and Roblox data-model integration through sourcemaps. It can also run analysis outside an editor. This makes it a strong candidate for improving AI-assisted code inspection, particularly where scripts reference instances that are not obvious from a single file. The pilot should resolve a small known module and report meaningful diagnostics without changing the live project. [Luau Language Server](https://github.com/JohnnyMorganz/luau-lsp).

Wally was not found on PATH. It is a Roblox package manager whose lockfile records exact dependency versions. It is valuable when the project deliberately uses external libraries and needs reproducible installs. It is unnecessary if the immediate job is simply to improve a Blender animation or inspect an existing effect. Adopting it should include a package inventory and a clear ownership boundary, not a bulk replacement of working modules. [Wally repository](https://github.com/UpliftGames/wally).

## Animation and camera candidates

Moon Animator 2 is a Studio animation plugin by xsixx, identified by Creator Store asset 4725618216. The listing was found and its identity verified; no local enabled state or purchased entitlement was established. It may be useful for Studio-side staging or inspecting a sequence in its final environment. The owner specifically requested Blender for animation, so Moon should remain an optional complementary tool rather than a reason to move the whole pipeline. [Creator Store listing](https://create.roblox.com/store/asset/4725618216/Moon-Animator-2-sale).

Den_S's Blender rig exporter and animation importer is a long-running bridge for Roblox rigs. The creator's post explicitly distinguishes it from the built-in FBX route for skinned meshes. That limitation is central: a tool designed around Motor6D rigs should not be assumed to preserve an arbitrary skinned character. The post is historical, so check the currently maintained version and the exact Blender version before use. [Creator's bridge documentation](https://devforum.roblox.com/t/blender-rig-exporteranimation-importer/34729).

Rigify can create useful authoring controls from a metarig, but it is not a one-click Roblox export guarantee. The Blender 4.4 documentation describes metarig positioning and generation. Preserve the original export skeleton and bake the intended motion onto it through a validated mapping. Pay special attention to the project's one-unit-to-one-stud convention, because Rigify documentation uses its own scale assumptions. [Blender 4.4 Rigify basics](https://docs.blender.org/manual/en/4.4/addons/rigging/rigify/basics.html).

Rigi-All is a candidate that adds workflow helpers around Rigify; it requires Rigify rather than replacing it. The extension page lists cleanup and rig-construction features. Its value would be reduced setup effort on a compatible source rig. Its risk is treating a convenient generated control structure as if it were the final game skeleton. Test a single exported walk and contact pose before using it across a character set. [Rigi-All extension](https://extensions.blender.org/add-ons/rigi-all/).

Add Camera Rigs is a particularly relevant candidate for this owner's cinematography goals. Its documented dolly, crane, and two-dimensional rigs expose camera and aim controls; the crane adds arm-height and arm-length controls. The version-history page lists Blender 4.2 LTS and newer compatibility, but that is a vendor declaration, not a local test. Pilot one orbit-to-crane reveal in a separate Blender file and check motion continuity, lens behavior, and export sampling. [Add Camera Rigs](https://extensions.blender.org/add-ons/add-camera-rigs/), [version history](https://extensions.blender.org/add-ons/add-camera-rigs/versions/).

A camera rig improves control organization, not shot motivation. Flash's Mawarikomi-style circling shot still needs a clear subject, a readable orbit, controlled parallax, and a reason for the angle change. Superman's ascent still needs scale progression and spatial continuity. Batman's rooftop stillness still needs a deliberate silhouette and a reveal of Gotham. The rig should make these decisions easier to author, not replace them with automatic motion.

## Modeling and UI candidates

Archimedes by Scriptos can generate arcs and circles from parts. The creator also warns that excessive use can increase part count and recommends Blender when appropriate. In this project it is most suitable for quick blockout or small Studio adjustments, not as a substitute for the established Blender asset pipeline. Verify the exact Creator Store identity rather than choosing a similarly named copy. [Archimedes creator post](https://devforum.roblox.com/t/introducing-archimedes-3-a-building-plugin/1610366).

Building Tools by F3X provides move, resize, rotate, material, collision, weld, and related editing tools. The author's repository links the official builds. It can help direct manual assembly, but adding another building tool is lower priority when scripted Blender generation and existing Studio tools already cover the task. Never import a random reuploaded runtime copy merely to obtain an editor convenience. [F3X repository](https://github.com/F3XTeam/RBX-Building-Tools).

Figma's MCP documentation now covers both reading design context and writing native content to the canvas. The current session already has Figma tools, so improving component structure and handoff is more valuable than adding another conversion plugin. Generated web or React output is not automatically Roblox UI. The implementation must translate layout, assets, states, and input behavior into the actual game system. [Figma MCP documentation](https://developers.figma.com/docs/figma-mcp-server/).

LoopTools and other modeling helpers appeared in the official Blender extension search, but direct page retrieval was inconsistent during this research. They remain leads rather than tested recommendations. Do not claim a compatibility result from a search title. The same standard applies to paid retargeting and material packages: identify a specific repeated bottleneck, inspect the creator's documentation, and test the smallest representative asset before purchasing or adopting a pipeline-wide dependency.

## Pilot and adoption record

For every candidate, record the exact publisher, source URL, version, local installation status, required host version, intended job, and a small pass/fail test. A camera tool passes when a known camera move can be authored, saved, reopened, sampled, and reproduced in the intended runtime. A rigging tool passes when a contact pose and short motion survive export without scale, axis, bone, or attachment errors. A UI tool passes when its output remains editable and behaves correctly across the required states and devices.

Compare the pilot with the current workflow. Measure time saved, manual cleanup required, artifact quality, and failure recovery. If a tool saves five minutes but introduces an hour of uncertain export repair, it is not an improvement. If an existing tool already solves the task, document the useful workflow instead of installing a duplicate. Keep upgrades separate from active production fixes so a regression has a clear cause.

The recommended next tooling investment is therefore small and concrete: use the existing integrations more rigorously, evaluate Luau LSP for code understanding, and test Add Camera Rigs for cinematic control. Keep Wally, Moon Animator, Rigify helpers, and production-management plugins conditional on a demonstrated need. This gives Claude and Codex more reliable capability without turning the project into an untested collection of extensions.

Related: [Quality expansion](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/INDEX.md), [UI creation](UI%20creation%20and%20Figma.md), [Animation guide](Animation%20principles%20and%20Blender%20quality.md), [VFX guide](VFX%20and%20modeling%20quality.md), [Existing Blender pipeline](../../../05%20Models%20and%20Materials/Production%20Guides/Blender%20pipeline.md).
