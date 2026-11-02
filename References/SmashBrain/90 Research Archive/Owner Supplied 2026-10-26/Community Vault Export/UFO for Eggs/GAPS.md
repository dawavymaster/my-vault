> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: gap-list
updated: 2026-10-16
tags: [ufo-for-eggs, gaps, reference-copy]
---
# GAPS - UFO for Eggs vs Steal An Egg (SAE) + Throw an Egg (TAE), full game
Source: [[references/Full-Game-Progression|Full-Game-Progression]] (frames `PROG_*`), our state from [[STATUS]] (2026-10-16), `.tools\UFOForEggs\CONTRACT.md`, [[TUNING]]. Ranked by how much a player notices. Phase gates still apply ([[MASTER_DIGEST]] 6): rows marked P7/P8 wait for the slice gate + owner OK. Copy shape, our numbers.

| # | Area | Them | Us now | Fix | Owner file |
|---|---|---|---|---|---|
| 1 | Content depth (zones) **[DATA DONE 2026-10-16: C.ZONES 5 rows; build = map agent]** | SAE 12 zones, TAE 13 zones, each re-coloured, gate sign "recommended N" | 1 zone (Farm), strip built to 600 | P7: Forest -> Desert -> Frozen -> Dino one by one, "Need N Thrust" sign + zone title/emoji on entry, floor/wall recolour per zone | UfoConfig (C.ZONES), UfoWorldBuilder, UfoRun (title) |
| 2 | Animals per zone **[DATA DONE 2026-10-16: 35 species; models = World/Assets]** | SAE ~8-9 species/zone (Index 71/106), Secret per zone | 1 species (Wobblechick) | P7: 5-8 species per zone over the 7 rarities, own names/models | UfoConfig (C.ANIMALS), UfoAssets (World), UfoSim.rollEgg |
| 3 | Starting plot + pen growth | SAE start 1 small pen EST 24 x 24, grows each Pen level to EST ~70 x 70, fence turns cyan/navy at max; TAE 40 x 34 fixed | full 72 x 48 (3 x 2 cells) fenced from the start; slots 4 -> 12 via PenCapacity but the pen never grows | start with 1 cell (24 x 24) + "Unlock $X" board on the next cell; each PenCapacity level unlocks a cell (fence moves), max fence recolour | UfoWorldBuilder (cells), UfoPlotServer (cell unlock on Upgrade), UfoPlot (board on next cell), UfoConfig (C.WORLD CELL map) |
| 4 | Hatch timers | both: grow timer per rarity (secs -> mins -> hours), Growing Eggs panel, Grow All, first egg ~3 s | instant hatch on PlaceEgg | per-rarity HATCH_SECONDS in TUNING, egg billboard "Egg 1m 30s" -> "Ready!", hold-to-hatch, Growing Eggs panel; first egg 3 s | UfoConfig + TUNING (new key), UfoPlotServer, UfoPlot |
| 5 | Index window + rewards | SAE per-zone tabs, one-time Speed + cash per new species, CLAIM ALL; TAE +25 % money at 25 found | `Index` profile field only, no window | P7 Index window (per-zone tabs, silhouettes, claim per species: cash + Thrust), red badge on HUD Index tile | UfoPlotServer (claim Act), UfoPlot or UfoHud (window), UfoConfig |
| 6 | Offline income | "You earn $X/Day offline!" banner at pen + cash pile to collect on return | none (TUNING says 2 h at 25 %, Phase 7+) | banner + collect pile at plot; keep our cap | UfoPlotServer, UfoPlot, TUNING |
| 7 | Training ladder feel | SAE treadmill: model changes (white -> gold -> themed), +2 -> +5 -> +12 -> 210/step, price ~x25-40/level | ThrustTraining 20 levels x1.55, effect 1 + 0.5 L, same station model | keep our curve (MP 18.3); add station model/colour change every 5 levels and "+N" pop size by level | UfoWorldBuilder/UfoAssets (tiers), UfoTrain (pops) |
| 8 | Stat multiplier item (trails) **[DATA DONE 2026-10-16: C.UFO_TIERS; Train must pass tier]** | SAE trails x1.5 ... x4 Speed, TAE +5 ... +30 %, cash price ~x5-25 each | UFOTier cosmetic only (Phase 7) | owner decides: UFO tiers = small range/flight multiplier or stay cosmetic -> IDEAS_BACKLOG | UfoConfig (C.UPGRADES.UFOTier), UfoPlotServer |
| 9 | Sell / release + Sell window | SAE sell stall + "Sell pet X for $55K?" + Sell Pets window (sort, Select All); TAE sell stall 3 options | none (release value x30 in TUNING, Phase 7) | world sell stall in the shops strip + window; frees pen slots | UfoWorldBuilder, UfoPlotServer (Release Act - contract change), UfoPlot |
| 10 | Pets (active) panel | "N/M Active", "+1 EQUIP [$X]", Unequip, Equip Best | paw tile exists; pen = all placed animals | Active panel with Equip Best; "+1 slot for cash" only if owner OKs | UfoHud/UfoPlot, UfoPlotServer |
| 11 | Leaderboards | SAE "Most Money/s" world board + People panel (Money/s, Speed); TAE 4 boards | Social OFF | turn on template boards at the Part 28 gate: Cash/s + Thrust | UfoSocialServer, UfoSocial (C.Features.Social) |
| 12 | Daily systems | TAE 31-day Daily, Playtime gifts, 24 h free Wheel; SAE none seen | template Daily + Gifts exist, OFF | Part 28 gate: Daily + Playtime (copy TAE cards) | UfoRewardsServer, UfoHud (C.Features.Rewards) |
| 13 | Tutorial end reward | TAE "TUTORIAL COMPLETE!" + Mystery Egg | 5 ONB steps, no end reward | add a final card + one free egg (pending egg) | UfoClient (ONB), UfoPlotServer (F.addPendingEgg) |
| 14 | Fuse 3 -> 1 | both have Fuse Machine 0/3 | none | P7+ later, IDEAS_BACKLOG | - |
| 15 | Mutation machine | SAE "Charge Your Egg" (zone crystals -> Mutate) | mutation only rolled at extraction | IDEAS_BACKLOG (late game sink) | - |
| 16 | Events / boosts | SAE egg reset 5 min, admin abuse, Rift boss + Boss Shop/Mastery; TAE Gold/Toxic events, 2x Hatch, server luck | none | Phase 8 only: timed server boosts (2x Cash / 2x Thrust 10 min) shown as timers left of Thrust; no shared egg pool (not our loop) | UfoLoopServer later |
| 17 | Rebirth | SAE none real (index/pen max is the end game); TAE x2 need, cash x1.5 -> x6.5 | none (not in MP) | do not build; IDEAS_BACKLOG for owner | - |
| 18 | Big-number display | K M B T Qa suffixes, "(x1K)" multiplier tag next to Speed | check UfoHud formats past T (CASH_SOFT_CAP 9e15) | verify suffix table up to Qa in UfoUI format helper | UfoUI / UfoHud |

**Not gaps (ours on purpose):** no PvP stealing / bats / traps / shared egg pool, no media feed, no pay-to-skip escape, our own names and numbers.
