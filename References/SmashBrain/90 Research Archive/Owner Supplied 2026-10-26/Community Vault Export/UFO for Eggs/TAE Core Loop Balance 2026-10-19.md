> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# TAE Core Loop Balance (2026-10-19)

Owner order: reference Throw an Egg (TAE, place 90796158856427) for the core loop (throw, eggs, pets and cash, upgrades, rebirth, pacing, luck, monetisation), compare with our numbers, propose a rebalance.

Labels: **VERIFIED** = read from a fetched page, API, video, vault file or our config/sim (source given). **LIKELY** = inferred from names or one secondary source. **UNKNOWN** = not found in public sources.

## 0. Top changes (summary)
1. **P1 (sim-tested, recommended): Thrust ladder +4 levels** (`C.UPGRADES.ThrustTraining`: Max 14 -> 18, Gains +4, Costs +4). Rebirth 25 moves from "never in 72 h" to **Good 15.3 h / Speedrunner 18.1 h / Kid 19.2 h**. First rebirth (~9 min), zone times and Candy time do not change.
2. **Do NOT raise `C.REBIRTH.NEED_GROWTH` above 2.0.** Sim: 2.1 stalls at rebirth 23, 2.2 at 21, 2.3 at 20, 2.5 at 18 within 72 h. The real ceiling is Thrust supply, not growth.
3. Keep the egg odds table, zone income multipliers and first-rebirth gate as they are. They fit the TAE facts we can verify.
4. Optional, not simulated: `C.LUCK.DEPTH_MAX` 0.5 -> 1.0 to echo TAE's luck rising across a throw. Low confidence.
5. Zone-9 Common bug (luck note path A): the Extracting payload carries `Zone` (UfoRunPhases.luau:361). EGGFIX (d135ce4, 359e5f5) also re-rolls stored eggs with zero odds in their zone and shows "?" instead of "Common" for missing rarity. Helper eggs now roll in the player's best unlocked zone (EGGFIX), so P6 is done. Still unverified in Studio. Paths B, G and the `or "Common"` fallbacks are still open.

Confidence: high on sim mechanics (sims run on the live config, copies only). Medium on whether the longer tail is the right length, because TAE's own rebirth and pacing numbers are UNKNOWN.

## 1. TAE facts (core loop)

Research done: fetched the game page, the developer-products API (100 products, the page limit), and the badges API. Three web searches for TAE wiki, YouTube guides and Reddit returned only other games (Ride a Pet, Escape Tsunami, Fake an Egg and similar), so no third-party TAE guides were found. Everything below is from the game's own store and page, plus the vault's earlier video frames.

| # | Area | Fact | Label | Source |
|---|---|---|---|---|
| 1a | Throw promise | "Throw the egg and hope its HUGE!" | VERIFIED | https://www.roblox.com/games/90796158856427/Throw-An-Egg |
| 1b | Distance | "Buy weights and train your arms to throw further!" Distance comes from weight + strength. | VERIFIED (text); mechanism LIKELY | game page; API |
| 1c | Weights (paid, permanent) | Big Nature 1399, Big Coral 1899, Big Beach 2499, Big Prehistoric 3499, Big Food 4999 R$ ("KEEP FOREVER"); Hacker Weight [150% BEST WEIGHT] 329 R$; themed Halloween weights 15-1499 R$ | VERIFIED | products API |
| 1d | Strength (paid) | 2x Strength 149 R$, 2x Strength (15 min) 79 R$, Hexed Broom [200% STRENGTH + BROOM] 599 R$ | VERIFIED | products API |
| 1e | Power in flight | Luck label "x1.1" rising to "x9.x" during the throw; luck rings "2x Luck!" along the lane | VERIFIED (frames) | vault `references/Throw-an-Egg-UI.md` l.71, `Throw-an-Egg-Chase-Moments.md` l.28, `Throw-an-Egg-Map.md` l.88 |
| 2a | Egg tiers | Common, Uncommon, Rare, Epic, Legendary, Mythic, Divine, Prismatic, Godly, Ocean, Hacker (11) | VERIFIED (product names) | products API; badges "Got a legendary!" / "Got a godly!" |
| 2b | Egg lines | Tropical, Sea Beasts, Prehistoric, Flying, Underwater, Cursed, Halloween, Candy Shop | VERIFIED (names) | products API |
| 2c | Egg prices | Flying Egg x1 99 / x3 249 / x10 699 R$; Cursed Egg x1 199 / x3 529 / x10 1449; Scarecrow 299; Gargoyle 749; Ghostly Horse 1799; Reaper Steed 4999; Bone Dragon 9999 R$ | VERIFIED (products) | products API |
| 2d | Zone-by-tier mapping | UNKNOWN. Zone names are inferred (Beach/Ocean, Coral, Sea Beasts, Tropical, Prehistoric, Food, Hacker, Planet) | LIKELY | product names |
| 2e | Odds popup | On a mystery egg: Common 40 %, Uncommon 30, Rare 20, Epic 8, Legendary 1.99, Mythic hidden | VERIFIED (video) | https://www.youtube.com/watch?v=t8NNj9qsa1w, vault `Throw-an-Egg-UI.md` l.96 |
| 2f | Hatch times | Skip-timer prices by tier: Common 3, Rare 12, Epic 20, Legendary 36, Mythic 54, Divine 79, Prismatic 109, Godly 139, Ocean 179, Hacker 219, Skip All 299 R$. Real seconds: UNKNOWN. | VERIFIED (prices); seconds UNKNOWN | products API |
| 2g | Sizes | Landings read "0.69x" and "1.18x" (size is a multiplier on income) | VERIFIED (frames) | vault `Throw-an-Egg-Look.md` l.66 |
| 2h | Mutations | Gold, Toxic, Ruby, Rainbow appear in events; Gold event raises mutation chance for 10 min | VERIFIED (frames) | vault `Throw-an-Egg-UI.md` l.153, `Chase-Moments.md` l.58 |
| 3a | Pets to cash | Eggs placed on your plot hatch into money; income continues offline | VERIFIED | game page ("Hatch your eggs to earn MONEY", "EARNS AND HATCHES OFFLINE!!!") |
| 3b | Cash per second by rarity | UNKNOWN | UNKNOWN | - |
| 3c | Animal value | Mammoth [100% BEST ANIMAL] 99 R$; Shadow Demon King [250% BEST ANIMAL] 899 R$; Shark 349 R$ | VERIFIED | products API |
| 3d | Big-size pets | "Big Normal" 4 R$ up to "Big Planet" 1099 R$ ("KEEP FOREVER"; 14 products, 4-1099 R$) | VERIFIED (names) | products API |
| 3e | Equip / active slots | UNKNOWN (no slot product found) | UNKNOWN | - |
| 4a | Upgrades | Weights and strength (paid), "Phantom Pace +1" 19 R$ (speed), "X2 SPEED [3 MINUTES]" | VERIFIED (names); cash costs UNKNOWN | products API, vault |
| 5a | Rebirth price | "Skip Rebirth" 129, "Skip Rebirth 2" 199, "Skip Rebirth 3" 399, "Skip Rebirth 4" 799 R$ (the vault's earlier scan showed 7 levels up to 6399 R$; this list is capped at 100 products, so the top rungs may be missing) | VERIFIED (partial) | products API; vault `TAE Luck and Eggs` sec. 2 |
| 5b | Rebirth requirement and reward | UNKNOWN | UNKNOWN | - |
| 6a | Time to first rebirth, 10 min / 1 h / 1 day | UNKNOWN | UNKNOWN | no public metric |
| 6b | Luck products | Super Luck 449 R$ (reads as permanent, vault); "2X Server Luck [15 mins]" 99, "4X" 399, "8X" 799 R$ (vault); BIG BUNDLEs with Super Luck 499-669 R$ | VERIFIED | products API, vault |
| 6c | Offline | 3X Offline Reward 12 R$; offline cap UNKNOWN | VERIFIED (product); cap UNKNOWN | products API |
| 6d | Playtime rewards | "Claim All Playtime Rewards" 219 R$ | VERIFIED | products API |
| 7a | Monetisation touching the loop | Weights and strength bought for good; skip egg timers 3-329 R$; Hatch Speed 2x (15 min) 69 R$; Skip Rebirth; Super Luck bundles; Flying / Cursed egg packs | VERIFIED | products API |
| 7b | Pen / storage paid slots | None found in the 100 products | VERIFIED (absent in list) | products API |

## 2. Our current curves (UfoConfig.luau)

Effective zone lengths use `C.ZONE_LENGTHS` (it overrides the ZONE_DEFS lengths). Starts: Farm 0, Forest 1000, Desert 2000, Frozen 3250, Dino 4500, Lagoon 6000, Jungle 7500, Candy 9000, ZorbMoon 10750, end 12750.

| Zone | Length | NeedThrust (gate) | RecFlight / RecSpeed | Guardian | Odds C/U/R/E/L/M/S (%) | ZONE_MULT (income) | Eco F2P min (economy_sim) | Good min (pacing_sim) |
|---|---:|---:|---|---|---|---:|---:|---:|
| Farm | 1000 | 0 | 10 / - | Cluckzilla | 68.9/22/7/1/0.3/0.1/0.7 | 1 | 0.4 | 0.4 |
| Forest | 1000 | 400 | 10 / - | Grumblehoot | 43.7/33/16/5/1.2/0.4/0.7 | 2.5 | 5.0 | 4.1 |
| Desert | 1250 | 4800 | 50 / - | Sandswoop | 17.6/38/28/12/3.4/0.6/0.4 | 6 | 14.3 | 12.9 |
| Frozen | 1250 | 30000 | 110 / - | Blizzbeak | 0/24.7/38/25/10/2/0.3 | 15 | 60.6 | 79.5 |
| Dino | 1500 | 220000 | 200 / - | Screechasaurus | 0/0/29/40/22/8/1 | 40 | 119.4 | 118.2 |
| Lagoon | 1500 | 770000 | 800 / 540 | Splashneck | 0/0/25/40/24/9.5/1.5 | 240 | 174.5 | 167.6 |
| Jungle | 1500 | 2.7M | 3200 / 640 | Tigerfly | 0/0/21/40/26/11/2 | 1400 | 251.1 | 241.0 |
| Candy | 1750 | 9.4M | 13000 / 760 | Lollibat | 0/0/17.5/40/28/11.5/3 | 8500 | 347.0 | 333.1 |
| ZorbMoon | 2000 | 33M | 52000 / 880 | Zorblax | 0/0/0/50/32/13.5/4.5 | 25000 | 435.3 | 408.7 |

Other curves:
- **Hatch seconds** (`C.HATCH`): Common 15 (8 since TUNING 7.46, 2026-10-22), Uncommon 45, Rare 90, Epic 300 (165 since 7.46), Legendary 900, Mythic 1800, Secret 3600. Skip prices: none in config (Hatch Now 3-25 R$ per the metrics report).
- **Upgrades**: ThrustTraining Max 14, Gains {1 ... 3.75e7}, Costs {15, 90, 500, 3000, 22000, 800000, 1.5e7, 1.1e8, 8e8, 9e9, 8e10, 7.5e11, 7e12, 6e13}. FlightTraining Max 8, Costs {250 ... 2e12}. PenCapacity Costs {2500, 300000, 35000000}. UFO tiers Cost {0, 2500, 40000, 600000, 8e6, 1.2e8}.
- **Rebirth** (`C.REBIRTH`): gate Forest, NEED_MULT 3.4, NEED_GROWTH 2.0, CASH_STEP 0.5, THRUST_STEP 0.25, MAX 25, COOLDOWN 2. Need: R1 1.3K, R2 2.7K, R5 21.7K, R10 696K, R25 22.8B Thrust.
- **Luck** (`C.LUCK`): DEPTH_MAX 0.5 (x1.0 at zone start to x1.5 at end), RINGS_MAX 2, RING_CHANCE 0.18, RING_MULT 1.25, MAX 100. Events: Meteor Luck x2. Lucky Zone (daily) x1.5. Mystery egg LUCK x2. Golden guardian LUCK x3. Paid: "2x Luck" pass 199 R$ (Random).
- **Offline**: CAP 86400 s (24 h), RATE 0.10, MIN_AWAY 60 = "$X Offline A Day" like TAE (UfoConfig `C.OFFLINE.CAP, C.OFFLINE.RATE = 86400, 0.1` overrides the old 7200 s / 25 %; TAE $3/s x 86400 x 0.1 = $25.9k). (Corrected 2026-10-22, run-economy audit; was "CAP 7200 s, RATE 0.25".)
- **Index**: Cash by rarity Common 50 ... Secret 150000 (x ZONE_MULT); Thrust by rarity Common 5 ... Secret 1500 (x THRUST_ZONE).

Pacing reference from the vault (`Metrics and Pacing Report 2026-10-17.md`) is out of date. It says the first rebirth needs 1.54M Thrust at Lagoon and that rebirth 25 takes 6,300 h. The rebirth gate moved to Forest with growth 2.0 on 2026-10-17 (DECISIONS "(Claude, copy TAE, R4 Systems audit)"). Current numbers are below.

## 3. Sims run (VERIFIED, Lune)

All sims ran on copies in the scratchpad (no repo edits): `local/run_tests.luau economy_sim` and `pacing_sim`.

**Baseline (live config):**
- economy_sim (F2P, player trying): Forest 5.0, Desert 14.3, Frozen 60.6, Dino 119.4, Lagoon 174.5, Jungle 251.1, Candy 347.0, ZorbMoon 435.3 min. Gate PASS.
- pacing_sim Good: first rebirth 0.15 h (9 min); 24 rebirths by 10 h; **rebirth 25 never** in 72 h (stalls at 24 with end Thrust 22.2B vs need 22.8B). Candy at 2.87 h with rebirths.
- Rebirth-run Index at 72 h: 54/99 (Good). The separate hunt model says Good Index 100% at median 44 h. The two Index models disagree; treat Index as a range.

**Rebirth growth variants (NEED_GROWTH, rebirths reached in 72 h, Good player):**

| NEED_GROWTH | Good rebirths by 72 h | Stall point | Verdict |
|---:|---:|---|---|
| 2.0 (live) | 24 | 22.8B needed vs 22.2B | tail ends by ~8 h |
| 2.1 | 23 | 21.4B | still stalls |
| 2.2 | 21 | 19.8B | stalls |
| 2.3 | 20 | 19B | stalls |
| 2.5 | 18 | 17.5B | stalls |

Growth alone cannot lengthen the tail: a higher growth only raises the stall earlier.

**Thrust ladder +4 (P1):** `TT Max 18`, Gains + {9e7, 2.2e8, 5.5e8, 1.4e9}, Costs + {1.5e14, 4e14, 1e15, 2.5e15}, NEED_GROWTH 2.0:

| Profile | First rebirth | Rebirths by 10 h | Rebirth 25 reached | Candy (with rebirths) |
|---|---:|---:|---:|---:|
| Speedrunner | 0.12 h | 24 | 18.1 h | 2.10 h |
| Good | 0.15 h (9 min) | 24 | **15.3 h** | 2.87 h |
| Kid | 0.17 h | 23 | 19.2 h | 3.11 h |

Thrust reaches 397B at Good's end (live: 22.2B). economy_sim (F2P, no rebirth) is identical to the live run, so the zone pacing is unchanged. Top buy at TT18 tier 6 is +84B Thrust before rebirth mult.

**Caveats:** the sim model is greedy (cheapest upgrade first) and does not model the owner's real play. Thrust rebuilds after each rebirth reset. No luck changes were simulated.

## 4. Gap table (TAE vs ours, does it fit?)

| # | Area | TAE (VERIFIED unless marked) | Ours | Fits our game? | Action |
|---|---|---|---|---|---|
| 1 | Throw power | paid weights (permanent) + strength (x2) | Thrust stand buys (Cash) + rebirth x mult + Robux x2/x4/x16 | yes, same shape | keep |
| 2 | Egg tiers | 11 named tiers (product names) | 7 tiers (Common to Secret) | partly; extra tiers are themed content | keep for now |
| 3 | Rarity by zone | UNKNOWN | hard zero floors per zone | yes (our data is explicit) | keep |
| 4 | Luck | label rises x1.1 to x9.x in flight (frames) | x1.0 to x1.5 per zone + rings + events | partly; scale much smaller | optional P5 |
| 5 | Permanent paid luck | Super Luck 449 R$, bundles 499-669 R$ | none; 2x Luck pass 199 R$ (Random) | no, owner rule: no permanent paid luck | keep |
| 6 | Hatch timers | skip prices 3-219 R$ by tier (VERIFIED) | 15 s to 3600 s by tier | yes | keep |
| 7 | Rebirth | 4 skip rungs 129-799 R$ seen; effect UNKNOWN | 25 rebirths, need x2 each, Thrust x0.25 and Cash x0.5 per step | partly; the tail ends too early (sec. 3) | P1 |
| 8 | Offline | 3X offline 12 R$; "$X Offline A Day" (24 h at ~10 %) | 10 % rate, 24 h cap (corrected 2026-10-22; was listed as 25 % / 2 h) | yes, matched | keep |
| 9 | Zones | UNKNOWN count; themed names | 9 zones, 12,750 studs | yes | keep |
| 10 | Pen / slots paid | none in list | pen steps and Active slots, Cash | yes | keep |
| 11 | Speed | Phantom Pace +1 19 R$, X2 SPEED 3 min | Walk speed up to 2x (UfoConfig C.WALK) | yes | keep |
| 12 | Daily / playtime rewards | Playtime rewards 219 R$ | RETENTION_READY false, gifts built | yes, owner decision pending | keep |
| 13 | Zone-9 Common bug | n/a | DONE by EGGFIX (d135ce4, 359e5f5): Extracting payload has `Zone`; cleanEgg re-rolls zero-odds rarities on load; `or "?"` fallbacks; Helper rolls in best zone (UNVERIFIED Studio) | n/a | P0 open items below |

## 5. Rebalance proposal (exact config numbers)

**P1 (APPLIED 2026-10-19, commit 32206de, DECISIONS "Thrust ladder +4"): `C.UPGRADES.ThrustTraining`** in `UfoConfig.luau`:
- `Max = 14` -> `Max = 18`
- `Gains` append `9e7, 2.2e8, 5.5e8, 1.4e9` (the list gets 19 entries)
- `Costs` append `1.5e14, 4e14, 1e15, 2.5e15` (the list gets 18 entries)
- Effect: rebirth 25 at 15-19 h for Good / Kid, first rebirth and zones unchanged. Check tests that assert `ThrustTraining.Max == 14` or a stand count before shipping (`local/run_tests.luau`, `UfoStands`).

**P2 (keep): `C.REBIRTH`**: NEED_GROWTH 2.0, MAX 25, NEED_MULT 3.4, GATE Forest. Do not raise growth (sec. 3).

**P3 (keep): `C.EGGS.Odds`**: all nine rows as they are. ZorbMoon floor Epic (50/32/13.5/4.5).

**P4 (keep): `C.ANIMALS.ZONE_MULT`** and `C.INDEX.THRUST_ZONE`: as they are.

**P5 (optional, NOT simulated, low confidence): `C.LUCK.DEPTH_MAX`** 0.5 -> 1.0 (luck x1.0 at zone start to x2.0 at zone end). Echoes TAE's rising label. Needs a luck-aware economy_sim before any change, because it raises income.

**P6 (DONE by EGGFIX, d135ce4): Helper eggs roll in the player's best unlocked zone with normal odds (was Farm only).** The Mystery-style weights idea is not needed.

**P7 (DONE by EGGFIX, 359e5f5 + d135ce4): `P.cleanEgg` re-rolls zero-odds rarities on load; client missing-rarity labels show "?" instead of "Common".**

## 6. Expected pacing after P1 (VERIFIED sim, Good player, minutes unless noted)

| Milestone | Live | After P1 |
|---|---:|---:|
| First rebirth | 9 min | 9 min |
| Forest / Desert / Candy (F2P economy_sim) | 5.0 / 14.3 / 347 | identical |
| Candy with rebirths | 2.87 h | 2.87 h |
| 24 rebirths | by 10 h | by 10 h |
| Rebirth 25 | never in 72 h | 15.3 h (Speedrunner 18.1, Kid 19.2) |

Targets from the metrics report that remain open: zones 9-12 (planned in `Content Plan Zones 6-12.md`) and an Index that finishes in 20-30 h (sim says 44 h hunt, unreliable).

## 7. Sources and method
- TAE page: https://www.roblox.com/games/90796158856427/Throw-An-Egg (fetched 2026-10-19; description, no zones or prices listed).
- Developer products: https://apis.roblox.com/developer-products/v2/universes/10766687809/developerproducts?limit=100 (100 of an unknown total; limit reached).
- Badges: https://badges.roblox.com/v1/universes/10766687809/badges?limit=100&sortOrder=Asc (vault).
- Video odds popup: https://www.youtube.com/watch?v=t8NNj9qsa1w (vault).
- Vault TAE notes: `TAE Luck and Eggs 2026-10-19.md`, `Throw-an-Egg-*.md` in `references/`.
- Our config: `.tools\UFOForEggs\UfoConfig.luau` (sections cited above). Sims: `local\run_tests.luau economy_sim` and `pacing_sim`, run on scratchpad copies with `NEED_GROWTH` and `ThrustTraining` edits (repo untouched).
- No web source found for TAE timings, rebirth effects, zone list or cash per second. Those stay UNKNOWN.

**Update 2026-10-23 (economy seat, ORDER b V18-V19):** superseded numbers above. Rebirth gate is now Dino x1.0 (110K Thrust, free kid ~46 min), need x1.6 per rebirth, Cash +1.0 per rebirth; Thrust ladder has no step over x16 after L6; rarity base 1/2.5/6/14/30/70/200; hatch 5/20/45/90/180/420/1200 s. Tables in TUNING 7.52.
