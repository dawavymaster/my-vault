> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
seat: COMPARER (R7)
updated: 2026-10-18
tags: [ufo-for-eggs, audit, tae-compare, onboarding, pacing, rewards, monetization, social, events, sound, juice]
---
# TAE Compare R7 2026-10-18 (UFO for Eggs vs Throw an Egg)

Read-only compare. No code edited, no Studio used, no lock taken. Scope = everything except animal models: first 5 minutes, core loop feel, progression pacing, rewards cadence, monetization, social, retention, events, sound and juice. R6 covered HUD / menus / hatch / map and is not repeated here except where R6 is now wrong (section 1).

Tags: **VERIFIED** = read in a file or ran it today (file or command named). **ASSUMED** = inferred from code or notes. **UNVERIFIED** = needs a Studio or phone check, or TAE has no evidence either way. Severity: H = a first-session player or the owner feels it, or it is a compliance / money risk; M = a kid notices; L = polish.

Owner rulings win over TAE (section 5). TAE's sound, timers, rebirth cost and social features are UNKNOWN in our research (`Throw an Egg Research.md`, "Still UNKNOWN"), so for those rows the only copy target is the owner's own list (`Sound Requirements 2026-10-17.md`), not TAE.

## 0. Evidence used
- TAE: `Throw an Egg 1to1 Reference.md` (frames TAEUI_02/06/08/16, TAECHASE_02, OVH_xx), `Throw an Egg Research.md` (Systems, Still UNKNOWN, Gap fill), `audits\TAE Copy Audit 2026-10-17 - R4 Onboarding.md` (timeline table).
- Ours, sims run today (Lune, read-only, `C:\Users\<user>\tools\bin\lune.exe run run_tests.luau pacing_sim` and `economy_sim`; `run sfx_lint.luau`): all printed PASS. Numbers in section 2 are today's output, not the 10-17 report.
- Ours, code read: `UfoConfig.luau` (C.REBIRTH 1060, C.SLICE 398, Zones 403-428, C.EVENTS 1255, C.Daily 1300, C.Products 1358-1384, C.Passes 137-186, C.Offers 1397, C.Codes 313, C.Leaderboards 347, C.WHEEL 1081, C.Music 998), `UfoRun.luau` (luck counter 676, meter bands 382-522), `UfoUI.luau` (sfx, topStack 804-1035), `UfoWorldBuilder.luau` (podium removed 2314, 2507), `UfoPlotServer.luau` (F.ONB 56-73, 2753).
- Owner: `OWNER_FEEDBACK_2026-10-17b.md` (items 1-18, 27, 32, 48), `OWNER_FEEDBACK_2026-10-18.md`, `DECISIONS.md` (lines 80, 120, 123, 132), `STATUS.md` (10-17 and 10-18 lines).

## 1. Corrections to earlier audits (do these first)
1. **R6 S1 (shop prices differ from config) is dropped.** Owner ruling in `DECISIONS.md` 2026-10-18: "The R6 price mismatch (99 vs 90) is ASSUMED to be Managed Pricing at work. Do not change the config prices." Do not chase it. Our config prices are the owner's batch-2 numbers (VERIFIED).
2. **R6 H2 (Rebirth tile has no label) is done** in c294b14 ("Rebirth tile always says 'Rebirth'", STATUS 10-18 HUD fit pass). Still UNVERIFIED on a phone.
3. **R6 hatch title over side tiles (top-10 #1)** has a code fix in c294b14 (0.60 centre band, height cap under 500 px high / 900 px wide, `U.sideClear`). Phone shot still UNVERIFIED (STATUS: 390x844 / 844x390 / 480x320 not shot).
4. **FIX_ROUND_2026-10-17 "PODIUM (9c95ada): wire the dancing #1 avatar" is superseded.** Owner FB item 24 says "remove the podium" (10-17b) and DECISIONS line 123 lists it as a reversal. Code already has the podium removed (`UfoWorldBuilder.luau` 2314, 2507 VERIFIED). Close that FIX_ROUND item; do not re-add.
5. **The 10-17 Metrics and Pacing Report numbers are stale.** It says first rebirth at 3.5 h (Good) and gated on Lagoon. Config today gates on Forest (x2 of 400 Thrust = 800) and the first rebirth lands at about 7 min (section 2). The R4 decision (DECISIONS 2026-10-17, "rebirth x2 -> x1.6 / Forest gate") is the live rule.

## 2. Progression pacing: today's sim numbers (VERIFIED, run 2026-10-18)

| profile | Forest | Desert | Frozen | Candy | first rebirth | rebirths by 10 h / 24 h / 72 h | Index 100 % |
|---|---:|---:|---:|---:|---|---|---|
| Speedrunner (rush 1200) | inf (never) | 13.4 m | 38.7 m | 309 m | **never** (sim anomaly, see P5) | 0 / 0 / 0 | 44 / 89 by 72 h, never |
| Good (rush 600) | 4.3 m | 15.9 m | 56.3 m | 320.5 m | **0.12 h (7 min)** | 19 / 22 / 25 | median 49 h (seeds 35-53 h) |
| Kid (rush 600) | 6.2 m | 20.9 m | 90.6 m | 463.6 m | **0.16 h (10 min)** | 17 / 21 / 25 | median 58 h (41-57 h, 2 never) |

- economy_sim (VERIFIED): median first egg Farm 0.4 m, Forest 4.9 m, Desert 15.7 m, Frozen 55.7 m, Dino 115.6 m, Lagoon 174.9 m, Jungle 257.6 m, Candy 361 m. Paid Thrust x4: Candy 3.1 h. The economy_sim gate was re-baselined on 10-18 (STATUS).
- Max goals gap 0-20 min (VERIFIED): Good 120 s, Kid 120 s, Speedrunner 152 s. The 10-17 report had a 265 s kid gap at 11-16 min. The 120 s target is met now.
- Rebirth need (VERIFIED): R1 800 Thrust, R2 1.6K, R5 12.8K, R10 409K, R25 13.4B.
- Index target (ASSUMED, owner rule): DECISIONS 2026-10-17 aims for "Index finishable in ~20-30 h". The sim says 49 h (Good) and 58 h (Kid). Gap, see P2.
- TAE pacing: no numbers in our research (rebirth requirements, egg timers, zone gates all UNKNOWN). So there is no TAE row to compare pacing against. The only copy decision is "first rebirth early, like TAE, within minutes" (STATUS 10-17 R4), and that TAE fact is ASSUMED.

## 3. Gap tables

Columns: # | Area | TAE does | We do | Fix (file / module) | Sev | Tag

### 3a. First 5 minutes / onboarding
| # | Area | TAE does | We do | Fix | Sev | Tag |
|---|---|---|---|---|---|---|
| O1 | Clutter in the first second | Only the next step + Speed / Power / Money + egg / paw + hotbar. Everything else waits for tutorial end (TAEUI_02) | At t=0: event banner, X2 CASH offer, event chip, pet tile "0/", Money Boost +0 %, Speed/Thrust/Money 0 (R4 timeline, code read) | UfoHud.luau: hide the side offers (C.Offers When), event chip, pet tile and stats until the tutorial step set in UfoClient.luau is done. C.Offers in UfoConfig.luau 1397 | H | VERIFIED (code + R4 frame V12_HUD_start); fix UNVERIFIED in Studio |
| O2 | Tutorial complete = modal | "TUTORIAL COMPLETE!!!" as big white text over the player, no modal (TAEUI_06) | 620x440 modal with CLAIM! that blocks the view while training still runs (UfoClient.luau tutorial end, R4 row 75-77) | Replace the modal with a floating `U.announce`-style text over the player and let the reward come as the existing feed line. Owner rule FB item 6: no claim popups | H | VERIFIED (R4 code read; TAEUI_06 frame) |
| O3 | Step after first hatch | "Earn cash: $6 / $15" then "throw again" (R1 TAE timeline) | "Earn cash: $4 / $15" with chevrons to the parked UFO 60-180 studs away; 19 s idle; no "launch again" (R4 rows 26-45) | UfoClient.luau tutorial steps (~396-427): add a "Launch again!" step with the pad chevron, and show the cash target in the same line. Re-check the funnel order in UfoPlotServer.luau F.ONB (56-73) | H | VERIFIED (R4 timeline, code); ASSUMED impact |
| O4 | Tutorial overload | Buttons come in as the tutorial proceeds (TAE: one at a time) | Left grid, wheel, offers and Index "!" all appear in one frame at tutorial end (R4 row 77-95) | UfoHud.luau: stagger the reveal (0.15 s each) | M | VERIFIED (R4) |
| O5 | "RUN!" with no how | Single line "Escape the Tsunami!" with the controls shown elsewhere (TAE research, VERIFIED frames) | "RUN!" 46 px, "Hold W to fly home - A / D to steer" at 13 px on a 480-wide phone (R4 row 16-19). Integrator changed the step to "Hold forward to fly home!" (STATUS 10-17) | UfoEscape.luau 190-199: touch wording ("Hold GO to fly home") at 26 px minimum; hide the pill once the stick moves | M | VERIFIED (R4 code); touch fix UNVERIFIED |
| O6 | Trainer boards fill the screen edges | TAE has no giant boards at spawn (1to1 frames) | Two navy trainer boards 8 x 5 studs at 9 up, seen from 7 studs (UfoConfig 705 per R4) | UfoWorldBuilder.luau trainer sign: smaller or set back | L | VERIFIED (R4 code read) |
| O7 | Walk to the first launch / pen | Walk 10-12 s on white chevrons to the throw zone | Pad to pen door 3-8 s each way (R4 distances), spawn at own pad since 10-17 | None. We are faster. Keep | - | VERIFIED (R4) |
| O8 | Meter hints | One line "Tap to Throw!" | Three hints in R4 (line, tip, "Click to Launch!") | Done: MeterTip removed, one caption (c294b14, STATUS 10-18). R6 O3 closed | - | VERIFIED (code) / UNVERIFIED (phone) |

### 3b. Core loop feel
| # | Area | TAE does | We do | Fix | Sev | Tag |
|---|---|---|---|---|---|---|
| L1 | Launch power meter | 5 stacked segments, fills bottom-up, label "Tap to Throw!", rating "PERFECT!" / "EXCELLENT" (TAEUI_16, TAECHASE frames) | 4 bands WEAK / GOOD / EXCELLENT! / PERFECT! with lilac / gold / green shading (UfoRun.luau 382-522). Amber fill at 0 % (R6 O4). Mid-fill frame not captured | Capture one mid-fill frame in Studio; no code change proposed yet | L | VERIFIED (code); colour UNVERIFIED |
| L2 | Luck while flying | Luck x6.1 under the bar's left end; gold luck rings add luck (TAECHASE_02, research VERIFIED) | Built: luck counter and gold hoops (UfoRun.luau 676-702, "TAE TAECHASE_02") | None. Parity in code; Studio check on the next run | - | VERIFIED (code); live UNVERIFIED |
| L3 | Egg size count-up at landing | Multiplier counts up 1.8x -> 10x -> 24x while the camera holds the egg (research VERIFIED) | Count-up exists (R4: COUNT_AT 0.8 s, shot at 3.0 s, egg reveal) | None | - | VERIFIED (R4) |
| L4 | Chase | Tsunami wall (no creature). Run home before it reaches you (research, VERIFIED) | Guardian Honkzilla out of the ground with the egg, chases continuously, catches the UFO instantly (owner FB 10-17, 10-17b item 42) | Keep. Owner ruling. (R6 and R4 did not treat this as a gap) | - | VERIFIED (owner ruling) |
| L5 | Throw vs launch | Player throws from a zone with a Throw button (VERIFIED frames) | UFO auto-launches from the pad with a timing meter (owner ruling: UFO launch) | Keep. Owner ruling | - | VERIFIED |
| L6 | Run hazard feedback | "Caught" red line (TAE) | "Caught!" wording and the red flash (owner FB item 12). Flash is 0.25 s at alpha 0.2 (juice audit) | Owner wording done. Flash cap per juice audit still open (see J4) | L | VERIFIED (owner item 12) |

### 3c. Progression pacing
| # | Area | TAE does | We do | Fix | Sev | Tag |
|---|---|---|---|---|---|---|
| P1 | First rebirth time | "Rebirth" exists (7+ tiers, Skip Rebirth 1-7). Requirements UNKNOWN (research) | First rebirth at 7 min (Good) / 10 min (Kid), 25 rebirths by 72 h, 19 of them by 10 h (section 2). R4 decision chose "first rebirth early like TAE" on an ASSUMED TAE fact | Owner call. Default: keep the R4 rule until a real TAE timing is captured. If the owner wants a later first rebirth: raise C.REBIRTH.GATE_ZONES from Forest to Desert (UfoConfig 1060) and re-run pacing_sim + economy_sim | H | VERIFIED (sim); TAE side ASSUMED |
| P2 | Index completion | Index / collection exists (our research has no TAE completion time) | Index 100 % median 49 h Good, 58 h Kid (sim); our own goal 20-30 h (DECISIONS 2026-10-17) | UfoConfig.luau C.INDEX_EGG (missing-species eggs), C.LANDING_CHOICE (1397 area); then re-run the sim gate | H | VERIFIED (sim) |
| P3 | Dead stretch at 11-16 min | n/a | Gone in today's sim (max gap 120-152 s; 10-17 report had 265 s) | None | - | VERIFIED (sim) |
| P4 | Forest -> Desert grind | Unknown | Desert gate 4800 Thrust is the 11-16 min wall (metrics report) | None now (already the 10-17 change) | L | ASSUMED |
| P5 | Speedrunner never rebirths | n/a | Sim: speedrunner "first never", Good first rebirth 0.12 h. That gap is suspicious: the rush profile may not reach Forest need, or the rush sim's rebirth step is off | Check `local/run_tests.luau` pacing_sim rebirth block for the rush profile before any balance decision | M | VERIFIED (sim output); cause UNVERIFIED |
| P6 | Two pacing models disagree | n/a | pacing_sim Good Candy 320 m vs economy_sim 361 m (same config, different models). Metrics report said they match within 1 % | Note in the sim docs; not a balance bug by itself | L | VERIFIED (sim) |

### 3d. Rewards cadence
| # | Area | TAE does | We do | Fix | Sev | Tag |
|---|---|---|---|---|---|---|
| RW1 | Daily | 31-day calendar, "Day 1 Mystery Egg" style (research VERIFIED for calendar; rewards ASSUMED) | 31-day C.Daily, missed day resumes (UfoConfig 1300) | None. Parity. No auto-open (STATUS 10-18) | - | VERIFIED |
| RW2 | Playtime gifts | "Claim All Playtime Rewards" (research VERIFIED) | Gifts every <= 2 min from 8 to 21 min, up to 2 h (C.Gifts 47-50). Claim All Gifts 49 R$ | None. Parity | - | VERIFIED |
| RW3 | Wheel cadence | Wheel with a 23 h 30 m countdown on the HUD icon (OVH_01, TAEUI_12 VERIFIED) | 1 free spin every 15 min of play, banked up to 5 (C.WHEEL 1081). Owner kept play-time cadence (STATUS 10-17: "until the owner says otherwise"). HUD has "Spin (2)" but no timer (R6 H3 still open) | Owner call: keep 15 min or go to daily. Either way add a next-spin timer to the wheel icon (UfoHud.luau ~301, UfoWheel.luau). Our cadence is about 96 spins a day vs TAE's 1; watch reward inflation in economy_sim | M | VERIFIED (config, frames); cadence call = owner |
| RW4 | Index claim | CLAIM ALL with "+25 % Money Boost" footer (OVH_02) | Same footer, CLAIM ALL; per-card claim added (owner FB item 45 wants per-animal claim working) | None; R6 I2 layout still open | M | VERIFIED (R6) |
| RW5 | Free rewards chest | Chest + "FREE REWARDS" board (1to1 frames) | Free Reward window, Buttercup Calf animated (owner FB 15, 26) | Check the chest model with the owner (items 15, 26 are owner items) | L | VERIFIED (owner items) |

### 3e. Monetization (Managed Pricing is on: no price numbers are compared)
| # | Area | TAE does | We do | Fix | Sev | Tag |
|---|---|---|---|---|---|---|
| MO1 | Paid random compliance | Paid random items show odds in TAE? UNKNOWN | `Random = true` on Luck2x, ServerLuck, BoostLuck15, WheelSpins. Config comment at UfoConfig ~1358: "server: UfoServer grant swap, TODO" = the restricted-player swap to NoRandomReward is NOT built | UfoServer.luau grant path: when PolicyService says restricted, swap Random products to NoRandomReward before grant. Owner rule: paid random blocked for restricted players (CLAUDE.md, Design Rules) | H | VERIFIED (config comment); build state UNVERIFIED (grep for the swap was not run) |
| MO2 | Starter Pack definitions | TAE sells a starter (1to1 frames) | Two `Starter` definitions in config: C.Passes line 148 (Price 19, Id 0) and C.Products line 1360 (Price 49, Id 3719342366). The later one wins for C.Products; the Pass row is dead | Delete the dead Pass row (UfoConfig 148) after checking nothing reads C.Passes.Starter | L | VERIFIED (config read); effect ASSUMED |
| MO3 | Pass vs product model | Game passes: none, everything is dev products (research VERIFIED) | C.Passes (VIP, 2x Cash, 2x Luck, Fast Hatch, Auto Hatch, Bigger Pen, +2 Active) all Id 0 = not sold. Products = dev products. | Keep products. Remove or hide the unsold pass rows at release so the owner does not create them by mistake | L | VERIFIED |
| MO4 | Offer stack | TAE: Starter Pack top-right + X2 Speed (OVH frames) | 4 side offers (Starter, Pro, X2 Cash, X2 Hatch) + Skip Hatch on every growing egg + Grow All + Hatch Now | Covered by O1 (show offers after the tutorial) | H | VERIFIED (code) |
| MO5 | Skip Rebirth ladder | Skip Rebirth 1-7 products (research VERIFIED) | Skip Rebirth I-VI, 129 / 249 / 499 / 999 / 1999 / 3999 (owner batch 2, DECISIONS 10-17) | None. Parity | - | VERIFIED |
| MO6 | Pro Pack / 5X VALUE | PRO PACK 5X VALUE (OVH_25) | ProPack 99 R$, Tag "5X VALUE", after Starter (config 1366, 1399) | None. Parity. Price per Managed Pricing | - | VERIFIED |
| MO7 | Odds on paid random | n/a | DECISIONS 2026-10-16: paid random shows odds (wheel odds strip). Odds strip present in shop (R6 S4) | None | - | VERIFIED (R6) |

### 3f. Social
| # | Area | TAE does | We do | Fix | Sev | Tag |
|---|---|---|---|---|---|---|
| SO1 | Leaderboards | Robux Spent and Top Rebirths boards in the world (1to1 frames VERIFIED) | TOP CASH/S, FURTHEST LAUNCH, TOP REBIRTHS (C.Leaderboards 347-352). Podium removed (owner FB 24). Weekly Top Spenders board exists (R6 H6) | None. Parity. Owner removed the podium | - | VERIFIED |
| SO2 | Friend boost | "Friend Boost +0 %" stat line (OVH_01/02 VERIFIED) | "Money Boost +0 %" stat (R6 H4). No friend mechanic | Owner call. Keep "Money Boost" until asked | L | VERIFIED |
| SO3 | Codes | Codes exist in TAE? UNKNOWN (research: no code list found) | C.Codes: WELCOME, RELEASE (golden Farm egg, expires 2030) | None. No TAE target | - | UNVERIFIED (TAE) |
| SO4 | Trading | Not in TAE (research UNKNOWN) | Trade = false (C.Trade). Template off | Keep off; no TAE target | - | VERIFIED |
| SO5 | Live player panel | Top-right People / Money / Rebirths / Power list (OVH_11, OVH_12) | None (R6 H5, owner call: no dedicated scores, DECISIONS 10-17) | Owner call | M | VERIFIED absent |
| SO6 | Server luck (social boost) | "2x / 4x / 8x Luck for 15 min, affects the whole server" (research VERIFIED from product names) | ServerLuck 36 R$, Random, 15 min (C.Passes line 162). HUD tile for it not checked | Check that a server-luck HUD state exists in UfoHud.luau when active | M | VERIFIED (config); HUD UNVERIFIED |

### 3g. Retention hooks
| # | Area | TAE does | We do | Fix | Sev | Tag |
|---|---|---|---|---|---|---|
| RE1 | Offline earnings | Yes, with x3 Offline product (research VERIFIED) | OfflineX3 12 R$, welcome-back card, 24 h x 10 % (metrics report) | None. Parity. Owner: no popup on join (FB 6) | - | VERIFIED |
| RE2 | Unfinished business at session end | Not measured | Next zone gate on the bar, eggs still growing (5-60 min timers), Index rows at 3/7 or 6/7, Daily day 2 preview (metrics report sec. 4) | None. Keep | - | ASSUMED (design) |
| RE3 | Wheel as a daily hook | Daily spin with timer (VERIFIED frames) | Play-time wheel (see RW3) | Covered by RW3 | M | VERIFIED |
| RE4 | Retention ON | n/a | RETENTION_READY = true (UfoConfig 371). Shop, Wheel, Quests, Rewards follow it | None | - | VERIFIED |

### 3h. Events
| # | Area | TAE does | We do | Fix | Sev | Tag |
|---|---|---|---|---|---|---|
| EV1 | Event types | Gold Event (whole map gold, VERIFIED frames) and Toxic (grey + green acid, VERIFIED frames); server luck boosts | Meteor, Gold Rush, Toxic Fog, Ruby Night, 2x Hatch every 20 min for 6 min, UTC-aligned, no repeat (C.EVENTS 1255) | None. Parity or better | - | VERIFIED |
| EV2 | Event bar only while ACTIVE | Shows the live event | Owner FB 9 and 48: bar only while active, tags match the live event. Config BOARD_TEXT "%s IN %s" (UfoConfig 1266) is for the world arch board, and R4 saw "Gold Rush In: 10:55" on the HUD banner at join. Whether the HUD bar still shows "IN" text was not checked | UfoHud.luau ~1182: confirm the HUD banner shows only the live event; keep the arch "IN" text only if the owner wants it (owner call) | M | VERIFIED (config, R4 frame); HUD state UNVERIFIED |
| EV3 | Event recolour on join | Gold map recolour at events (VERIFIED frames) | Map recolours within 1.5 s of join if the join lands in an event (R4 row 0-1, 30 % of joins). Owner FB 27 wants skybox / weather changes at events | Keep the owner's event look. Consider a 3 s delay after join so the first tutorial line reads first | L | VERIFIED (R4 code) |
| EV4 | Event sound | Event sound UNKNOWN | Event tile / banner sound not in the sound list | Owner sound list | L | UNVERIFIED |

### 3i. Sound and juice
| # | Area | TAE does | We do | Fix | Sev | Tag |
|---|---|---|---|---|---|---|
| J1 | Sounds overlap | Unknown (no audio reviewed, research) | No SoundGroup, no concurrency cap, no priority in `UfoUI.luau` (grep: no matches for SoundGroup / concurrency / MAX_SOUNDS). `U.sfx` throttles only the same name (0.04 s). Owner FB item 32: "Sounds never overlap" | UfoUI.luau U.sfx (near 204-213): add SoundGroups SFX / UI / Music / Ambience and a per-group cap (about 8 total, one per name); add a priority so a Must sound drops a Low one | H | VERIFIED (grep absent) |
| J2 | Music | n/a | C.Music now equals C.SFX.HubMusic.Id (UfoConfig 998), so hub music should play. RunMusic also listed. Not heard in any Studio run | Studio check: hub music plays, volume 0.7 (config 977). Owner Sound Requirements list for the tracks | M | VERIFIED (config); playback UNVERIFIED |
| J3 | Stacked confetti stings | n/a | Fixed: no Chime in U.confetti (UfoUI 1035) | None | - | VERIFIED (code) |
| J4 | Photosensitivity: lunge edge flash | n/a | Juice audit said 3.5 Hz (sin(now*22)) in UfoEscape.luau 293. Pattern not found by today's grep, so the line may have moved | Re-read UfoEscape.luau lunge flash and cap at 2 Hz; steady border under ReducedMotion | M | ASSUMED (juice audit); not re-found |
| J5 | Run VFX | Not measured | Run emitters now present: 2 ParticleEmitter refs in UfoRun.luau, UfoEscape.luau, UfoHatch.luau each (juice audit said zero). Confetti and burst exist | None now; more beats in Sound Requirements | L | VERIFIED (grep) |
| J6 | Reduced motion and shake | n/a | ReducedMotion read in UfoRun, UfoHatch, UfoUISound, UfoServer, UfoConfig. U.shake gated on Shake / ReducedMotion (UfoUI 313) | None. Done since the juice audit | - | VERIFIED |
| J7 | Sound key lint | n/a | sfx_lint PASS: 144 keys, 107 wired, 7 unused, 95 triggers, 33 pending other seats (run today) | Wire the 33 pending keys when their seats land | L | VERIFIED |

## 4. Top 10 fixes (ranked; appended to FIX_ROUND_2026-10-17.md)
1. **[H] Paid random restricted-player swap is a TODO** (MO1). UfoServer grant path. Compliance risk, not balance. VERIFIED config comment.
2. **[H] First-second HUD clutter** (O1, MO4). UfoHud.luau: hide offers, event chip, pet tile, stats until the tutorial step is done. VERIFIED code; Studio UNVERIFIED.
3. **[H] Tutorial-complete modal breaks the no-popup rule** (O2). UfoClient.luau: floating text over the player, not a 620x440 modal. VERIFIED code and TAEUI_06.
4. **[H] No "launch again" step after the first hatch** (O3). UfoClient.luau tutorial steps + UfoPlotServer.luau F.ONB order. VERIFIED R4 timeline; impact ASSUMED.
5. **[H] Sounds overlap, no groups or cap** (J1, owner FB 32). UfoUI.luau U.sfx. VERIFIED grep.
6. **[H] Index 100 % takes 49-58 h vs our own 20-30 h goal** (P2). UfoConfig C.INDEX_EGG / C.LANDING_CHOICE; re-run economy_sim. VERIFIED sim.
7. **[H] First rebirth at 7-10 min: owner call, and the Speedrunner "never" result needs a check first** (P1, P5). UfoConfig C.REBIRTH (1060). VERIFIED sim; TAE side ASSUMED.
8. **[M] Wheel has no next-spin timer; cadence is 96 spins a day** (RW3, RE3). UfoHud.luau ~301, UfoWheel.luau. Cadence = owner call. VERIFIED config.
9. **[M] Event HUD must show only the live event; arch "IN" text kept only by owner choice** (EV2). UfoHud.luau ~1182, UfoConfig 1266. VERIFIED config; HUD state UNVERIFIED.
10. **[M] Hub music is wired but never heard; Sound Requirements Must-list not checked** (J2). UfoConfig 977-998. VERIFIED config; playback UNVERIFIED.

Next five (not in the top 10): O5 "RUN!" touch wording; O4 staggered reveal; SO5 live player panel (owner call); MO2 dead Starter pass row; J4 lunge flash 2 Hz cap.

Dropped from the top 10 on purpose: the shop-price mismatch (R6 S1, managed pricing), the podium (owner removed it), and the guardian chase (owner ruling).

## 5. Owner rulings that beat TAE (not gaps)
- Guardian chases continuously and catches the UFO instantly (FB 10-17 item 42; DECISIONS 10-17). TAE's tsunami is not copied.
- UFO auto-launch and the UFO stand in the hub; no UFO HUD tile (FB items 5, 22).
- No hotbar, no "Stop Training" button, no floor arrows except tutorial ones (FB items 7, 8, 20).
- No claim popups, no quest-done popups (FB item 6). This is why O2 is H.
- No podium; leaderboards kept (FB item 24).
- Straight event bar, not slanted, shows only while active (FB items 9, 48).
- Paid random shows odds (DECISIONS 10-16).
- Managed Pricing on: no price comparison (DECISIONS 10-18).
- Wheel cadence = play-time spins until the owner says otherwise (STATUS 10-17).
- Money Boost naming kept (R6 H4).

## 6. Still to check in Studio (UNVERIFIED list)
- Phone (390x844, 844x390, 480x320) hatch title and side tiles after c294b14.
- The 4 side offers are hidden in the first 30 s on a fresh profile.
- The "Launch again" hint after the first hatch.
- Speedrunner pacing_sim "never" rebirth (P5), before any balance change.
- Hub music plays; no overlapping sounds in a 2-minute run (J1, J2).
- Restricted-player account: Random products swapped (MO1).
- Event HUD shows only the live event (EV2).
- TAE timings for rebirth, egg timers and wheel prizes (we have none; a live stopwatch of TAE would be needed, owner may ask).
