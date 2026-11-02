> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# TAE Luck and Eggs (2026-10-19)

Owner question: "Reference TAE system and luck to see how everything in that game works basically", prompted by Common eggs showing in our final zone 9 (Zorb Moon).

Reference game: "[🦈] Throw An Egg!", place 90796158856427, universe 10766687809, group "1K CCU slop" (VERIFIED: https://games.roblox.com/v1/games?universeIds=10766687809 and https://www.roblox.com/games/90796158856427/Throw-An-Egg). Created 2026-09-16 (new game), 3.69M visits.

Labels: VERIFIED = read from a fetched page or a frame we reviewed (URL or video id given). LIKELY = inferred from several product names or a single secondary source. UNKNOWN = not found.

## 1. Zone 9 Common: root cause (coordinator request)

Summary: the zone 9 floor (Epic) holds for every roll. No path rolls a Common in zone 9. What the owner sees is one of the paths below. Two are real bugs.

| # | Path | Result | Status |
|---|---|---|---|
| A | Landing egg after a run. UfoRunPhases.luau:361 sends the Extracting payload with `egg` but NO `zone`. UfoRun.luau:1222 reads `egg.Zone or d.zone`, which is nil. | `ensureEgg(rarity, nil)` gives `Egg` and `EggLid` (the Farm template) in EVERY zone, zone 9 included. The egg is the Farm shell, not `Egg_ZorbMoon`. The label is still the real rarity (displayName(nil, rarity) = "<Rarity> Egg"). | CONFIRMED BUG (visual). Explains "ground eggs in Zorb Moon that look like the wrong egg". |
| B | Helper trips (UfoHelper.luau:59-61). `Sim.zonePick` = unlocked[1] = Farm (UfoHelperSim.luau:43-45). `C.Features.Helper = true` (UfoConfig.luau:395). | Helper always rolls in Farm (Common 68.9 %). Eggs are tagged Zone Farm and labelled "Common Egg" correctly. They can arrive while the owner plays in zone 9. | CONFIRMED BY DESIGN (the label is right). Design question for owner: should Helper bring zone-9 eggs? |
| C | Client "Common" fallbacks: UfoRun.luau:1250, UfoRunCarry.luau:115, UfoPlot.luau:552 and 230, UfoEggLook.luau:95, UfoHatch.luau:210/332/510. | Shows "Common" only when rarity is nil. The server always sends Rarity in the Launching, Extracting and PendingEggs payloads and in growing-egg attributes. Mystery eggs deliberately send no Rarity and show "Mystery Egg". No pre-server default found in the landing flow (R.egg is created only in onExtracting, after the payload). | No live path found. A risk, not a cause. |
| D | Mystery egg (UfoPlotServer.luau:1733-1747, `C.MYSTERY` floor Uncommon). | A zone 9 Mystery egg rolls Epic+ and hides rarity until hatch. | Not a Common source. |
| E | Reward / Index eggs with Zone "Best" (UfoPlotServer.luau:1773-1795). | A species-fixed reward keeps the species' own rarity. No current config row pairs a Common species with Zone "Best" (rows UfoConfig.luau:1504 and 1510 are Farm-fixed). | Latent hole, not live. |
| F | Offline Helper (same as B) and free gift (UfoFreeRewardsServer.luau:62, species zone Farm). | Farm Commons. | Not zone 9. |
| G | Stored records: `P.cleanEgg` (UfoPlotServer.luau:130-141). | Accepts any Zone + Rarity pair whose species, mutation and size are valid. Nothing checks Rarity against `C.EGGS.Odds[Zone]`. A record {Zone=ZorbMoon, Rarity=Common} would survive load. | Latent hole (data validation). |

Unresolved: the exact Common zone 9 egg the owner saw was not reproduced in code. Next check: read the owner's Studio profile (or ask which egg and where) and look at its Zone and Rarity fields. If the Common has Zone=Farm, it is path B. If it has Zone=ZorbMoon, it must come from a record that bypassed the roll (path G).

Fixes, smallest first:
1. UfoRunPhases.luau:361: add `zone = zone` to the Extracting payload. Fixes A in every zone.
2. UfoPlotServer.luau `P.cleanEgg`: reject a record whose Rarity has zero odds in its Zone (`C.EGGS.Odds[zone][rarity] == 0`), except the FirstEgg. Closes G.
3. Client fallbacks: change `or "Common"` to `or "?"` in the listed lines, so missing data never reads as Common. Closes C.
4. Owner decision on B, Helper zone pick. Default proposal: weights like Mystery (best unlocked zone 60 %, others split evenly), using the `C.MYSTERY.BEST_WEIGHT` pattern.

## 2. TAE facts (what the game does)

### Rarity
- Egg tiers exist and are named (VERIFIED, products): Common, Uncommon, Rare, Epic, Legendary, Mythic, Divine, Prismatic, Godly, Ocean, Hacker. Source: https://apis.roblox.com/developer-products/v2/universes/10766687809/developerproducts?limit=100 ("Skip ___ Egg Timer" names and prices).
- Milestone badges "Got a legendary!" and "Got a godly!" (VERIFIED): https://badges.roblox.com/v1/universes/10766687809/badges?limit=100&sortOrder=Asc
- Themed egg lines (VERIFIED, products): Tropical fish, Sea Beasts, Prehistoric, Flying, Underwater, Cursed. Halloween ladder Spooky to Apocalypse. Candy Shop eggs Scarecrow to Bone Dragon.
- Rarity is rolled on the throw (LIKELY). Store text: "Throw the egg and hope its HUGE!". The hatch timer grows with rarity.
- Per-zone or distance-based rarity: UNKNOWN. The zone list is not published; names are inferred (Beach/Ocean, Coral, Sea Beasts, Tropical, Prehistoric, Food, Hacker, Planet, Halloween).
- Odds popup on an egg: VERIFIED in our vault from video SL 3:21 (`references/Throw-an-Egg-UI.md` line 96): Common 40 %, Uncommon 30, Rare 20, Epic 8, Legendary 1.99, Mythic hidden. Video: https://www.youtube.com/watch?v=t8NNj9qsa1w

### Luck
- Luck products (VERIFIED): "Super Luck!" 449 R$ (reads as permanent); "2X Server Luck [15 mins]" 99, "4X" 399, "8X" 799 R$. Server luck applies to the whole server.
- Luck label under the zone bar, rising in flight: "Luck x1.1" up to "x9.x" (VERIFIED, video frames: `references/Throw-an-Egg-UI.md` line 71, `references/Throw-an-Egg-Chase-Moments.md` line 28).
- Luck grows with distance, about 2^(m/340) (LIKELY, our inference from frames: `references/Throw-an-Egg-UI.md` line 154). Ours is per-zone depth instead (gap 5).
- Luck rings "2x Luck!" float over the lane (VERIFIED, `references/Throw-an-Egg-Map.md` line 88, TAEMAP_08).
- Luck cap, friends and rebirth luck, and how luck changes odds: UNKNOWN.

### Mutations and sizes
- Size is the headline roll. Landings read "Common Egg 0.69x" and "1.18x" (VERIFIED, `references/Throw-an-Egg-Look.md` line 66, `references/Throw-an-Egg-UI.md` line 74). Size is a multiplier.
- Mutations Gold, Toxic, Ruby and Rainbow appear in events (VERIFIED, `references/Throw-an-Egg-UI.md` line 153, `references/Throw-an-Egg-Chase-Moments.md` line 58). Golden odds: UNKNOWN. The Gold event raises mutation chance "massively" for 10 min (VERIFIED, video frames).
- Products: "Hatch2x" 2x Hatch Speed 15 min at 69 R$; "3X Offline Reward" 12 R$ (VERIFIED, products).

### Progression and income
- Eggs placed on your plot hatch into money; income continues offline (VERIFIED, store text).
- Weight ladder Normal 4 to Food 4999 R$ (VERIFIED, products). Weights make you throw farther.
- Rebirth skip has up to 7 levels: 129, 199, 399, 799, 1599, 3199, 6399 R$ (VERIFIED, products). Rebirth effect: UNKNOWN.
- Paid animals priced as a % of best animal: "Mammoth [100% BEST ANIMAL]", "Shadow Demon King [250% BEST ANIMAL]" (VERIFIED, products).
- Speed Upgrade and "X2 SPEED [3 MINUTES]" (VERIFIED, products). Speed likely matters against the tsunami.
- Auto-rebirth, auto-train and an index exist (LIKELY, third-party script page https://scriptblox.com/game/90796158856427-throw-an-egg).

### Odds display
- Odds popup on a mystery egg (VERIFIED, vault, see Rarity).
- Index exists (LIKELY).
- Paid spin and bundle odds are shown (VERIFIED, products and our `TAE Compare R6` row S4).

## 3. Our system (file:line)

| Area | Ours | Where |
|---|---|---|
| Odds per zone (rows sum to 100) | Farm Common 68.9 ... ZorbMoon Epic 50 / Legendary 32 / Mythic 13.5 / Secret 4.5 | UfoConfig.luau:623-634 |
| Rarity roll | `rollEgg`: every rarity after the first nonzero row gets weight x luck. Zero rows are a floor by data. | UfoSim.luau:473-500 |
| minRarity floor | Only Mystery and reward rolls (`mods.minRarity`), not the run roll | UfoSim.luau:489-495, UfoPlotServer.luau:1742 |
| Luck | `C.LUCK`: depth x1.0 to x1.5 across the zone, rings x1.25 (max 2, 18 % each), clamp 100 | UfoConfig.luau:1370-1372, UfoMath.luau:228-245 |
| Server events | Meteor Luck x2, Gold Rush Golden x4, Toxic, Ruby, Hatch2x | UfoConfig.luau:1452-1470 |
| Lucky zone (daily) | luck x1.5 and size x1.5 for one zone | UfoConfig.luau:1403 |
| Mystery egg | zone pick (best 60 %), luck x2, floor Uncommon | UfoConfig.luau:1406, UfoPlotServer.luau:1733 |
| Golden guardian | luck x3, mutation at least Golden, never lowers | UfoConfig.luau:1382, UfoRunServer.luau:486-495 |
| Mutations | Normal 90, Diamond 5, Golden 4.2, Rainbow 0.8, plus 3 event-only | UfoConfig.luau:638-642 |
| Sizes | 7 tiers, Small 20 to Colossal 0.02, size pity after 40 eggs | UfoConfig.luau:644-656 |
| Helper | Farm-only rolls; `zonePick` = unlocked[1] | UfoHelper.luau:59, UfoHelperSim.luau:43 |
| Luck shown | Under the zone bar, "Luck xN", ticks up in flight | UfoRun.luau:695-701 |
| Odds shown | Not on the egg yet (planned as an info button, Randomness Design 2026-10-17 R7) | `Randomness Design 2026-10-17.md` |

## 4. Gap table

| # | Area | TAE | Ours | Gap | Fix | Priority |
|---|---|---|---|---|---|---|
| 1 | Landing egg model | egg matches its zone (VERIFIED frames) | Farm template in every zone (path A) | BUG | Add zone to Extracting payload | P0 |
| 2 | Stored egg validation | n/a | any zone and rarity pair accepted (path G) | hole | Reject rarity with zero odds in zone | P0 |
| 3 | Missing-data labels | n/a | `or "Common"` fallbacks | risk | Use "?" | P1 |
| 4 | Helper zone | not known | Farm only (path B) | design | Mystery-style weights (owner) | P1 |
| 5 | Luck growth | grows over the whole throw, x1.1 to x9.x (VERIFIED) | depth per zone x1.0 to x1.5 plus rings | by design (Randomness R4) | keep | - |
| 6 | Luck cap | not known | 100 hard clamp, not shown | display only | show cap in info card | P2 |
| 7 | Odds display | popup on mystery egg (VERIFIED) | none on the egg; R7 info button planned | gap | ship info card with per-zone odds | P1 |
| 8 | Paid luck | Server Luck 2x / 4x / 8x; Super Luck 449 R$ (VERIFIED) | Server luck product exists, Random = true, odds shown | owner decision | keep; no permanent paid luck | - |
| 9 | Zones and themed eggs | 9+ zones, themed eggs (LIKELY) | 9 zones with per-zone floors | none | keep | - |
| 10 | Mutations | Gold / Toxic / Ruby / Rainbow events (VERIFIED) | Diamond, Golden, Rainbow, events | Diamond not in TAE | keep (owner) | - |

## 5. Recommended numbers

Rarity per zone:
- Keep the current odds table. Every row sums to 100 and the zero rows already act as floors.
- Zone 9 (ZorbMoon): Common 0, Uncommon 0, Rare 0, Epic 50, Legendary 32, Mythic 13.5, Secret 4.5. Keep. Enforce it in code (fix 2).

Luck (copy TAE where it fits):
- Keep depth x1.0 to x1.5 and rings x1.25 (max 2, 18 % each). TAE grows luck over the whole throw; ours resets per zone (VERIFIED difference, Randomness R4).
- Server luck: keep the 2x 15-minute product. Do not sell permanent luck (owner rule: paid random shows odds, no pay to escape).
- Display: show "Luck xN" and the cap of 100 in the info card.

Helper zone (owner decision, default proposal):
- Mystery-style weights: best unlocked zone 60 %, the others split evenly. A helper trip then gives zone 9 eggs 60 % of the time once zone 9 is unlocked.

Labels:
- Replace `or "Common"` fallbacks with `or "?"` (fix 3).
- Extracting payload carries Zone (fix 1).

## 6. Sources
- Reference place and API data: https://games.roblox.com/v1/games?universeIds=10766687809 ; https://www.roblox.com/games/90796158856427/Throw-An-Egg ; https://apis.roblox.com/developer-products/v2/universes/10766687809/developerproducts?limit=100 ; https://badges.roblox.com/v1/universes/10766687809/badges?limit=100&sortOrder=Asc
- Third-party script page (LIKELY features only): https://scriptblox.com/game/90796158856427-throw-an-egg
- Video odds popup (vault): https://www.youtube.com/watch?v=t8NNj9qsa1w ; vault `references/Throw-an-Egg-UI.md`, `references/Throw-an-Egg-Chase-Moments.md`, `references/Throw-an-Egg-Map.md`
- Code: `C:\Users\<user>\Notes\Roblox\.tools\UFOForEggs\` (files named above).
