---
title: "P Tools Automation Recipes"
tags: [index, tools, automation, recipes, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Track P: tools wave 2 and Studio, Blender and Figma automation recipes

Related: [Campaign index](../../../90%20Research%20Archive/Campaigns/Claude%20Research%20Campaign%202026-10-25/INDEX.md) · [Track C tools catalogue](../Tools%20Plugins%20Integrations/INDEX.md) · [Tool expansion 2026-10-24](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)

Track C listed **which** tools exist. This track explains **how** to drive the tools already connected. It contains step-by-step recipes with code, a verification loop library, a failure catalogue and a Claude prompt pack. It has 70 notes plus this index.

**What was actually tested.** Nothing touched Studio, Blender or Figma. The local tests, run in the session scratchpad on 2026-10-25, were:
- `rojo build`, `rojo sourcemap` and `rojo syncback` on a fixture;
- selene and StyLua on a fixture, and **selene over the 1167-file live-code snapshot**;
- a new limits audit over the same snapshot;
- Pillow image tools, including a run on the ten **real Skins327 textures**;
- an installer builder, a local receiver and an Open Cloud client checked against a mock server.

The three tested scripts are saved with their self-checks in `RobloxGames/Tools/Automation/` (`imgtools.py`, `limits_audit.py`, `oc.py`). Everything else comes from first-party documentation and tool schemas, and is marked untested.

## Start here
- [Start here: routing and tool status on 2026-10-25](00%20Start%20here%20-%20routing%20and%20tool%20status%20on%202026-10-25.md): when starting any tool job. It covers what is installed, configured, exposed and tested.
- [Verification loop library](64%20Verification%20loop%20library.md): before claiming anything is done. It lists 19 loops, what each proves and what it doesn't.
- [Claude prompt pack for tool use](65%20Claude%20prompt%20pack%20for%20tool%20use.md): when briefing a helper or yourself for a tool-heavy job.
- [Owner approval gates for automation](69%20Owner%20approval%20gates%20for%20automation.md): when unsure whether to act or ask.
- [Tool session failure catalogue](66%20Tool%20session%20failure%20catalogue.md): before a long session, or when something behaves oddly.

## Roblox Studio through MCP
- [Studio MCP session preflight](01%20Studio%20MCP%20session%20preflight.md): the first five calls of every Studio session.
- [Three Studio MCP routes compared tool by tool](02%20Three%20Studio%20MCP%20routes%20compared%20tool%20by%20tool.md): when choosing between the official, community and plugin servers.
- [execute_luau safe patterns](03%20execute_luau%20safe%20patterns.md): before writing any Luau to run through MCP.
- [execute_luau read-only probe library](04%20execute_luau%20read-only%20probe%20library.md): when you need facts about the live place.
- [Undoable edits with ChangeHistoryService recordings](05%20Undoable%20edits%20with%20ChangeHistoryService%20recordings.md): when making any Edit-mode write.
- [Script edits - multi_edit versus exact Source replacement](06%20Script%20edits%20-%20multi_edit%20versus%20exact%20Source%20replacement.md): when changing a script's text.
- [Play-mode testing with Client and Server datamodels](07%20Play-mode%20testing%20with%20Client%20and%20Server%20datamodels.md): when testing runtime behaviour.
- [Multi-client tests with StudioTestService](08%20Multi-client%20tests%20with%20StudioTestService.md): when a bug involves two players.
- [VirtualInput scripted combat input](09%20VirtualInput%20scripted%20combat%20input.md): when combo windows or UI clicks need exact timing.
- [screen_capture verification loop](10%20screen_capture%20verification%20loop.md): when making static visual claims.
- [StudioCaptureService plugin screenshots to a buffer](11%20StudioCaptureService%20plugin%20screenshots%20to%20a%20buffer.md): when a test should measure pixels inside Studio.
- [StreamingEnabled capture gotchas](12%20StreamingEnabled%20capture%20gotchas.md): when client captures or probes miss geometry.
- [Console and log capture](13%20Console%20and%20log%20capture.md): when collecting errors tied to an action.
- [SceneAnalysisService performance probes](14%20SceneAnalysisService%20performance%20probes.md): when a performance or memory claim needs numbers.
- [Studio command line - RunScript smoke tests and API dump](15%20Studio%20command%20line%20-%20RunScript%20smoke%20tests%20and%20API%20dump.md): when launching Studio, running headless scripts or dumping the API. It also corrects the `-placeId` gotcha.
- [Studio MCP subagents and built-in skills](16%20Studio%20MCP%20subagents%20and%20built-in%20skills.md): when delegating Studio investigations or using Roblox's built-in skills.
- [Studio MCP generation tools - when not to use them](68%20Studio%20MCP%20generation%20tools%20-%20when%20not%20to%20use%20them.md): when tempted by generate_mesh or inserting free models; the vetted catalog-hair insert.

## Installer pattern
- [Installer pattern anatomy - DRY_RUN anchors backups](17%20Installer%20pattern%20anatomy%20-%20DRY_RUN%20anchors%20backups.md): for any multi-script change.
- [Generating installers from Python build scripts](18%20Generating%20installers%20from%20Python%20build%20scripts.md): when building an installer (tested builder).
- [Anchor design for source patches](19%20Anchor%20design%20for%20source%20patches.md): when choosing the text a patch replaces (tested anchor finder).
- [Rollback scripts and backup provenance](20%20Rollback%20scripts%20and%20backup%20provenance.md): when writing the undo for an installer.
- [Local file server bridge recipe](21%20Local%20file%20server%20bridge%20recipe.md): when moving files between the PC and Studio (tested receiver).

## Toolchain (Rokit, Rojo, selene, StyLua, Lune, Wally, luau-lsp)
- [Rokit toolchain pinning recipe](22%20Rokit%20toolchain%20pinning%20recipe.md): when pinning or upgrading CLI tools.
- [Rojo build and serve for a partially managed SMASH](23%20Rojo%20build%20and%20serve%20for%20a%20partially%20managed%20SMASH.md): when considering Rojo for SMASH.
- [Rojo syncback - pull a saved place into files for diffing](24%20Rojo%20syncback%20-%20pull%20a%20saved%20place%20into%20files%20for%20diffing.md): when you need a full script snapshot (tested).
- [selene lint recipe](25%20selene%20lint%20recipe.md): when linting. Includes the snapshot baseline and the **SpiderCombat `wall` bug lead**.
- [StyLua format recipe](26%20StyLua%20format%20recipe.md): when formatting new code without breaking anchors.
- [Lune place-file scripting recipe](27%20Lune%20place-file%20scripting%20recipe.md): when auditing or transforming a place file offline.
- [Wally packages - when and how](28%20Wally%20packages%20-%20when%20and%20how.md): when a measured need calls for a package.
- [luau-lsp and rojo sourcemap for type checking](29%20luau-lsp%20and%20rojo%20sourcemap%20for%20type%20checking.md): when type-checking file-based code.
- [Offline script limits audit](30%20Offline%20script%20limits%20audit.md): when checking the char and local limits. Two live scripts are within about 13 locals of the limit.

## Open Cloud
- [Open Cloud API keys - scopes and hygiene](31%20Open%20Cloud%20API%20keys%20-%20scopes%20and%20hygiene.md): before any Open Cloud use; the key plan for the owner.
- [Open Cloud endpoint and scope table](32%20Open%20Cloud%20endpoint%20and%20scope%20table.md): when you need exact endpoints, scopes and rate limits (from the OpenAPI file).
- [Open Cloud Luau Execution recipe](33%20Open%20Cloud%20Luau%20Execution%20recipe.md): when running headless Luau tests or audits.
- [Place publishing API - test place only](34%20Place%20publishing%20API%20-%20test%20place%20only.md): when CI needs a fresh test place version.
- [Assets API upload recipe](35%20Assets%20API%20upload%20recipe.md): when uploading images, audio or models by script.
- [DataStores v2 read-first recipe](36%20DataStores%20v2%20read-first%20recipe.md): when answering support questions from saved data.
- [MessagingService publish for live ops](37%20MessagingService%20publish%20for%20live%20ops.md): when sending announcements to live servers.
- [Rate limits and long-running operation polling](38%20Rate%20limits%20and%20long-running%20operation%20polling.md): the shared, tested Python client.
- [Secrets Store and Engine Instance APIs - beta notes](39%20Secrets%20Store%20and%20Engine%20Instance%20APIs%20-%20beta%20notes.md): when someone proposes editing scripts through the web.

## Continuous integration
- [GitHub Actions lint and format workflow](40%20GitHub%20Actions%20lint%20and%20format%20workflow.md): a secret-free CI proposal.
- [GitHub Actions Luau Execution test job](41%20GitHub%20Actions%20Luau%20Execution%20test%20job.md): when CI should run tests inside Roblox.
- [jest-roblox-cli and Jest-Lua backends](42%20jest-roblox-cli%20and%20Jest-Lua%20backends.md): when choosing a test runner backend.

## Blender automation
- [Blender headless invocation recipe](43%20Blender%20headless%20invocation%20recipe.md): when running any Blender script. Note the E-core affinity.
- [bpy build script structure](44%20bpy%20build%20script%20structure.md): when modelling by script (the Skins327 kit pattern).
- [FBX export recipe for Roblox](45%20FBX%20export%20recipe%20for%20Roblox.md): when exporting meshes for Studio.
- [glTF and OBJ export alternatives](46%20glTF%20and%20OBJ%20export%20alternatives.md): when FBX isn't the right format.
- [Blender orthographic comparison renders](47%20Blender%20orthographic%20comparison%20renders.md): when comparing a model with references.
- [Turntable and silhouette renders](48%20Turntable%20and%20silhouette%20renders.md): when checking all angles and the primary read.
- [Manifests and truth files from Blender](49%20Manifests%20and%20truth%20files%20from%20Blender.md): when handing geometry to an installer.
- [Blender version and API drift gate](50%20Blender%20version%20and%20API%20drift%20gate.md): before trusting any Blender doc or extension.
- [Blender extensions candidates with version gates](61%20Blender%20extensions%20candidates%20with%20version%20gates.md): when someone suggests an add-on.

## Figma automation
- [Figma MCP session recipe](51%20Figma%20MCP%20session%20recipe.md): the call order for any Figma job.
- [Figma Plugin API clothing template builder](52%20Figma%20Plugin%20API%20clothing%20template%20builder.md): when making shirt or pants templates.
- [Figma components variants and variables for Theme089](53%20Figma%20components%20variants%20and%20variables%20for%20Theme089.md): when building UI components.
- [Figma to Roblox export pipeline](54%20Figma%20to%20Roblox%20export%20pipeline.md): when taking art from Figma to an asset id.
- [Third-party Roblox UI kits - reference only](55%20Third-party%20Roblox%20UI%20kits%20-%20reference%20only.md): when someone suggests a free UI kit.

## Image pipeline (Pillow, tested)
- [PIL clothing template validator and seam report](56%20PIL%20clothing%20template%20validator%20and%20seam%20report.md): before uploading clothing. Includes the first real run on Skins327.
- [PIL comparison sheet and diff metrics](57%20PIL%20comparison%20sheet%20and%20diff%20metrics.md): when comparing before and after or reference and candidate.
- [PIL flipbook sheet packer](58%20PIL%20flipbook%20sheet%20packer.md): when packing VFX flipbooks.
- [Capture change detection and contact sheets](59%20Capture%20change%20detection%20and%20contact%20sheets.md): when a loop must prove that something changed.

## More tools and method
- [MCP servers beyond track C - decisions](60%20MCP%20servers%20beyond%20track%20C%20-%20decisions.md): when someone proposes a new MCP server.
- [Audio loudness check recipe](62%20Audio%20loudness%20check%20recipe.md): when levelling SFX or voice lines.
- [Browsing MCP registry and awesome lists within budget](63%20Browsing%20MCP%20registry%20and%20awesome%20lists%20within%20budget.md): when scouting tools without spending searches.
- [Evidence receipt format for tool work](67%20Evidence%20receipt%20format%20for%20tool%20work.md): at the end of every tool change.

## Key findings
1. **The official Studio MCP has replaced old limitations.** Every call takes a `studio_id`. `execute_luau` targets Edit, Client or Server. There are player-input tools, a `subagent` and built-in `skill` playbooks. The vault's note that "MCP can't reach play DataModels" came from the community server, so test the official route before repeating it.
2. **New first-party test APIs:**
   - `StudioTestService` for scripted 1 to 8 client tests;
   - `VirtualInput` for hardware-equivalent input;
   - `StudioCaptureService` for pixel buffers (documented 2026-10-23);
   - `SceneAnalysisService` for memory and triangle numbers;
   - the Studio CLI `--task RunScript` with `--outputFile` and `--quitAfterExecution`.
3. **Rojo 7.7 `syncback`** turns an owner-saved place copy into a file snapshot without HTTP servers (tested on a fixture).
4. **The selene baseline on the live-code snapshot found a likely real bug.** In `ServerScriptService.SpiderCombat`, the `local wall = workspace:Raycast(...)` declaration sits after a `--` comment on the same line, so the claw flight never sees walls. Seven more undefined-variable hits need checking. All are filed in Open issues.
5. **The limits audit flags two scripts** (Cues135D, UniverseMenu) at about 187 simultaneously live locals against the 200 limit, so new installers must not add top-level locals there.
6. **Open Cloud facts from the OpenAPI file:**
   - Luau Execution creation is limited to **5 per minute per key owner**;
   - place publishing is BETA, 30 per minute;
   - the Roblox CI demo's poller stops early on QUEUED (fixed in the tested client).
7. **Most current Blender extensions need 5.x.** Blender 4.4 is installed, and the bundled MCP docs also describe a newer API, so a version gate is mandatory.

## Evidence limits and gaps
- **Searches:** 5 web searches were used. Discovery otherwise came from the creator-docs tree, `llms.txt`, the OpenAPI file, release redirects, raw READMEs, the Blender extensions index and a partial MCP registry listing. The GitHub REST API was rate-limited for the shared IP.
- **Not exercised:** none of the Studio, Blender or Figma recipes. The Open Cloud calls weren't made against Roblox (no key). Lune, Wally, luau-lsp and ffmpeg aren't installed.
- **Unresolved discrepancies:**
  - whether official `screen_capture` works in Play (the docs snapshot and the schema disagree);
  - the CI demo's scope name (`universe.places:write`) against the OpenAPI value (`universe-places:write`);
  - Luau Execution concurrency (the demo says 2 per universe, the current docs 10 per place).
- **Community items are leads:** jest-roblox-cli, WEPPY, loudcheck and the UI kits.
