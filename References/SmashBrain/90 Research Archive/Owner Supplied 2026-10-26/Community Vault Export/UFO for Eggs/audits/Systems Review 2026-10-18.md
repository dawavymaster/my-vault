> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
date: 2026-10-18
seat: systems review (file-only, no Studio)
status: done (no config applied)
tags: [audit, ufo-for-eggs, balance]
---
# Systems Review 2026-10-18

Method: ran `lune run run_tests.luau all` (compile, config, math, sim, timing_sim, guardian_sim, content, growth, format, fixA, random, short, petwalk, zone_guardian_sim, economy_sim, config_g, analytics) and `pacing_sim` (report). Output: local scratchpad. Interpreted against DECISIONS.md owner rulings. Numbers are from the sims (VERIFIED in Lune; Studio UNVERIFIED).

## Owner rulings
| Ruling | Result |
|---|---|
| First rebirth 7-10 min | PASS: Good 0.12 h (7.2 min), Kid 0.16 h (9.6 min). Speedrunner: never (FLAG, see below). |
| Index 100% about 50 h | PASS: Good median 49.0 h (range 35-53), Kid median 57.7 h (2 of 5 seeds never). Kid is ~8 h long. |
| Cap 6/14 (+3 BiggerPen) | PASS in config: PenCapacity BaseSlots 6, Max 8 levels = 14; BiggerPen PenCells 3 = 17. |
| Daily wheel (1 free spin/day) | PASS in config: FREE_DAY_SECONDS 86400, START_SPINS 1, MAX_BANK 5. Weights sum to 100. |
| Weight/gender cosmetic only | PASS: P.incomeOf (UfoPlotServer:181) does not read kg or gender. |
| Golden = rare roll | FLAG: Golden weight 4.2 % per animal (Diamond 5 %, Rainbow 0.8 %). Not rare relative to Diamond. Owner call. |

## Guardian rule (2026-10-16): Average bot at PREVIOUS zone's speed escapes <= 50 %, zones 2-8
RESOLVED (commit cec9baa, TUNING 7.37): Lagoon 13 %, Jungle 37 %, Candy 33 % after retune.
Was FAIL in zones 6-8 (zone_guardian_sim "under" column): Lagoon 97 %, Jungle 100 %, Candy 100 %. Zones 2-5 pass (0-10 %).
Cause: Pursuit 400 / 450 / 495 is below vmax at the previous RecFlight (FS 200 / 800 / 3200).
Sweep (guardian Pursuit only, base values, not applied):
- Lagoon 400 -> 470: under 23 %, Average at RecFlight 82 % (fails 95). 440: under 0 %, all pass, but Hyper mood 90 %. 425: Hyper passes.
- Jungle 450 -> 540: Average at RecFlight 15 % (fails). 490: under 7 %, Hyper 80 %. 475: Hyper passes.
- Candy 495 -> 560: Average 93 % (fails). 530: Good Hyper 0 % (fails). 510: under 93 %, every mood and the RecFlight rows pass.
Conclusion: guardian Pursuit alone cannot meet the under-speed rule in Candy without breaking Good/Hyper. A second lever is needed (Candy Lunge/Telegraph, or the late Flight curve between FS 3200 and 13000). Owner / balance call. The sweep was reverted; no config change was kept.
Late poor-bot escape (RecFlight): Lagoon 7 %, Jungle 13 %, Candy 13 %. Inside the 0-25 % band.

## Prices
- Thrust levels (Costs[L+1]): 15, 90, 500, 2000, 6e4, 1.8e6, 5e7, 1.5e9, 2.5e10, 2e11, 2e12, 1.8e13, 1.8e14, 1.6e15. Step ratio x30 early, x9 late (post-Dino flattening). OK.
- Speed (FlightTraining): 250, 6e3, 1.5e5, 4e6, 1e8, 3e9, 8e10, 2e12. Step ratio x24-30. 8 levels. OK.
- Pens (PenCapacity): 500 to 3.5e7, ratio ~x5. OK.
- Active slots: 1e3, 3e4, 6e5, 1.2e7, 2.5e8, ratio x20-30. OK.
- Earliest timing: first Thrust buy 0.7-1.1 min; first egg medians Farm 0.4, Forest 4.9, Desert 15.7, Frozen 55.7, Dino 116, Lagoon 175, Jungle 258, Candy 361 min (economy_sim, unchanged).

## Robux vs cash (FLAG, product work, not config)
- Thrust/Speed step products are flat per band: 18 R$ for levels 0-3, 36 R$ for 4-7, 79 R$ for 8-10, 149 R$ for 11-13.
- Cash cost inside each band spans: 18 R$ covers 15 to 2000 cash (x133); 36 R$ covers 6e4 to 1.5e9 (x25,000); 79 R$ covers 2.5e10 to 2e11 (x8); 149 R$ covers 1.8e13 to 1.6e15 (x89).
- Early steps are cheap in Robux relative to cash; late steps are effectively out of cash reach. Fix = one product per level (owner creates in Creator Hub).
- ThrustMult ladder (tier-based, not stacking) costs 5 / 9 / 19 / 29 R$ = x4 Thrust permanently for 62 R$. The pacing sim shows x4 moves the Speedrunner from Candy 5.1 h to 3.2 h. A single ThrustStep is 18 R$ for one level. Owner should confirm this price vs value is intended.

## Reward inflation
- Daily 31 days: IncomeMin sum 260 min (about 4.3 h of income), plus boosts and eggs. Modest.
- Wheel: expected prize about 7 min of income per spin (26 % 5 min, 18 % 15 min, 10 % 30 min), plus boosts and eggs. One free spin per day. Modest.
- Free reward and Starter: one-off. No change.

## Pacing model issues (not design)
- Speedrunner (rush 1200) never reaches Forest in the model (Forest median inf), so rebirth never fires. Probably a bot artifact; not verified. TODO(model).
- Index 89 species in pacing vs 90 in content. Off-by-one in the model; not verified.

## TAE comparison
TAE vault pacing notes were not re-read in this pass. UNVERIFIED against TAE. Use the TAE Compare R8 notes in a follow-up.

## Config changes
Commit cec9baa: guardian Pursuit (Lagoon 425, Jungle 475, Candy 530), Candy LungeMult 1.05, Candy RecSpeed 720. Other changes: none. No change was clearly right while keeping every owner ruling. Proposals are in FIX_ROUND_2026-10-17.md.

## Repo note
Other seats have uncommitted work in UfoConfig.luau (ASSIST bands, PET_WEIGHT SCALE_MAX 2.5), UfoServer.luau (analytics "BuildSkew" test FAIL), UfoPlotServer, UfoSim, UfoShop and local/run_tests.luau. Not mine; not committed here.
