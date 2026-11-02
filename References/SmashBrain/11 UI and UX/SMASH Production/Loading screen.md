---
title: Loading screen
tags: [ui, loading, performance]
date: 2026-10-24
---
# Loading screen

## Current behavior — 325, 2026-10-24

The owner requests a substantially faster join and a properly loaded first view even after Skip. Live implementation is `ReplicatedFirst.LoadingScreen310`, preserving the current 321 circuit-board and lightning-bolt artwork. Older LoadingScreen182 / Inked Steel descriptions below are historical.

- Preload the actual lobby, current character, visible interface and lighting. Hidden menu trees, all-hero previews and the arena sweep no longer block entry.
- `ReplicatedFirst.AssetPreloader325` deduplicates supported visual assets in batches of up to 24 with six concurrent workers. Completion uses real callbacks; no eight-second timeout is counted as success. Failed batches retry individual assets, then offer Retry. A long-pending request shows a stalled-connection message.
- Skip immediately records the request, keeps the curtain up for essentials, then shortens the exit animation. It never drops in-flight requests.
- The first view requires the lobby floor/structure, all twelve display slots and their completed statues, a grounded current character, visible UI, completed essential requests and a short stable render interval.
- `UniverseRounds` builds the twelve lobby heroes before hidden roster and skin previews. Each finished statue advertises `VisualParts325`; the client checks its replicated part count. This fixed empty plinths observed in an intermediate first-reveal test.
- Late lobby additions trigger another scan. Character replacement retires old-only asset requirements, retains shared dependencies and transfers/releases the temporary root hold.
- `JoinVisualReady325` is set only after the curtain is destroyed. UltimateClient101's optional stage/module warmup waits for it.
- `MapLoadClient179` starts only after lobby reveal when Queued/InMatch is true, uses one worker for the current generation, cancels stale collection, and reports completed supported visuals. The server's pre-existing 60-second map timeout remains.

## Material manifest and maintenance

`ReplicatedFirst.LobbyManifest325` contains 83 unique lobby PBR source-image IDs and structural minima (HallOfJustice 191 parts, HoJCollision 764, DisplaySlots 12). Regenerate these after changing lobby geometry/materials. SurfaceAppearance itself is not supported by PreloadAsync; warming its source images does not certify processed texture-pack GPU readiness. Keep visual first-reveal checks.

Official references: [ContentProvider](https://create.roblox.com/docs/reference/engine/classes/ContentProvider), [performance guidance](https://create.roblox.com/docs/performance-optimization/improve).

## Evidence — 2026-10-24

Connected place 123183928199368. All measurements are local Studio with an already warm cache, not a cold published-client guarantee.

- Baseline recorded roughly 9.2 seconds across its world/essential/arena phases (481 essentials plus 1,222 arena entries); this excludes its earlier game.Loaded wait. The engine still had 61 queued requests while the old screen said 100%. The new timer starts before its queue work, so these are diagnostic timings rather than a controlled cold-join benchmark.
- Final normal run: 7.29 seconds ready, 7.96 seconds fully revealed, 413/413 required jobs successful, zero failed, all 12 statues present. First-reveal capture `CompleteGallery325FirstReveal` inspected in this chat.
- Immediate Skip with a 15-second delayed essential batch: curtain stayed up with 24 pending; revealed after all 413 completed.
- Final immediate Skip plus respawn during a 12-second delayed batch: replaced character removed, 413/413 successful, 12 statues, 12.86 seconds ready / 13.13 revealed, root released.
- Controlled queue checks passed: 60 unique jobs added twice used three batches with peak two workers; pending work was never counted complete; failed callback then successful Retry; stale character scope retirement preserved shared lobby requirements.
- Generation test passed: incomplete map 900001 superseded by 900002, exactly one report for 900002 despite repeated queue signals.
- Post-reveal movement: 9.30 studs, unanchored, curtain gone. Six modified/new scripts compile.
- Local source snapshots and machine-readable evidence: `C:/Users/hayks/OneDrive/Documents/ChatGPT/Roblox Studio/loading-fix-2026-10-24/`, `validation.json`.

## Remaining limits and rollback

Cold network/mobile/low-end GPU tests remain unverified. Existing large-world startup CPU/memory costs and unrelated invalid audio/cinematic references remain; this pass did not change world streaming modes or preload all hero meshes. Permanently unavailable essential assets show Retry rather than a false READY; repair references if the failure diagnostics identify one.

Backups: `ServerStorage.UltimateBackups` contains LoadingScreen310, MapLoadClient179, UltimateClient101 and UniverseRounds with suffix `_pre325Loading20261024`. New modules are AssetPreloader325 and LobbyManifest325. Studio is back in Edit; no automatic save or publish.

## Earlier history

- 182: initial loading screen; 189: Skip added.
- 192/192b: prioritized lobby/UI, hardcoded image lists, timed batches and background loading.
- 225 (2026-10-12): historical Inked Steel loading layout.
- 310/321: current circuit-board artwork and Figma lightning bolt; preserved by 325.

Related: [Menus and UI](Menus%20and%20UI.md), [Map placement and loading](../../06%20Maps%20and%20Worlds/SMASH%20Maps/Map%20placement%20and%20loading.md), [Game overview](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/INDEX.md)
