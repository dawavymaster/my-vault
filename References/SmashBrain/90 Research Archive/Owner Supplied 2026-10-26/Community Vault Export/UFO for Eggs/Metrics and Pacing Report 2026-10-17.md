> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: report
updated: 2026-10-17
status: files only (no Studio); sim = local Lune, live UfoConfig at commit c93034e
tags: [ufo-for-eggs, metrics, pacing, retention, analytics]
---
# Metrics and Pacing Report (2026-10-17, metrics agent)
Owner: "test how fast a player could complete the game because we need good metrics for our entire game - the stats on the Roblox developer page."
Labels: **VERIFIED** = from a sim I ran (`lune run local/run_tests.luau pacing_sim`, also `economy_sim`, `zone_guardian_sim`, `timing_sim`) or a doc/config I read. **ESTIMATE** = worked out from those numbers, and the formula is given. Game is not live, so our dashboard numbers are 0. The benchmarks below are from the owner's screenshot.

## 0. The benchmarks we are aiming at (owner screenshot, 7-day)
| metric | 50th pct | 90th pct | our target |
|---|---:|---:|---|
| Average playtime | 13.1 min | 31.2 min | >= 25 min |
| D1 retention | 9.02 % | 15.60 % | >= 15 % |
| D7 retention | 0.81 % | 2.61 % | >= 2.5 % |
| Payer conversion | 0.45 % | 2.20 % | >= 1.5 % |
| ARPPU | 62.7 R$ | 259.2 R$ | >= 150 R$ |
| Play-through rate (PTR) | 2.08 % | 4.58 % | >= 4 % |

## 1. How the sim works (new `pacing_sim` section in run_tests.luau, report only)
It uses the same model as `economy_sim`: greedy cheapest upgrade first, the real pen / Active slot / sell / hatch timer / Index reward rules, and run time = board + meter + launch + extract + escape + walk. On top of that it adds launch-band mixes, a chance of being caught, AFK breaks, the Index milestone cash bonus, rebirth (C.REBIRTH rules) and a "new goal" timeline for the first 30 min. Results are medians over 9 seeds (3 seeds for the 72 h rebirth runs).
| profile | launches (WEAK x0.5 / GOOD x0.75 / GREAT x0.9 / PERFECT x1) | walk + place per run | switch train <-> run | caught | AFK |
|---|---|---:|---:|---:|---|
| Speedrunner | 100 % PERFECT | 8 s | 3 s | 0 % | none; best of 4 "rush" settings (my stand-in for the best upgrade order) |
| Good player | 10 / 30 / 40 / 20 % (economy_sim's "player who is trying") | 12 s | 6 s | 0 % | none |
| Average kid | 31 / 36 / 22 / 11 % (= **timing_sim STANDARD**, VERIFIED) | 20 s | 10 s | 10 % (ESTIMATE: zone_guardian_sim Average bot escapes 100 %, Poor bot 23-92 %) | 2 min every 10 min |
The sim does NOT include the tutorial, playtime gifts, daily rewards, wheel, quests or boosts. Those are all OFF today (`C.RETENTION_READY = false`, VERIFIED UfoConfig:322).

## 2. Time to complete
### 2.1 First egg in each zone (F2P, no rebirth)
| # | zone | Speedrunner | Good player | Average kid | label |
|---:|---|---:|---:|---:|---|
| 1 | Farm | 0.4 min | 0.4 min | 0.5 min | VERIFIED |
| 2 | Forest | 4.4 min | 5.2 min | 6.5 min | VERIFIED |
| 3 | Desert | 15.1 min | 18.5 min | 22.0 min | VERIFIED |
| 4 | Frozen | 42 min | 56 min | 1.66 h | VERIFIED |
| 5 | Dino | 1.63 h | 1.89 h | 3.33 h | VERIFIED |
| 6 | Lagoon | 2.65 h | 3.09 h | 4.75 h | VERIFIED |
| 7 | Jungle | 3.84 h | 4.25 h | 6.16 h | VERIFIED |
| 8 | Candy (end of the live game) | **5.37 h** | **6.17 h** | **8.65 h** | VERIFIED |
| 9 | Volcano (planned) | 7.3 h | 8.3 h | 11.7 h | ESTIMATE |
| 10 | Abyss (planned) | 10.0 h | 11.5 h | 16.1 h | ESTIMATE |
| 11 | Sakura (planned) | 13.9 h | 16.0 h | 22.4 h | ESTIMATE |
| 12 | Cosmic (planned) | 19.3 h | 22.2 h | 31.1 h | ESTIMATE |
ESTIMATE formula for zones 9-12: Good = Content Plan target `T(n) = 2 h x 1.39^(n-5)` (7.5 / 10.4 / 14.4 / 20 h) x 1.11. The 1.11 is the sim/target ratio I measured on zones 6-8 (185/168, 255/234, 370/324). Speedrunner = Good x 0.87 and Kid = Good x 1.40, the ratios measured at Candy. These only hold if the planned ladder rows (TT, UFO tiers 7-9) ship as written in the plan.
Cross-check: `economy_sim` (VERIFIED, same run) gives Good Candy 374.5 min against pacing_sim's 370.0. The 1 % gap comes from the Index milestone bonus, which economy_sim leaves out.

### 2.2 Payers, rebirth, Index, max rebirth
| goal | Speedrunner | Good | Kid | label |
|---|---:|---:|---:|---|
| Candy with Thrust x4 product (29 R$) | 3.05 h | (economy_sim Good: 3.3 h) | - | VERIFIED |
| Candy with Thrust x16 product (199 R$) | **1.88 h** | - | - | VERIFIED |
| First rebirth (need 1.54M Thrust + Lagoon reached) | 3.03 h | 3.49 h | 5.14 h | VERIFIED |
| Rebirths done by 10 h / 24 h / 72 h | 6 / 10 / 13 | 5 / 10 / 13 | 4 / 9 / 13 | VERIFIED |
| Candy reached while rebirthing greedily (seed 1) | 7.8 h | 7.6 h | 12.8 h | VERIFIED (rebirth slows the zone race) |
| Gap between rebirth 12 and 13 | 15.6 h | 16.8 h | 17.7 h | VERIFIED |
| Max rebirth (25) | >= 6,300 h | >= 6,300 h | more | ESTIMATE: the last one alone = need(24) 25.8T / (top kit 162K Thrust/s x rebirth mult 7.0) = 22.7M s |
| Index found after 72 h | 32 / 56 | 37 / 56 | 35 / 56 | VERIFIED |
| Index 100 % | **never** in 72 h | never | never | VERIFIED |
| Index, if you could stay in each zone and hunt | 23.5 h total (Farm 924 runs = 7.2 h, Forest 752 runs = 7.2 h, Desert 4.2 h, Frozen 2.3 h, Dino-Candy 0.4-0.9 h each) | | | VERIFIED Monte Carlo of S.rollEgg x run time |
Why the Index never completes: a landing is `maxRange x band` and never shorter than 0.5 x range, so once Thrust grows you can never fly back to Farm or Forest. Farm Secret is 0.05 % and Forest Secret 0.1 % (VERIFIED C.EGGS.Odds), and you only spend a few minutes in each of those zones. Rebirth gives a short revisit after each reset, and that is still not enough.

## 3. First session (the 5-minute drop and the 90th-percentile playtime)
| check | Speedrunner | Good | Kid | target | label |
|---|---:|---:|---:|---|---|
| New goals by 5 min (upgrade bought / new zone / new species / rebirth) | 7 | 6 | 4 | >= 5 | VERIFIED |
| ... by 15 min | 17 | 17 | 15 | >= 10 | VERIFIED |
| ... by 30 min | 26 | 26 | 22 | >= 18 | VERIFIED |
| Longest stretch with no new goal, 0-20 min | 193 s | 202 s | **265 s** | <= 120 s | VERIFIED |
| ... where it starts | 11.2 min | 11.7 min | 12.9 min | | VERIFIED: Forest -> Desert Thrust grind (gate 5,000 Thrust) |
| Hatch waits on the first good eggs | Common 15 s, Uncommon 45 s, Rare 90 s, Epic 5 min | | | | VERIFIED C.HATCH |
So the first 10 minutes are dense (tutorial, then Forest at 4-6.5 min). There is a dead stretch of about 3-4.5 min at 11-16 min, and then Desert at 15-22 min is the natural end of session 1. An average kid at 31-min sessions stops between Desert and Frozen. That is good unfinished business, because Frozen is 35-78 min away.

## 4. Dashboard metric -> what drives it here -> how we measure it (funnels/events built in 397cf5e, VERIFIED `Analytics Plan.md`)
| metric | what drives it in UFO for Eggs | measured by |
|---|---|---|
| **Average playtime** | First 60 s must reach a launch and an extraction (MTH). Then a new goal every 1-2 min, no dead time at 11-16 min (sec. 3), playtime gifts at 2/5/10/15/25/40/60/90/120 min, and hatch timers running while you train. | `Session` funnel (Joined, Min2, Min5, Min10, Min20, Min30, Min60), custom `SessionEnd` (minutes; fields tut / run state / EggWaiting), `Onboarding` funnel (10 steps), `Run` funnel (Board -> Hatched) |
| **5-min drop / First Play Bounce** | Tutorial order (launch first), the time to the first chicken and the first cash, and a readable timing meter (kid mix: 31 % WEAK, VERIFIED) | `Onboarding` funnel step-to-step drop; `Session` Joined -> Min2 -> Min5; custom `TutStep`, `BoardRefused`, `Launch` by band |
| **D1** | Unfinished business when the session ends: the next zone gate number on the bar (Desert -> Frozen), an egg still growing (Epic 5 min / Legendary 15 / Mythic 30 / Secret 60 min), an Index row at 3/7 or 6/7, offline cash (24 h x 10 %, VERIFIED C.OFFLINE), Daily day-2 reward and the day-7 Moonbeam Saucer shown from day 1. | Custom `ReturningPlayer`, `OfflineCollect`, `Daily` funnel Day 1 -> Day 2; `SessionEnd` field EggWaiting; `Zones` funnel + `ZoneFirstReach` (minutes since join) |
| **D7** | Long goals: zones 4-8 (1-9 h), the first rebirth (3-5 h), rebirths 2-10 (one every 1-3 h), Index milestones, the 7-day streak, leaderboards (TOP CASH/S, FURTHEST LAUNCH). | `Daily` funnel Day 1..7, `Rebirth` funnel (Ready, Opened, Rebirthed), `Zones` funnel late steps, `Runs` funnel Run25/50/100, `IndexClaim` |
| **Payer conversion** | Pain points: the Thrust grind before a gate (x2 Thrust 15 min 9 R$, Thrust Multiplier 5-199 R$), hatch waits (Hatch Now 3-25 R$, Grow All 49), a full pen / benched pets (+1 Active / Bigger Pens 5-149), offline (x3 Offline 12), Starter Pack 19. The first offer should come right after the first gate wall, never in the tutorial or during a run. | `Shop` funnel (Opened -> Prompted -> Bought, field Product/Pass/Gift + key), custom `Bought`, `ProductRefused`, Economy events (IAP source by SKU) |
| **ARPPU** | Price mix (VERIFIED C.Products / C.Passes): many 3-49 R$ impulse buys, plus passes at 99/149/199/249, plus Thrust x12/x16 129/199, plus Cash Vault 199. To reach 259 R$ a payer needs about one pass plus 3-5 small buys. Ladders (Thrust tiers, Active slots, Pens) are what pull players back for repeat buys. | Economy events IAP SKU; `Bought` {kind, key}; `PassOwned`; Shop funnel field 2 |
| **PTR** | Icon, thumbnail and title only (Retention plan sec. 4: UFO beaming a glowing Rainbow egg, angry Honkzilla; true numbers like "$1.08M/s"). Nothing in-game moves it. Ads at $15-25/day buy the first data. | Not in our events. Creator Dashboard Acquisition (impressions -> plays). Our `Session` Joined count is the plays side. |

## 5. Tuning recommendations (aim: 90th percentile)
| # | change | why (number) | where |
|---:|---|---|---|
| 1 | **Turn on Rewards / Gifts / Daily / Wheel / Quests** (`C.RETENTION_READY = true`) once their windows pass the UI checker | Today the only "come back tomorrow" hooks live are offline cash and egg timers. 90th-pct D1/D7 games all have a daily streak and playtime gifts. The gifts at 10 and 15 min land right on the 11-16 min dead stretch. | UfoConfig:322 (owner OK, Retention plan Q1) |
| 2 | **Fill the 11-16 min gap**: add one goal there, e.g. Forest gate 500 -> Desert 5,000 is a x10 jump. Either add a mid-goal (UFO Tier 2 at $2,500 shown as "NEXT"), or lower Desert NeedThrust to ~3,500 (effect not simmed - re-run pacing_sim). | Longest no-goal gap 193-265 s vs a 120 s target (VERIFIED). | C.UFO_TIERS / ZONE_DEFS Desert, then re-run economy_sim (window Forest 4-6.5 min stays) |
| 3 | **Make the Index finishable** (D7 goal): either Farm/Forest Secret 0.05/0.1 % -> 0.5 %, or "Index eggs" (the zone's missing species) as Daily day 3/5, wheel and gift prizes, or a "land short" option (choose a zone) | Index 100 % = never in 72 h (VERIFIED). A collection nobody can finish is not unfinished business, it is a wall. Target: 100 % at ~20-30 h. | C.EGGS.Odds Farm/Forest; C.Daily; C.WHEEL |
| 4 | **Rebirth curve**: NEED_GROWTH 2 -> 1.6 (or cap MAX at ~15) | Rebirth 13 -> 14 already takes ~16 h, and the 25th is >= 6,300 h (ESTIMATE). Rebirths 14-25 are fake goals. With x1.6, rebirth 25 needs 1.54M x 1.6^24 = 122B Thrust. At the top kit (162K/s x 7.0 = 1.13M/s) the last rebirth takes ~30 h (ESTIMATE = 122B / 1.13M/s), so the whole ladder becomes a long but real D7-D30+ goal. Confirm with pacing_sim. | C.REBIRTH; re-run pacing_sim |
| 5 | **Rebirth must not slow the zone race much**: show "Rebirth after Candy recommended" or make the R1 need Jungle-based | Greedy rebirth reaches Candy at 7.6 h vs 6.2 h without it (VERIFIED). Kids will rebirth as soon as the tile bounces. | UfoRebirth window text / C.REBIRTH.GATE_ZONES |
| 6 | **Ship zones 9-12 before payers run out**: Thrust x16 finishes the live game in 1.88 h (VERIFIED) | A whale finishes all 8 zones in their first session. That puts conversion and ARPPU at risk, because buyers have nothing left to want. With 12 zones Cosmic sits at ~6.8 h for x16 (ESTIMATE = 19.3 h x 1.88/5.37). | Content Plan wave 2 |
| 7 | **Kid timing help**: the kid mix is 31 % WEAK on STANDARD (VERIFIED). Keep ASSIST for 3 launches (VERIFIED C.TIMING) and consider 5. | Kid Desert 22 vs Good 18.5 min. A WEAK run at x0.5 range is also the most common "boring" result. | C.TIMING.ASSIST_LAUNCHES |
| 8 | **Session 2-7 depth check**: at 30 min/day (90th pct playtime), Good is at ~Lagoon by day 7 (3.1 h) and Kid at ~Dino (3.3 h) | Content depth is fine for normal players (ESTIMATE = 7 x 30 min against sec. 2.1). The risk is only for no-lifers and payers (rec. 6). | none |
| 9 | **First paid offer after the first wall** (x2 Thrust 9 R$ shown at the Desert gate, ~12-18 min) plus Starter Pack 19 in session 2 | Conversion needs the pain to be felt first (MTH). The Retention plan forbids shop prompts in session 1, so show the offer and do not prompt. | Retention plan sec. 2 placement |
| 10 | **Before launch**: create the products (all `Id = 0` today, VERIFIED) and the icon + 3 thumbnails, and run ads $15-25/day x 5 days | PTR gates everything. Without products, conversion = 0. | owner (Roblox page) |

## 6. Is the game too fast or too slow?
| question | answer |
|---|---|
| Speedrunner finishes the live game | 5.4 h F2P, 3.05 h with Thrust x4, **1.9 h** with x16 (VERIFIED) |
| Normal players | Good 6.2 h, Kid 8.7 h of play = 12-17 days at 31 min/day (ESTIMATE) -> fine for D7 |
| Content-runs-out risk | Real for payers and speedrunners (under 2-5.5 h). After Candy only rebirth is left: 1-2 h apart up to rebirth ~8, then 5-17 h apart, and 25 is unreachable. |
| With zones 9-12 | Speedrunner 19 h, Good 22 h, Kid 31 h (ESTIMATE). That is inside the plan's 15-25 h window for Good. |
| Verdict | **Early game pace is right** (Forest ~5 min, Desert ~18 min, Dino ~2 h, inside the TUNING 7.10 asserts). **The end is too short for payers** and the **post-game is broken**: Index can't be finished and rebirths 14-25 are unreachable. Fix items 3, 4 and 6 first. |

## 7. Reproduce
`C:\Users\<user>\tools\bin\lune.exe run run_tests.luau pacing_sim` in `.tools\UFOForEggs\local` (~25 s, report only; never fails on numbers; not part of `all`). Section `PACING / METRICS (2026-10-17)` in run_tests.luau (commit c93034e). `check.ps1 fast` PASS after the change (VERIFIED).
