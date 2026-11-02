> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# graphify setup 2026-10-17

Knowledge graph of the UFO for Eggs code + design notes, so agents query instead of reading big files.

## What was built
- Graph: `C:\Users\<user>\Notes\Roblox\.tools\UFOForEggs\graphify-out\` (graph.json, GRAPH_REPORT.md). Git-ignored (`graphify-out/` line in `.gitignore`, committed alone as b896331).
- Corpus: 37 .luau files (incl. local\run_tests.luau) + CONTRACT.md + AGENT_BRIEF.md + 51 vault notes in `UFO for Eggs\` (MASTER_PROMPT_FULL.md and images skipped). Size: 3234 nodes, 18804 edges, 64 communities.
- Why a custom extractor: graphify's built-in parser is Lua, not Luau, and choked on typed Luau (21 of 38 files had syntax errors, `F.addPendingEgg` was not even extracted). `local\graphify_luau.py` does the structural pass (functions, call edges, `C.X`-style refs, quoted state/kind names, doc headings -> mentions of code symbols) with no LLM, then uses graphify's own build/cluster/report/export. Docs are linked by deterministic symbol mentions, not LLM semantic extraction (saves usage).
- Refresh after big changes (replaces `graphify update`, which would overwrite the graph with the broken Lua parse): `$env:PYTHONIOENCODING="utf-8"; & "$env:APPDATA\uv\tools\graphifyy\Scripts\python.exe" local\graphify_luau.py` from `.tools\UFOForEggs` (about 20 s).
- Run all commands from `C:\Users\<user>\Notes\Roblox\.tools\UFOForEggs` with `PYTHONIOENCODING=utf-8`.

## Tests
`graphify query "<natural language>"` is a fuzzy BFS capped at ~2000 tokens, so it floods on common words. `graphify explain "<exact symbol>"` is the precise tool: it lists every caller/callee/file with file:line. Use query to find the symbol name, explain to get the answer.

### what calls F.addPendingEgg

```
graphify query "what calls F.addPendingEgg"
Graph: graphify-out/graph.json (3234 nodes) | Traversal: BFS depth=2 | Start: ['F.addPendingEgg', 'Plug-in seams (cross-plug-in calls go through F, set at load, called at runtime only)'] | Context: ca

[!] TRUNCATED: showing 67 of 161 nodes (~2000-token budget). The answer may be among the 94 cut nodes — raise the token budget (CLI: --budget) or narrow the query (e.g. context_filter=['call'], or g

NODE F.addPendingEgg [src=UfoPlotServer.luau loc=L556 community=UfoPlotServer + UfoConfig]
NODE Plug-in seams (cross-plug-in calls go through F, set at load, called at runtime only) [src=CONTRACT.md loc=L203 community=UfoRunServer + UfoSim]
NODE F.push [src=UfoPlotServer.luau loc=L1846 community=UfoServer + UfoShopServer]
NODE F.now [src=UfoServer.luau loc=L70 community=UfoPlotServer + UfoClient]
NODE F.toast [src=UfoServer.luau loc=L73 community=UfoServer + UfoShopServer]
...
graphify explain "F.addPendingEgg"
Node: F.addPendingEgg
  ID:        fn_ufoplotserver_luau_556_f_addpendingegg
  Source:    UfoPlotServer.luau L556
  Type:      code
  Community: UfoPlotServer + UfoConfig
  Degree:    28

Connections (28):
  --> Egg [references] [EXTRACTED] UfoPlotServer.luau:L563
  <-- UfoPlotServer.luau [contains] [EXTRACTED] UfoPlotServer.luau:L556
  <-- P.rewardTests [calls] [EXTRACTED] UfoPlotServer.luau:L1980
  --> Plot [references] [EXTRACTED] UfoPlotServer.luau:L567
  <-- P.growthTests [calls] [EXTRACTED] UfoPlotServer.luau:L1560
  --> Growing [references] [EXTRACTED] UfoPlotServer.luau:L564
  <-- F.selftests.Plot [calls] [EXTRACTED] UfoPlotServer.luau:L2102
  --> F.push [calls] [EXTRACTED] UfoPlotServer.luau:L573
  <-- F.give [calls] [EXTRACTED] UfoPlotServer.luau:L1109
  --> F.now [calls] [EXTRACTED] UfoPlotServer.luau:L568
  --> F.toast [calls] [INFERRED] UfoPlotServer.luau:L572
  --> F.toast [calls] [INFERRED] UfoPlotServer.luau:L572
  --> F.toast [calls] [INFERRED] UfoPlotServer.luau:L572
  ... and 8 more
  Grouped by file:
    --> UfoPlotServer.luau: 5 connections
    <-- UfoPlotServer.luau: 2 connections
```

### which files handle the Escaping state

```
graphify query "which files handle the Escaping state"
Graph: graphify-out/graph.json (3234 nodes) | Traversal: BFS depth=2 | Start: ['Escaping', 'State', 'Files and where they install (Install.luau does it; compile-checks everything first)'] | 1026 nodes

[!] TRUNCATED: showing 56 of 1026 nodes (~2000-token budget). The answer may be among the 970 cut nodes — raise the token budget (CLI: --budget) or narrow the query (e.g. context_filter=['call'], or

NODE Escaping [src=(concept) loc=- community=UfoRunServer + UfoSim]
NODE State [src=(concept) loc=- community=Juice Spec 2026-10-16 + UfoConfig]
NODE Files and where they install (Install.luau does it; compile-checks everything first) [src=CONTRACT.md loc=L16 community=Juice Spec 2026-10-16 + UfoConfig]
NODE UfoConfig.luau [src=UfoConfig.luau loc=L1 community=UfoConfig + ASSET_REQUESTS]
NODE UfoUI.luau [src=UfoUI.luau loc=L1 community=UfoUI + UfoHud]
...
graphify explain "Escaping"
Node: Escaping
  ID:        con_escaping
  Source:    (concept) -
  Type:      code
  Community: UfoRunServer + UfoSim
  Degree:    42

Connections (42):
  <-- UfoConfig.luau [references] [EXTRACTED] UfoConfig.luau:L631
  <-- UfoPlot.luau [references] [EXTRACTED] UfoPlot.luau:L812
  <-- UfoRun.luau [references] [EXTRACTED] UfoRun.luau:L778
  <-- UfoRunServer.luau [references] [EXTRACTED] UfoRunServer.luau:L23
  <-- F.selftests.Run [references] [EXTRACTED] UfoRunServer.luau:L1139
  <-- simSuite [references] [EXTRACTED] local/run_tests.luau:L416
  <-- UfoSim.luau [references] [EXTRACTED] UfoSim.luau:L16
  <-- R.succeed [references] [EXTRACTED] UfoRunServer.luau:L338
  <-- F.selftests.Guardian [references] [EXTRACTED] UfoGuardianServer.luau:L198
  <-- UfoEscape.luau [references] [EXTRACTED] UfoEscape.luau:L78
  <-- UfoGuardianServer.luau [references] [EXTRACTED] UfoGuardianServer.luau:L8
  ... and 22 more
  Grouped by file:
    <-- UfoRunServer.luau: 8 connections
    <-- UfoGuardianServer.luau: 2 connections
    <-- UfoRun.luau: 2 connections
    <-- local/run_tests.luau: 2 connections
    <-- UfoClient.luau: 1 connection
    <-- UfoRebirthServer.luau: 1 connection
```

### where is C.SFX used

```
graphify query "where is C.SFX used"
Graph: graphify-out/graph.json (3234 nodes) | Traversal: BFS depth=2 | Start: ['sfx'] | 2 nodes found

NODE sfx [src=UfoConfig.luau loc=L787 community=UfoConfig + ASSET_REQUESTS]
NODE UfoConfig.luau [src=UfoConfig.luau loc=L1 community=UfoConfig + ASSET_REQUESTS]
EDGE UfoConfig.luau --contains [EXTRACTED context=contains]--> sfx at=UfoConfig.luau:L787
...
graphify explain "C.SFX"
Node: C.SFX
  ID:        ref_c_sfx
  Source:    UfoConfig.luau L792
  Type:      code
  Community: Juice Spec 2026-10-16 + UfoConfig
  Degree:    11

Connections (11):
  <-- UfoConfig.luau [references] [EXTRACTED] UfoConfig.luau:L792
  <-- configGSuite [references] [EXTRACTED] local/run_tests.luau:L1165
  <-- entry [references] [EXTRACTED] UfoUI.luau:L262
```

## Verdicts
- addPendingEgg: CORRECT. Callers (explain): P.rewardTests, P.growthTests, F.selftests.Plot, F.give, P.tutorialReward, F.testCmds.egg (all UfoPlotServer.luau) - matches `grep F.addPendingEgg`.
- Escaping: CORRECT. Code files: UfoConfig, UfoPlot, UfoRun, UfoRunServer, UfoSim, UfoEscape, UfoGuardianServer, UfoClient, UfoRebirthServer, local\run_tests.luau (plus CONTRACT.md and vault notes). The plain `query` for this one floods (1000+ nodes) - use explain.
- C.SFX: CORRECT. Real code users: UfoConfig.luau L792 (definition), UfoUI.luau L262 (`entry`), local\run_tests.luau (`configGSuite`); other hits are comments. Matches grep.
- Limits: calls resolve by dotted name (`F.x`, `P.x`), so same-named functions in several files are linked to all (marked INFERRED); `obj:method()` calls and calls through renamed aliases are not tracked; concept nodes ("Run", "Egg") are generic names, ignore them.
