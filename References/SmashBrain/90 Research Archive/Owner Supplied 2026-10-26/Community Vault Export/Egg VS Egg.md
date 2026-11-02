> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Egg VS Egg

Swoozy Games' egg battler: Ball VS Ball's board fights + Steal an Egg's eggs, for a young audience.
"Pick an egg. Launch it. Crack theirs. Steal one!"

- Studio window "Egg VS Egg", placeId 97016256678872 (v1 built 2026-10-06, saved, not published).
- Design (approved 2026-10-06): 2026-10-06-egg-vs-egg-design.
- Unique hooks: Crack -> Hatch (two lives per egg), STEAL a copy of an egg after a win, CHEER button, Golden Yolk.
- Look: lobby floating above water, glass walkway, blue neon rims, black outlines. Voxel creature eggs (owner's dino egg example).
- Reference pictures: [[Reference Images]] (Egg VS Egg section). Reusable prompts: VFX Master Prompt, Map Builder Prompt, Studio Partner Prompt.
- Files: `.tools/EggVsEgg/` - `CONTRACT.md` (names + APIs every file follows), EggConfig, EggSim (+EggSimTest), EggServer, EggClient + UI/Hud/Match/Board/Shop/Eggs modules, EggLoading, EggWorldBuilder, Install.luau (same install flow as Roll a Lumberjack).

- Playtest: [[Egg VS Egg Playtest Report 2026-10-09]] (bugs, not-like-BvB list, quick wins).
- Systems playtest (economy / progression): [[Egg VS Egg Playtest - Systems 2026-10-09]].
- Match feel playtest (pacing, double KOs, camera, sounds): [[Egg VS Egg Playtest - Match Feel 2026-10-09]].
- Map review: [[Egg VS Egg Map Review 2026-10-09]] (round-3 map vs BvB, angle by angle, ranked builder changes).
- Full playtest (night, after BvB damage + money round): [[Egg VS Egg Playtest - Full 2026-10-09 (night)]] (bugs, not-like-BvB, quick wins, what's fixed since the earlier reports).
- BvB comparison round 2: [[Ball VS Ball Gap List 2026-10-09]] (what BvB has that we don't, what we do differently, what matches; all 24 BvB dev products, ball list).
- Fight spectacle vs BvB: [[Egg VS Egg Fight Spectacle vs BvB 2026-10-09]] (every BvB ball's look + tier, our invisible/samey powers, 10 visual upgrades, 8 new egg powers).
- Pixel-level UI diff: [[Egg VS Egg UI Diff vs BvB 2026-10-09]] (sizes as % of screen, sampled hex colours, fonts and strokes, with the exact file / line / value change for each, ranked by visibility).
- BvB comparison round 3: [[Ball VS Ball Gap List 2026-10-10]] (still missing / different / now matching after the 10-09 fixes, top 10).
- BvB comparison round 4: [[Ball VS Ball Gap List 2026-10-10 (round 4)]] (from this week's YouTube videos: round-end = coin shower + XP bar + win TV, no card; Select Mode + party; Open 100; aim titles; RAP / Price History).
- Automatic checks (2026-10-10): [[Egg VS Egg UI Check 2026-10-10]] (every window on 4 devices, ranked), [[Egg VS Egg UI Check 2026-10-10 (polish)]] (after the anchor / pop pass), [[UI Check 2026-10-12 (full)]] (full sweep incl. pick screen, reels, gift card, toasts; all HIGH/MED fixed) and [[Egg VS Egg Map Check 2026-10-10]] (reachability, pits, floating, overlaps, ranked).

Related: [[Design Rules]] · [[Lessons Learned]] · [[Roll a Lumberjack]] · [[Open Items]] · [[Ball VS Ball Research]] · [[Ball VS Ball Map References]]

## How it works (v1)
- Install: serve `.tools` on 8766, run `Install.luau` in EDIT mode (WORLD = true also rebuilds the map).
- Tests: `ServerStorage.EggTest:Invoke("selftest")` in a play session (PASS 59); `EggSimTest.luau` (PASS 26,155). Hook: coins n / gems n / give eggId / bot / reset / get / act <kind> ...
- Match: pads or Play -> 3/4 random eggs (Pick Any, Reroll 50 coins) -> swinging arrow tap to launch -> server sim 30 Hz, snaps ~20 Hz -> crack 66/33/10% -> hatch -> KO -> hearts (3) -> STEAL (winner picks 1 of 3 hidden eggs the loser fielded) -> End. Practice bot after 12 s alone (instantly in the tutorial); bot wins give coins/XP only.
- Eggs: 31 (8 Common, 7 Rare, 6 Epic, 5 Legendary, 3 Mythic, 1 Secret, + Panda day-7 exclusive), 24 abilities. Dupes level eggs 1-10 (+8% each).
- Money: passes VIP 249 / 2x Coins 149 / Lucky Hatch 199 / Four Picks 149 / Pick Any 99 / Fast Hatch 99 (all giftable); products Reroll 5, PickAnyToken 9, Extra Heart 19, Starter 36, Deal 15, Gems 49-999, Mythic 49/129/399, Store eggs 99/149/249, Server Luck 36, Bundle 449, win effects. All Ids 0 until created.

## Before launch (checklist)
- Set `C.LaunchWeekEnds` in EggConfig to launch day + 7 days (Veteran title; blank = everyone gets it).
- Creator Hub: off-sale the retired passes/products; gem pack prices (399/759/1,699/4,499) and Starter 49; create the limited-drop products before each drop (list in [[Egg VS Egg Robux]]); first drop Oct 23.
- Set `C.Products.GiftLimitedBundle.Id` once its product exists.
- Pick "My experience implements the appropriate checks" on the regional pricing prompt.
- Game page: pick from Egg VS Egg Game Page Draft.
- Real 2-player test: party, trade, gift.

- See also: Egg VS Egg Hub (diagrams, timeline, gallery) · [[Swoozy HQ]] · Swoozy Template Architecture
