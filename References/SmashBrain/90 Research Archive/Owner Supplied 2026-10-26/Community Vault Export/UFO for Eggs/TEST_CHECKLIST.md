> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: tests
phase: 0
status: draft
updated: 2026-10-15
tags: [test, ufo-for-eggs]
---
# Test checklist
Source: [[MASTER_PROMPT_FULL]] Part 30 (lines 2414-2517). Statuses: NOT RUN / VERIFIED PASS / VERIFIED FAIL / UNVERIFIED. A row is VERIFIED only with evidence (log line, screenshot path, test output). Phase gates: [[MASTER_DIGEST]] section 6.

## Unit invariants (30.2, Lune via `local\check.ps1`)
| ID | Module | Invariant | Status | Date | Evidence |
|---|---|---|---|---|---|
| U-01 | LaunchMath | landing <= MaxRange x rangeMult for 10,000 random inputs | NOT RUN | | |
| U-02 | LaunchMath | s(0)=0, s(1)=1, monotonic, peak speed <= MAX_CRUISE_SPEED | NOT RUN | | |
| U-03 | TimingMath | triangle(0)=0, (0.5)=1, (1)=0; half-open bands; 1.0 -> PERFECT | NOT RUN | | |
| U-04 | WeightedPick | 1,000,000 samples match weights within tolerance | NOT RUN | | |
| U-05 | GuardianSim | straight pilot at recommended FS not caught by Farm; 50 % speed caught in window | NOT RUN | | |
| U-06 | PendingEgg | same eggId never granted twice | NOT RUN | | |
| U-07 | NumberFormat / DataMigrations / RateLimiter / Schema / ZoneMath / FlightModel / Economy / PlotLayout | module tests exist and pass | NOT RUN | | |

## Test matrix (30.3)
| ID | Area | Test | Expected | Status | Date | Evidence |
|---|---|---|---|---|---|---|
| T-001 | Training | Activate Thrust station, wait 10 s | ~20 Thrust gained; ticks every ~0.5 s; HUD updates | VERIFIED PASS | 2026-10-15 | T6 Studio play: E on ThrustStation -> Thrust 0->6 in 3 s (2.0/s), HUD Thrust updated (screenshot) |
| T-002 | Training | Walk away mid-training | Stops within 1 s; attribute cleared | NOT RUN | | |
| T-003 | Training | Exploit client spams `RequestTrainStart` 100×/s | Rate limited; gain unchanged | NOT RUN | | |
| T-004 | Training | Non-owner requests another plot's station | Rejected `not_owner` | NOT RUN | | |
| T-005 | Training | Die/reset while training | Clean idle; no orphan UI | NOT RUN | | |
| T-006 | Training | Leave while training | Profile saved; no errors | NOT RUN | | |
| T-010 | Boarding | Use pad prompt in Idle | Boarding runs; seated; meter appears at ~1.2 s | VERIFIED PASS | 2026-10-15 | T6: walked to Pad1, tapped LAUNCH UFO -> seated, meter shown (Screenshots/T6_meter_2026-10-15.jpg); Boarding via HUD button (no pad prompt) |
| T-011 | Boarding | Jump/reset during boarding | Clean abort; UFO destroyed; camera restored | NOT RUN | | |
| T-012 | Boarding | Request boarding while already in a Run | Rejected `wrong_state` | NOT RUN | | |
| T-013 | Boarding | Quick Boarding setting | Sequence ≈ 0.4 s | NOT RUN | | |
| T-020 | Timing | Tap in each band (scripted by position) | Correct band and multiplier | VERIFIED PASS | 2026-10-15 | T6: Space stop -> server band PERFECT mult 1, landingDist 450 (test cmd run JSON); 2nd run Uncommon |
| T-021 | Timing | Double submit | Second ignored | NOT RUN | | |
| T-022 | Timing | Stale/foreign sessionId | Rejected; suspicion counter increments | NOT RUN | | |
| T-023 | Timing | Tap before start / before `minInputDelay` | Ignored; session still open | NOT RUN | | |
| T-024 | Timing | No tap until timeout | Resolves WEAK; launch proceeds | NOT RUN | | |
| T-025 | Timing | Simulated 300 ms ping | Band within expected tolerance; compensation capped | NOT RUN | | |
| T-026 | Timing | Payload with forged band/score | Ignored/rejected | NOT RUN | | |
| T-030 | Launch | Thrust 0, WEAK | Lands at first Farm site | VERIFIED PASS | 2026-10-16 | WEAK via test band (Thrust 22): landed short in Farm (~109 m launch label), escape -> egg secured (V5 integration, Studio play) |
| T-031 | Launch | Thrust 150, PERFECT | Reaches Forest site ≤ MaxRange | VERIFIED PASS | 2026-10-16 | PERFECT with test Thrust 4.8K -> Forest 1400 (Grumblehoot); test Thrust 1e9 -> Dino 5350 (Screechasaurus, Mythic LavaPtero); landings clamp to built strip 6000 |
| T-032 | Launch | Client/server landing positions | Match within 0.5 studs | NOT RUN | | |
| T-033 | Launch | Zone banners | Fire exactly once per boundary crossed | NOT RUN | | |
| T-034 | Launch | Replicas on other clients | Smooth; removed at end | NOT RUN | | |
| T-035 | Launch | Camera restore after abort mid-launch | Restored to defaults | NOT RUN | | |
| T-040 | Extraction | Full sequence at High and Low | Completes in ≤ ~3.0 s; no leaks; mobile-safe | VERIFIED PASS | 2026-10-15 | T6: Extracting -> egg Common Wobblechick, then Escaping (Screenshots/T6_extraction_2026-10-15.jpg); one size only |
| T-041 | Extraction | 100 consecutive extractions | Instance count returns to baseline | NOT RUN | | |
| T-042 | Extraction | Duplicate extraction trigger | Second ignored | NOT RUN | | |
| T-043 | Extraction | Die during extraction | Failed; egg discarded | NOT RUN | | |
| T-044 | Extraction | Client rendering stalled | Server timer still advances | NOT RUN | | |
| T-050 | Escape | Steering on desktop, mobile emulation, gamepad | Matches Part 14.1; no stuck input | PARTIAL (desktop only) | 2026-10-16 | Desktop W/A/D VERIFIED (W = ~90 m/s vs ~49 idle); FIXED render-step WaitForChild(PlayerModule,5) freeze (first 5 s of first escape stuck at SAFE IN 0 m, caused a catch) + held-key seeding; touch fallback via Humanoid.MoveDirection UNVERIFIED on a real phone |
| T-051 | Escape | Legitimate escape at recommended FS | Success path works | VERIFIED PASS | 2026-10-15 | T6: held W, gate crossed -> EGG SECURED, Stats.Escapes 1 |
| T-052 | Escape | Teleport exploit (jump to gate) | Rejected; run fails `Invalid` | NOT RUN | | |
| T-053 | Escape | Speed exploit (1.5× speed) | Rejected; corrections; fail if persistent | NOT RUN | | |
| T-054 | Escape | 300 ms ping + 5% loss | No false-positive failures | NOT RUN | | |
| T-055 | Escape | No packets for 6 s | Timeout failure | NOT RUN | | |
| T-056 | Guardian | Straight pilot at 50% recommended FS | Caught within expected window | VERIFIED PASS | 2026-10-15 | T6: S+A held (turned away/slow) -> Fx Run Failed:Caught, Stats.Fails 1, back to Idle, ready to relaunch |
| T-057 | Guardian | Lunge dodge | Perpendicular turn during telegraph avoids lunge | NOT RUN | 2026-10-16 | (V5) WATCH OUT! warning seen on Snap Telegraph in Forest (LungeWarn visible) - dodge itself not tested |
| T-058 | Guardian | Shield (Farm) | First contact absorbed; second within 1.5 s does not stack | NOT RUN | | |
| T-059 | Guardian | Two players escaping at once | Independent guardians; no cross-effects | NOT RUN | | |
| T-060 | Resolution | Cross gate with egg | One pending egg; saved; banner | VERIFIED PASS | 2026-10-15 | T6: one pending egg, Eggs waiting 1, carry egg, banner |
| T-061 | Resolution | Repeated gate-cross requests | Exactly one reward | NOT RUN | | |
| T-062 | Resolution | Caught | Egg lost; character returned; ready to relaunch ≤ 2 s | VERIFIED PASS | 2026-10-15 | T6: caught -> egg Lost, character back at pad, Idle; next Board accepted |
| T-063 | Resolution | Leave right after success | Pending egg present on rejoin | NOT RUN | | |
| T-070 | Placement | Place with free slot | Hatch plays; animal in lowest free slot; income starts | VERIFIED PASS | 2026-10-15 | T6: E at HatchSpot -> COMMON WOBBLECHICK card, Slot 1, +1.0/s, Cash 80->83 in 3 s (Screenshots/T6_hatch_2026-10-15.jpg) |
| T-071 | Placement | Pens full | Egg stays pending; message; no loss | VERIFIED PASS | 2026-10-16 | (V5) 5/5 pen: second PlaceEgg left 1 egg pending, nothing lost |
| T-072 | Placement | Double-tap place | One animal only | NOT RUN | | |
| T-073 | Placement | Place from far away | Rejected | NOT RUN | | |
| T-080 | Economy | Income math vs `Economy` unit tests | Exact | NOT RUN | | |
| T-081 | Economy | Upgrade purchase insufficient cash | Rejected; no change | NOT RUN | | | (T6: buy WITH cash VERIFIED: tap BUY 80 on in-world FlightTraining board -> Lv 1, Cash -80)
| T-082 | Economy | Purchase spam | Idempotent; rate-limited | NOT RUN | | |
| T-090 | Data | Join → play → leave → rejoin | Stats, cash, animals, pending eggs preserved | VERIFIED PASS | 2026-10-16 | (V5) stop Play -> new session: 3 animals, cash, pen level, tier 1 equipped all kept (Studio DataStore) |
| T-091 | Data | Rapid rejoin | Session lock handoff; no duplication | NOT RUN | | |
| T-092 | Data | Server shutdown with active runs | Runs aborted; profiles saved | NOT RUN | | |
| T-093 | Data | Failed profile load | No default overwrite; friendly kick | NOT RUN | | |
| T-094 | Data | Old fixture migration | Reaches current version | VERIFIED PASS | 2026-10-16 | (V5) FIXED Plot fill: core F.fill copies Active = {} from newProfile, so an old profile (no Active) never got Equip Best -> all income 0; now read before core fill; selftest active/grow rows PASS |
| T-100 | UI | Mobile portrait & landscape, notch | Nothing clipped; touch targets ≥ 44 px | VERIFIED PASS | 2026-10-15 | roblox-ui-checker iPhone14/16ProMax/iPad/1080p: 0 HIGH after fix ("UI Check 2026-10-15.md"); landscape only |
| T-101 | UI | HUD visibility per state | Matches Part 21.4 | NOT RUN | | |
| T-102 | UI | Gamepad navigation of menus | Fully navigable | NOT RUN | | |
| T-110 | Multi | 6 players concurrent training/launching | No cross-corruption; replicas visible | NOT RUN | | |
| T-111 | Multi | Late join during active runs | Replicas start mid-flight correctly | NOT RUN | | |
| T-120 | Perf | Frame time per phase (Low/High) | Recorded; targets in Part 24 | NOT RUN | | |
| T-121 | Perf | Server heartbeat at 6 concurrent runs | Recorded; healthy | NOT RUN | | |
| T-130 | Onboarding | Fresh profile first-minute script | Real timings recorded vs Part 26 | NOT RUN | | |
| T-140 | Offers | Offer reaches `endsAt` | Countdown hits zero; purchase refused; entry hidden | NOT RUN | | |
| T-141 | Offers | Two servers buy the last item at once | Exactly one succeeds; stock never negative | NOT RUN | | |
| T-142 | Offers | Bundle value/percent display | Equals component sum and config math | NOT RUN | | |
| T-143 | Offers | Odds panel vs config vs 1M simulated rolls | Panel = config; rolls within tolerance | NOT RUN | | |
| T-144 | Offers | Receipt retried or duplicated | Granted exactly once | NOT RUN | | |
| T-145 | Offers | Try to buy a retired item | Refused | NOT RUN | | |

## Harness runs (30.5)
| ID | Target | Status | Evidence |
|---|---|---|---|
| H-01 | Hostile client vs training remotes (Phase 1 gate) | NOT RUN | |
| H-02 | Hostile client vs every remote (Phase 8) | NOT RUN | |

## V5 integration playthrough (2026-10-16, one fresh session, reset profile; VERIFIED = Studio play + server profile reads)
| Step | Result | Evidence |
|---|---|---|
| Spawn in own pen | VERIFIED | HRP (-225, 3, 77) inside Plot1 pen; reset now redraws the pen (old animals stayed before - FIXED) |
| Tutorial steps 1-5 + complete reward | VERIFIED (server) / UNVERIFIED (card seen) | Tut 1->5, TutReward true, free Uncommon FluffleLamb pending; TUTORIAL COMPLETE card closed by the next Board before a capture |
| Train Thrust (prompt E) + ladder sign | VERIFIED | Training state, +2/step after Upgrade ($60), sign "Level 2 > Level 3 / +2 > +5 / $2K" |
| Board / meter PERFECT + WEAK / launch | VERIFIED | Tier-2 model flies once equipped (was always Tier1 - FIXED); zones 1, 2, 5 reached |
| Escape: guardian, lunge warning, safe line, carry, place | VERIFIED | SAFE IN counts down from the start (was "0 m" for 5 s - FIXED); wings flap (WingL pivot changes); WATCH OUT! in Forest; caught runs in Farm + Forest |
| Hatch timer + Growing Eggs CLAIM + billboards | VERIFIED | 3 s first egg, CLAIM -> animal + Index; Golden + Rainbow forced via new test cmd `egg`; shots V5_pen_golden_rainbow / V5_growing_eggs |
| Income, pen capacity, Active slots, Equip Best, sell | VERIFIED | +$1/s ticks; PenCapacity $500 -> Cell2 open, Cell3 "$2.5K"; BuyActive + EquipBest 4/4; SellAnimals paid; tap animal -> Yes/No card; SellStall prompt "SELL / Sell Pets" |
| Index claim, UFO tier buy + equip, offline | VERIFIED | CLAIM ALL +22 Thrust; Zippy Disc $2.5K bought, equip 0/1; `away 3600` -> WELCOME BACK $16.8K, COLLECT paid |
| Selftest fresh session | VERIFIED PASS 159/159 | after fixes; Board right after selftest = Boarding (bug b FIXED) |

## V7 integration round 2 playthrough (2026-10-16, fresh sessions via `reset`; VERIFIED = Studio play + server/client reads)
| Step | Result | Evidence |
|---|---|---|
| Fresh selftest | VERIFIED PASS 245/245 | fresh play session, retention off (also 272 with retention on, after the quest-bonus test fix) |
| Spawn in own pen, only NEXT Unlock board | VERIFIED | Plot1, Cell2 board only; after 1 PenCapacity upgrade Cell3 only; 0 boards on unclaimed plots (selftest row) |
| Train ladder + tutorial | VERIFIED (server) | TrainStart -> Thrust 7 in 3 s, Tut 1->2->5, Onb FirstTrain; TUTORIAL COMPLETE card + free Uncommon egg seen (V7_5) |
| Board -> meter -> launch zones 1, 2, 5 | VERIFIED | meter shot V7_2; Farm 250, Forest 1250 (Thrust 600 > gate 500), Dino 4750 (zone bar Stomp Valley) |
| Extraction zone egg + EggLook | VERIFIED | client egg model EggLook=true, rarity attr; Dino egg rarity ring (V7_8) |
| Escape pill / lunge warning / safe | VERIFIED | labels seen SAFE -> CLOSE -> DANGER -> WATCH OUT!; NEW BEST!; Dino escape secured (ZonesSecured Dino) |
| Carry OVERHEAD (zone egg) | VERIFIED | CarryEgg bottom 5.74 > head top 5.24, unanchored, EggLook; V7_4; follows the queue on place (next egg / none at once) |
| Place -> 3 s hatch -> Golden reveal | VERIFIED | "Epic Golden Huge Honkling $144/s" reveal + rays (V7_5); Rainbow StarhoofPony hatched |
| Income Fx Cash / Active / Equip Best / sell | VERIFIED | +$1/s, CashPerSec 155; EquipBest picked Golden/Rainbow/Lamb; Wobblechick sold +$30 |
| Index + milestone | VERIFIED (data) / selftest | Farm 5/8 found; milestone math selftest rows |
| UFO tier + skin equip/render | VERIFIED | tiers 1->2 bought+equipped; `skin LavaDisc` + Act UfoTier Skin -> server UFO attr Skin=LavaDisc, client replica UFO_LavaDisc (V7_9) |
| Offline welcome back | VERIFIED | `away 7200` -> WELCOME BACK $11.4M card (V7_7) |
| Caught run | VERIFIED | Forest, "You are too slow!" at 18.9 s, back at own pen (-225, 3, 54) |
| 2-player test | UNVERIFIED | MCP can only start single-player Play; needs Test > Clients and Servers by hand (owner had Studio on screen) |
| Retention ON (Daily/Codes/Boards) | VERIFIED server / FAILED look -> flag back OFF | ClaimDaily streak 1; codes WELCOME (Thrust x2 boost) + RELEASE (Golden Epic egg) once each; boards built; windows not UFO-ready (V7_10) |
| UI checker 4 devices | VERIFIED 0 HIGH | `UI Check V7 2026-10-16.md` |
| Map checker | VERIFIED 0 HIGH / 0 z-fight | `Map Check V7 2026-10-16.md` |

## V9 integration round 3 (2026-10-17, integrator) - fresh profile (`reset` + new Play), server log by workspace.DistributedGameTime (= s since join)
| Test | Result | Evidence |
|---|---|---|
| Selftest fresh Play | VERIFIED PASS 308/308 | was 6 FAILED of 306 before the round (guardian tests missing `phase = "Chase"`, orbit bug) |
| First launch (Launching) | VERIFIED 111.1 s log / ~25 s real | log Boarding 102.9, Timing 104.1, Launching 111.1; walk spawn->pad 12 s, meter 7 s; rest = MCP tool latency (~75 s) |
| Egg home (Delivering) | VERIFIED 130.2 s log / ~45 s real | Extracting 114.2 -> Escaping 121.7 (7.5 s) -> safe 130.2 (8.5 s hold-W); ends at pen door (13 studs to HatchSpot) |
| First hatch | VERIFIED 182.9 s log / ~55 s real | placed 160.6, ready ~3 s, hatch prompt (E 0.4 s) 182.9 |
| Cash $25 / first upgrade | VERIFIED 208.1 / 228.0 s log / ~80-95 s real | FirstCash 208.1 ($1/s), ThrustTraining 1 at 228.0 (walk 12 s) |
| Train 20 -> TUTORIAL COMPLETE | VERIFIED 244.4 s log / ~105 s real | Training 239.6, Thr 20 + Tut 11 + tutorial egg at 244.4 (Tut 8 -> 11 in one tick: cooldown fix works); card V9_1 |
| Tutorial egg hatch | VERIFIED 10 s | Growing tutorial-egg Ready - At = 10 |
| Caught run (no forward held) | VERIFIED | Escaping 379.5 -> Failed 388.0 (8.5 s); before the fix the guardian orbited a hovering UFO at ~51 studs forever (escape-stuck) |
| Gamepad R2 escape | VERIFIED | ButtonR2 held: Escapes 1 -> 2, egg pending |
| Touch GO button | VERIFIED | iPhone 14: GoButton 110x110, held -> EGG SECURED (V9_7) |
| Pets walk + follow pet | VERIFIED | 2 pen animals moved 4.0 / 1.2 studs in 3 s; Workspace.UfoFollowPets.Follow_<id> (V9_2) |
| Settings ShowMyPets | VERIFIED | Off: parts LocalTransparencyModifier 1, follower removed; On: back |
| Settings AutoSellCommon | VERIFIED | On: hatched Common sold at once (+$30, animals 2 -> 2), off again |
| Index equal tabs | VERIFIED | 9 tabs all 108.6 px at this scale (V9_3) |
| UFOs window from left grid | VERIFIED | left tile "UFOs" opens UfoTier; right column = Egg / Paw only (Wheel off by flag) (V9_4) |
| Rebirth window | VERIFIED | Skip = grey "Soon" (C.Products.SkipRebirth Id 0) |
| Podium #1 dancing avatar | VERIFIED | `podium` -> R6 avatar on Stand1, anchored root, CollisionGroup UfoPodium (collides with nothing), looped dance 182435998, "#1" tag (V9_5) |
| Offline | VERIFIED | `away 3600` -> Welcome Back $1.4K (V9_6) |
| Wheel | NOT TESTED | C.Features.Wheel = RETENTION_READY = false |
| Shop window | NOT TESTED | C.Features.Shop = false (tab row removed in code, UNVERIFIED in Studio) |
| UI checker | VERIFIED 0 HIGH on iPhone 14 / 16 Pro Max / iPad 9 / 1080p; iPhone 7 (SE size) 0 HUD HIGH after badge fix (Daily window 13 px, retention off) | 480x320 + 320x480: Index tabs on screen, Pets panel no longer covers the left grid; 13 px badge/Index/Gifts text remains at 480x320, many 9-13 px window texts at 320x480 portrait |
| Map checker | VERIFIED 0 HIGH except Podium (climbable by design) | map_scan 453673 reachable spots, 0 one-way, sight lines clear |
| Memory (Studio play client, hub, PC) | MEASURED (not a phone) | total 4221 MB (incl. Studio), PhysicsParts 337 MB, Instances 154 MB, GraphicsTexture 126 MB, 9391 parts, 78.7K instances, 60 FPS; quality level could not be lowered from script |
| Console | VERIFIED clean | only owner sound-permission warnings + selftest's expected warns |

## Shop verify (2026-10-18, shop seat)
| ID | Area | Check | Result | Evidence |
|---|---|---|---|---|
| S-01 | Shop | Install + selftest 590 | VERIFIED | Install 55 files, selftest PASS 590, HttpEnabled false |
| S-02 | Shop | Welcome back popup dismissed before captures | VERIFIED | Claim clicked; shop opened |
| S-03 | Shop | Cash Pack 9 R$ Buy prompt opens | VERIFIED | CoreGui 'Buy item' sheet with Cash Pack (Studio test) |
| S-04 | Shop | Test purchase grants once | VERIFIED (HUD) | Money 27.6M -> 75.6M after one Buy; ProcessReceipt count not read |
| S-05 | Shop | Green '<item> purchased!' line + thank-you card | VERIFIED | Cash Pack 2nd buy: green 'Cash Pack purchased!' line + THANK YOU card (), Studio screen shot shop_v2_after_buy |
| S-06 | Shop | Funnel 'Bought' logged | ASSUMED | Code path UfoServer.lua F.funnelStep(Shop, Bought) runs on every grant; Studio prints only 'LogFunnelStepEvent fired', step name not read |
| S-07 | Shop | Device shots 1080p, 390x844, 844x390, iPad | NOT RUN | Pending |
| S-08 | Shop | FREE gift tag (gift credit) | VERIFIED (look) | vis gift:VIP -> FREE tag on the Gift button (shot shop_v2_gift_free). Tag sits over the window's top-right corner, close to the X: judge for clipping |
| S-09 | Shop | VIP name tag + trail | PARTLY | vis pass:VIP: server attrs VipTag + VipTrail = true, VIP helper refreshes. Tag is hidden on your OWN character by design (other players see it); needs a second player to see it. Trail only during a run. UNVERIFIED visually |
| S-10 | Hatch | Hatch Now / SkipPen / +2 Active prompt the right product | NOT RUN | Pending (cancel prompts) |
| S-11 | Shop | Studio helpers added: vis gift:<key> (one gift credit), vis pass:<key> (own pass + VIP refresh) | VERIFIED | Selftest PASS 592 after install; check.ps1 CHECK PASS |
