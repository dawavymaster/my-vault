> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Catch a Crab Implementation Plan

> Executed natively by Claude in the Catch a Crab chat (owner said "go ahead" 2026-10-04). Checkbox per task.

**Goal:** ship Catch a Crab 🦀 per the spec, one publishable step at a time.
**Architecture:** Build a Nest's proven shape: shared `CrabConfig` ModuleScript (numbers + shapes), one `CrabServer` Script (state, saving, validation), client split into ModuleScripts from day one, world rebuilt by `CrabWorldBuilder.luau`.
**Tech:** Luau, Roblox Studio MCP, files in `.tools/CatchACrab/`, installed in Edit mode via HttpService GetAsync from `python -m http.server 8766`.
**Spec:** [[Plans/2026-10-04-catch-a-crab-design]]

Place 130687795450001, universe 10769369771, group Swoozy Games 33045014, 8 players. Studio window title word: "Catch A Crab".

## Global Constraints
- Kid words, FredokaOne, Studs MaterialVariant (Plastic), faint UI studs, Free Icon Pack v3.1 1st Outline 256px icons, no z-fighting/overlap.
- Server-authoritative; admins `C.Admins = {[3744109040]=true, [352164159]="B13"}` + `SERVER_ADMINS` in CrabServer.
- Studio names: `CatchACrab_Studio_v1` (DataStore), `_Studio` suffix for MemoryStore/Messaging.
- HttpEnabled false before every publish. Never change privacy.
- Client Source < 200k chars; < 200 top-level locals per script.
- Devices: PC, iphone_14, iphone_16_pro_max, ipad_9th_generation.

## Review Focus
- Player leaves mid-grab / mid-save -> no lost crab, no dupe (server adds crab once, session lock).
- Bucket full with a worse crab -> sold, never blocks.
- Two players' plots: a player can never grab crabs from another plot (crabs are per player + distance check).
- Rejoin restores bucket, crabs, zones, rebirth; a new plot is assigned (plot index may change).
- Phone: grab prompt reachable, nothing under joystick/top bar.

---

### Task 1: Map (World builder)
Files: `.tools/CatchACrab/CrabWorldBuilder.luau`
Layout (axis aligned so the checker lines up): hub strip x -40..40, z -132..132 (spawn at z 30, King Crab rock at z -100). Plots: 4 per side at z = -96, -32, 32, 96, width 56 (8-stud rock dividers). Side +x: beach x 40..80, ocean x 80..280 (5 zones x 40). Side -x mirrored.
Contract: `World.Plots.Plot1..8 { Beach, Hut{Counter}, Dock, Ocean{Zone1..5{Floor, Gate, Sign}}, SpawnPoint, OwnerSign }` with attributes `Side` (+1/-1), `Index`.
Water: see-through non-collide surface at y -0.2; zone floors step down -1.0, -1.6, -2.2, -2.8, -3.4 (wading, never swimming).
- [x] write builder - [x] run in Edit - [x] MapAudit (only rocks through water) + ZFightScan 0 - [x] screenshots - [x] publish confirmed v5 (ocean 40/zone, colours for Simulator lighting) - [x] vault

### Task 2: Core loop (crabs, grab, bucket, cash, zones, save)
Files: `CrabConfig.luau` (crabs, zones, buckets, `C.CrabParts(kind)`), `CrabServer.luau`, `CrabClient.luau` + `ClientModules/Crabs.luau`.
Server per player: plot assign, `d = {Cash, Crabs={kind...}, Bucket, Zones, Rebirths, ...}`, crab spawns `{id, kind, zone, pos, seed}` sent via `Crabs` remote, `Grab(id)` validated (exists, own, zone open, distance, cooldown, hold). Cash tick 1 s. Save `CatchACrab_v1` / Studio store, session lock, autosave 60 s, BindToClose.
Client: draws crabs (wander inside radius), prompt GRAB, bucket on back (Motor/weld to UpperTorso), grab animation 0.25+0.3+0.25 s.
Test hook `ServerStorage.CrabTest` (Studio only): selftest/give/cash/act/reset.
- [x] config - [x] server - [x] client - [x] selftest 23/23 - [x] playtest PC + iPhone 14 + iPhone 16 Pro Max + iPad - [x] publish v7 - [x] outlined icons (owner request)

### Task 3: HUD + Hut Shop + tutorial
- [x] left tiles (Index, Codes, Settings, Home) - [x] NEXT GOAL - [x] Index with odds - [x] Codes - [x] Settings - [x] tutorial - [x] selftest 27/27 - [x] PC + phone - [x] publish v9
### Extra (owner 2026-10-04): crab stall + friend customers - [x] built + published v10
### Task 4: Robux products + passes (Creator Hub) + thank-you card + gifts + rainbow chat line
- [x] 21 items created - [x] shop / gift / thanks / chat line / boosts / VIP / Golden buddy - [x] selftest 44/44 - [x] PC + phone - [x] publish v11
### Task 5: Rebirth + Upgrade Shop + Crab Index
### Task 6: Daily / playtime / quests / offline
### Task 7: Tide weather + mutations + admin panel + Admin Abuse Saturday
### Task 8: Analytics pass, device pass, icon + thumbnails

Tasks 3-8 get their detailed steps written when they start (each reads the spec section of the same name).
