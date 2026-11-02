---
title: "Client heap pass 322"
tags: [development, performance, audit]
date: 2026-10-22
status: done-pending-play-check
implementation: true
---

# Client heap pass 322 (2026-10-22)

Related: [Memory audit 322](Memory%20audit%20322.md) · [Discipline index](INDEX.md) · [Cold and warm load comparisons](Cold%20and%20warm%20load%20comparisons.md)

## Why

A Studio Play reading showed the client Lua heap at about 1,545 MB (Studio shares one process between server and client, so this is approximate). Textures (136 MB) and meshes (36 MB) were fine. The Lua heap was the problem. The owner asked for "the biggest greatest optimization ever seen". This pass measured what every client loads from ReplicatedStorage, made the heavy parts load only when they are needed, and re-measured. Nothing was saved or published, and Play was never started by this pass.

## Method (Edit mode only)

- **Require graph.** Every script's source (RS, ReplicatedFirst, StarterPlayer, SSS and ServerStorage outside UltimateBackups) was exported to disk and parsed. Edges come from `require(...)` and `pcall(require, ...)`, with relative paths resolved. Dynamic requires were resolved by hand: the `need("X")` list in UltimateClient101, the name lists in RosterMotion, HeroCatalog084, FX135Client and Duel170Kit, `script:WaitForChild("Part"..i)` chunks, WeaponVisuals175's loop over GothamMeshes175, and BlenderMotion174's per-hero `data(hero)`. A small tokenizer marks each require as **boot** (module top level, top-level loops, or `task.spawn` bodies) or **lazy** (inside a function).
- **Client entry points.** ReplicatedFirst.LoadingScreen310 plus the 62 enabled LocalScripts in StarterPlayerScripts (StarterCharacter.Animate is disabled; StarterGui and StarterPack hold no scripts).
- **Decoded heap.** Each self-contained module tree was cloned into a nil-parented Folder and the clone was required between `collectgarbage("count")` readings, twice. The first require includes loading the bytecode (the "first load" peak). The second reuses Studio's cached bytecode, so it shows only the decoded result (retained for data modules). Roblox gives no full GC, so passes that a GC cycle interrupted (negative numbers) were repeated. Unit costs measured the same way: a CFrame is 64 B, an empty table 48 B, and an array slot 16 B. For code modules the loaded bytecode stays alive with their functions, so their retained cost is the first-load figure. Modules that could not be measured in isolation are estimated at 4.5 x source (code, calibrated on the Cues135 / Stage / FX measurements) or 3 x source (data). **71% of the "before" boot heap below is measured directly; the rest is estimated.**

## Results

| Metric | Before | After |
|---|---|---|
| ModuleScripts in ReplicatedStorage (every client downloads them) | 1,419 | 799 |
| Module source in ReplicatedStorage | 61.4 MB | 31.6 MB |
| Modules required at client boot | 973 | 165 |
| Module source required at client boot | 40.65 MB | 5.50 MB |
| Decoded Lua heap of the boot requires, retained | ~153 MB | ~26 MB |
| Decoded Lua heap of the boot requires, first-load peak | ~214 MB | ~27 MB |

What a hero costs now, once that hero is in the server: its ultimate data (for example Venom 4.9 MB retained, 7.8 MB while loading) plus its director, FX and stage code (a few hundred KB). Before, every client paid that for all 44 cinematic heroes and the 15 legacy directors at boot.

### Per module (biggest first)

| Module (tree) | Source KB | Decoded heap KB (retained / first load) | Boot before | Boot after | Who needs it, and when |
|---|---|---|---|---|---|
| BlenderClips177 (140 heroes) | 10101 | per hero seen: ~390 KB retained before, ~320 KB after (flat frames); decode garbage ~650 KB -> ~60 KB | no (lazy) | no (lazy) | BlenderMotion174, per hero on first appearance (already lazy; decode made compact in 322h) |
| BlenderClips178 (141 heroes) | 4725 | per hero seen, similar order (not changed: LocomotionMotion178 is off limits) | no (lazy) | no (lazy) | LocomotionMotion178 per hero + UniverseMenu pose preview (already lazy) |
| GothamMeshes175 | 4878 | 6166 / 11211 | yes | no (lazy) | WeaponVisuals175 at boot (all 199) for 11 weapon meshes. Now: 11 weapon modules stay, 188 map modules stream with Gotham |
| Lantern253Data | 1317 | 5921 / 9269 | yes | OnDemand310 | GreenLantern ultimate cinematic only (director -> choreography). Now in OnDemand310, streams with GreenLantern |
| Magneto278Data | 1506 | 4873 / 7754 | yes | OnDemand310 | Magneto ultimate cinematic only (director -> choreography). Now in OnDemand310, streams with Magneto |
| Venom273Data | 1646 | 4861 / 7847 | yes | OnDemand310 | Venom ultimate cinematic only (director -> choreography). Now in OnDemand310, streams with Venom |
| Joker261Data | 968 | 4425 / 6626 | yes | OnDemand310 | Joker ultimate cinematic only (director -> choreography). Now in OnDemand310, streams with Joker |
| DoctorOctopus275Data | 1176 | 4053 / 6485 | yes | OnDemand310 | DoctorOctopus ultimate cinematic only (director -> choreography). Now in OnDemand310, streams with DoctorOctopus |
| Arrow262Data | 818 | 3443 / 5251 | yes | OnDemand310 | GreenArrow ultimate cinematic only (director -> choreography). Now in OnDemand310, streams with GreenArrow |
| GothamLayout175 | 1218 | 3272 / 5244 | yes | no (lazy) | GothamGeometry175 at boot (via WeaponVisuals175 + GothamClient175). Now: Gotham map build only |
| PrimeData184 | 936 | 3044 / 4874 | yes | OnDemand310 | SuperboyPrime ultimate cinematic only (director -> choreography). Now in OnDemand310, streams with SuperboyPrime |
| DoctorStrange272Data | 637 | 2746 / 4229 | yes | OnDemand310 | DoctorStrange ultimate cinematic only (director -> choreography). Now in OnDemand310, streams with DoctorStrange |
| GhostRider276Data | 712 | 2626 / 4353 | yes | OnDemand310 | GhostRider ultimate cinematic only (director -> choreography). Now in OnDemand310, streams with GhostRider |
| Sonic280Data | 523 | 2535 / 3947 | yes | OnDemand310 | Sonic ultimate cinematic only (director -> choreography). Now in OnDemand310, streams with Sonic |
| WonderWoman266Data | 681 | 2463 / 4241 | yes | OnDemand310 | WonderWoman ultimate cinematic only (director -> choreography). Now in OnDemand310, streams with WonderWoman |
| BlueBeetle282Data | 591 | 2444 / 3791 | yes | OnDemand310 | BlueBeetle ultimate cinematic only (director -> choreography). Now in OnDemand310, streams with BlueBeetle |
| Vader264Data | 643 | 2429 / 4111 | yes | OnDemand310 | DarthVader ultimate cinematic only (director -> choreography). Now in OnDemand310, streams with DarthVader |
| IronMan265Data | 578 | 2421 / 3849 | yes | OnDemand310 | IronMan ultimate cinematic only (director -> choreography). Now in OnDemand310, streams with IronMan |
| Cyborg277Data | 544 | 2323 / 3644 | yes | OnDemand310 | Cyborg ultimate cinematic only (director -> choreography). Now in OnDemand310, streams with Cyborg |
| ScarletWitch274Data | 452 | 2270 / 3612 | yes | OnDemand310 | ScarletWitch ultimate cinematic only (director -> choreography). Now in OnDemand310, streams with ScarletWitch |
| Batman257Data | 541 | 2217 / 3642 | yes | OnDemand310 | Batman ultimate cinematic only (director -> choreography). Now in OnDemand310, streams with Batman |
| Death259Data | 457 | 2209 / 3496 | yes | OnDemand310 | Deathstroke ultimate cinematic only (director -> choreography). Now in OnDemand310, streams with Deathstroke |
| Thor267Data | 460 | 1879 / 3184 | yes | OnDemand310 | Thor ultimate cinematic only (director -> choreography). Now in OnDemand310, streams with Thor |
| AtrocitusData188 | 571 | 1854 / 2970 | yes | OnDemand310 | Atrocitus ultimate cinematic only (director -> choreography). Now in OnDemand310, streams with Atrocitus |
| SpiderData197 | 565 | 1854 / 1854 | yes | OnDemand310 | SpiderMan (fallback) ultimate cinematic only (director -> choreography). Now in OnDemand310, streams with SpiderMan |
| CaptainAmerica269Data | 463 | 1840 / 3100 | yes | OnDemand310 | CaptainAmerica ultimate cinematic only (director -> choreography). Now in OnDemand310, streams with CaptainAmerica |
| Hulk268Data | 420 | 1826 / 3050 | yes | OnDemand310 | Hulk ultimate cinematic only (director -> choreography). Now in OnDemand310, streams with Hulk |
| Bane260Data | 417 | 1746 / 2908 | yes | OnDemand310 | Bane ultimate cinematic only (director -> choreography). Now in OnDemand310, streams with Bane |
| BlackPanther271Data | 398 | 1732 / 2139 | yes | OnDemand310 | BlackPanther ultimate cinematic only (director -> choreography). Now in OnDemand310, streams with BlackPanther |
| AntMan258Data | 450 | 1690 / 2832 | yes | OnDemand310 | AntMan ultimate cinematic only (director -> choreography). Now in OnDemand310, streams with AntMan |
| Goku263Data | 426 | 1675 / 2799 | yes | OnDemand310 | Goku ultimate cinematic only (director -> choreography). Now in OnDemand310, streams with Goku |
| Wolverine270Data | 403 | 1648 / 2853 | yes | OnDemand310 | Wolverine ultimate cinematic only (director -> choreography). Now in OnDemand310, streams with Wolverine |
| Spider255Data | 453 | 1637 / 2856 | yes | OnDemand310 | SpiderMan (fallback) ultimate cinematic only (director -> choreography). Now in OnDemand310, streams with SpiderMan |
| Superman256Data | 409 | 1630 / 2810 | yes | OnDemand310 | Superman ultimate cinematic only (director -> choreography). Now in OnDemand310, streams with Superman |
| Invincible279Data | 374 | 1517 / 2427 | yes | OnDemand310 | Invincible ultimate cinematic only (director -> choreography). Now in OnDemand310, streams with Invincible |
| GojoData315 | 339 | 1382 / 2127 | yes | OnDemand310 | Gojo ultimate cinematic only (director -> choreography). Now in OnDemand310, streams with Gojo |
| Flash254Data | 307 | 1229 / 2016 | yes | OnDemand310 | Flash ultimate cinematic only (director -> choreography). Now in OnDemand310, streams with Flash |
| DuelCatalog158 | 491 | 1198 / 2417 | yes | yes | Duel/Campaign clients at boot (modes unreleased; unchanged) |
| SpiderData316 | 310 | 1177 / 1942 | yes | OnDemand310 | SpiderMan (fallback) ultimate cinematic only (director -> choreography). Now in OnDemand310, streams with SpiderMan |
| SukunaData314 | 256 | 1090 / 1629 | yes | OnDemand310 | Sukuna ultimate cinematic only (director -> choreography). Now in OnDemand310, streams with Sukuna |
| AangData188 | 524 | 1061 / 1061 | yes | OnDemand310 | Aang ultimate cinematic only (director -> choreography). Now in OnDemand310, streams with Aang |
| AshData188 | 477 | 1061 / 1993 | yes | OnDemand310 | AshKetchum ultimate cinematic only (director -> choreography). Now in OnDemand310, streams with AshKetchum |
| AquamanData188 | 483 | 1061 / 2006 | yes | OnDemand310 | Aquaman ultimate cinematic only (director -> choreography). Now in OnDemand310, streams with Aquaman |
| Cues135K | 170 | 1002 / 1002 | yes | yes | FX135Client at boot: reworked heroes' ability effects (unchanged) |
| EmitModule | 220 | 990 / 990 (est.) | yes | yes | VFX package, boot (unchanged) |
| SpiderData319 | 248 | 958 / 1611 | yes | OnDemand310 | SpiderMan ultimate cinematic only (director -> choreography). Now in OnDemand310, streams with SpiderMan |
| 402 other boot module trees (directors, FX, stages, motion, UI) | 11064 | 50197 / 50559 (mostly est.) | yes | 145 still boot | code; directors now lazy |
## Changes (biggest wins first)

1. **Cinematic directors load on demand** (`SPS.UltimateClient101`). It used to require all 62 director modules at boot, 47 through `need()` and 15 legacy ones, and each director pulls in its choreography and multi-MB data. Now `directorFor(hero)` resolves them on first use, in the same order as before: the v132 chain, then Thanos, then the legacy director, then Superman104. An Edit harness compared the old and new selection for 72 heroes (all released heroes, every cinematic hero, and heroes without a cinematic): **0 differences**. Directors are **prefetched** one hero at a time, in the background, for every hero the server has seen. The list comes from the new attribute `Heroes322` on `RS.SpiderCombat.AssetStreaming310`, which the server writes in `M.watch` (players and bots), so an ultimate does not wait for a load. The ultimate's own existing `AS310.await(hero,3)` covers the just-equipped race.
2. **Per-hero ultimate data streams with the hero** (`AssetStreaming310.Data322`). 39 `*Data` modules (23.5 MB of source) moved from RS.SpiderCombat to `ServerStorage.OnDemand310` and were added to their hero's `M.Folders` key. A reference search showed each one is required only by its own hero's choreography, with no server use and no cross-hero use (checked transitively for all 44 heroes). Each moved module carries the attribute `From322`.
3. **Unreleased Gotham no longer loads at boot.**
   - `SPS.WeaponVisuals175` now lists its 11 weapon mesh ids itself (Batarang x2, Katana x3, SaberHilt x4, TacticalRifle x2) and requires `GothamGeometry175` the first time one of those weapons is seen. Before, at boot, it required the geometry module, the 1.2 MB layout and all 199 GothamMeshes175 modules (11.2 MB of heap on load).
   - `GothamGeometry175` reads the layout through a proxy. The four small tables that weapon templates use come from the new `RS.SpiderCombat.GothamLayoutLite322` (4 KB, generated from the layout). The full layout loads only for map fields. Test: all 11 weapon templates were built with the old full layout and with the lite one (no full layout in the rig), and every property, attribute and child count was identical. The lite tables are deep-equal to the layout's. Cost of the first weapon now: 0.9 MB on load, against 16.8 MB before.
   - `SPS.GothamClient175` waits until `workspace.GothamCity` exists. SSS.ReleaseMaps192 removes it from live servers, so a public client never decodes Gotham or builds the 208 rain beams it used to update every frame.
   - The 188 non-weapon GothamMeshes175 modules (4.7 MB) moved into `ServerStorage.OnDemand310.GothamMeshes179`, which already streams in when the Gotham map is placed; `src310` looks there first. Each carries `From322`.
4. **Dead modules** moved to `ServerStorage.UnusedRS322`: 31 trees, 46 modules, 1.62 MB. Proof: no live client or server require reaches them, and every textual mention comes only from other dead modules or Edit-time installers (SSS.UpdateNNN, Ultimate101Update132). The list: Lantern251Data (13 modules), Flash250Data (4), LanternDirector251, LanternChoreography251, LanternFX251, LanternStage251, FlashDirector250, FlashChoreography250, FlashFX250, FlashStage250, LanternDirector110, LanternChoreography110, LanternFX110, FlashDirector112, FlashChoreography112, FlashFX112, FlashStage112, SpiderDirector121, SpiderChoreography121, SpiderStage121, SpiderFX121, SpiderDirector122, SpiderChoreography122, SpiderStage122, SpiderDirector132, SpiderStage132, GothamArena175 (the RS copy; the server uses SSS.GothamArena175), MetroScreenArt186, AerialPoseTrack, SupermanPunchTrack, UIAudit310.
5. **Compact clip storage** (`RS.SpiderCombat.BlenderMotion174`). Decoded clips are one flat CFrame array per clip, with no per-frame row table and no temporary table per CFrame. Compared on all 140 heroes (every clip, combo and ability, at 7 sample points): about 100,000 poses, 0 mismatches. Allocation during decode fell from 1,557 to 553 B per frame, and retained memory from about 584 to 480 B per frame. There is no extra CPU cost (no CFrames are built while sampling).
6. **Checked and unchanged.** BlenderClips177 and BlenderClips178 were already decoded lazily per hero (`data(hero)` caches), so step (c) needed no change. LocomotionMotion178 and LocoPack322 were not touched.

## Kill switches (attributes, set in Edit)

| Switch | Where | Effect when set to false |
|---|---|---|
| `LazyHeroData322` | RS.SpiderCombat.AssetStreaming310 | The server moves the 39 data modules back into RS at boot, and UltimateClient101 loads every director at boot (exactly as before). |
| `LazyGotham322` | SPS.WeaponVisuals175 | The geometry module plus the GothamMeshes175 loop run at boot again. |
| `LazyGotham322` | SPS.GothamClient175 | Starts at once, as before. |
| `LazyLayout322` | RS.SpiderCombat.GothamGeometry175 | Full layout required at module load, as before. |
| `M.Enabled` (existing) | AssetStreaming310 | Everything in OnDemand310 back in RS at boot. |

**Full revert:** every edited script has a copy in `ServerStorage.UltimateBackups.<Name>_pre322h`, and the before and after sources are in `RobloxGames/StudioBackups322`. Edited scripts: AssetStreaming310, AssetStreaming310Server, UltimateClient101, GothamGeometry175, WeaponVisuals175, GothamClient175, BlenderMotion174. To undo a move, put each module that carries a `From322` attribute back at the path that attribute names.

**Edit previews:** SpiderUltPreview316/319, GojoUltPreview315 and SukunaPreview314 look their data up in RS.SpiderCombat. Before using one in Edit, borrow that hero's data, then return it afterwards: `for _,n in require(game.ReplicatedStorage.SpiderCombat.AssetStreaming310).Data322.SpiderMan do game.ServerStorage.OnDemand310[n].Parent=game.ReplicatedStorage.SpiderCombat end`.

## Play check (lead)

- Ultimates as caster, as target and as a spectator: SpiderMan (v319), Venom, Magneto, GreenLantern (legacy LanternDirector253), Flash (FlashDirector254), Batman, Superman, Thanos, Kratos (legacy, no data), Gojo, Deathstroke and Sukuna (exclusive). Include a bot ultimate, and an ultimate fired right after switching hero.
- Weapons: Batman's batarang, Darth Vader's saber, Deathstroke's katana and sniper, Rick Grimes's rifle, Deadpool's or Leonardo's katana.
- Maps: Metropolis and Sunfall Village as normal, plus one staff pick of Gotham (map visuals, rain).
- Output: no "Infinite yield ... Data", no "[Ultimate101] ... unavailable", no "Weapon175:" warnings.
- Numbers: client F9 Memory, LuaHeap and PlaceMemory, against the 1,545 MB reading. `ReplicatedStorage.SpiderCombat.AssetStreaming310:GetAttribute("Heroes322")` lists the heroes seen in the server.

## Next candidates (not done)

- **Cues135A to Cues135O:** about 12.6 MB of loaded bytecode at boot (FX135Client). This is the biggest item left. Loading it per hero needs maps from cue name, watch attribute and hero to batch, and re-hooking characters already in the game. Not behaviour-identical without that work.
- **DuelCatalog158:** 1.2 MB retained and 2.4 MB on load, required at boot by four duel and campaign clients while those modes are unreleased.
- **BlenderClips177 and BlenderClips178:** 14.8 MB of source that every client downloads. They are needed per visible hero and for the menu pose preview, so they stay.
