> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
area: pets + eggs + hatch + run feel
reference: "Throw an Egg 90796158856427"
updated: 2026-10-17
tags: [ufo-for-eggs, audit, throw-an-egg, pets, hatch, run]
---
# TAE Copy Audit 2026-10-17 - Pets and Run
READ-ONLY (no Studio, no edits). Code read at commit 571beaa. Kept twists (NOT gaps): UFO boarding + timing meter, buried egg + beam extraction, flying guardian, piloted escape, egg carried home and hatched at the plot (locked loop), SAE "EGG SECURED!" banner. Numbers in fixes are OURS (rule 0.2.6: copy shape/flow/look, never their balance - so TAE hatch timers 4-9 s Common / meter cycle 1.3-1.5 s are NOT copied).

**Sources:** [[references/Throw-an-Egg-Visual-Bible]] s5 (pets), Throw an Egg 1to1 Reference (hatch, pets, kg), Throw an Egg Research (return feel, caught), [[audits/TAE Copy Audit 2026-10-16 - Run]], [[references/Owner-Animal-Models]]. Frames viewed: TAEVIS_13 (pen + follow pet), `Throw an Egg/hd/6BC_0053_hatched_cat_in_pen.jpg`, `RTP_0450_hatch_feed_variants.jpg`. Ours viewed: `Screenshots/Models_Animals_Pen.jpg`, `V7_4_carry_overhead.jpg`, `V7_5_golden_hatch_reveal.jpg`.

## Status of yesterday's Run audit (2026-10-16)
| row | item | status (code) |
|---|---|---|
| 1 | chaser reveal + speed tag | DONE - Fx "Reveal" UfoRunServer.luau:634-636, glance 1.2 s + tag UfoEscape.luau:72, :110-116, :224-234 (run does not pause - fine) |
| 2 | 5-segment red->green meter | DONE - UfoRun.luau:326-378 |
| 3 | distance bottom-centre, NEW BEST / NEW RECORD | DONE - UfoRun.luau:577-582, :639-658 |
| 4 | "You are too slow!" feed + home at pen | DONE for Caught (UfoRun.luau:839, UfoRunServer.luau:318); **Timeout still goes to the pad** (row 12 below) |
| 5 | landed egg "Rarity Egg" + x-mult count-up | DONE - UfoRun.luau:711-719 |
| 6 | per-beat bottom tutorial line | PARTLY - "Tap to Launch!" + tip (UfoRun.luau:394); "Grab the egg!" / "Fly home fast!" (UfoClient.luau:181-182); no "Watch your UFO fly!" beat (low) |
| 7 | white flight trail | DONE - UfoRun.luau:633-635 |
| 8 | label over the carried egg | **OPEN** (row 6 below) |
| 9 | rating word over the UFO, single "!" | **OPEN** - BAND_WORD still "PERFECT!!" centre-screen (UfoRun.luau:329) (row 9 below) |
| 10 | flight cam directly behind | **OPEN** - offset (-8, 6, 22) (UfoRun.luau:669) (row 8 below) |
| 11 | chaser speed tuning | unknown, still needs guardian_sim catch rate |

## Gap table (ranked by how much a player notices)
| rank | Throw an Egg | ours (file:line) | exact fix | owner file | confidence + source |
|---|---|---|---|---|---|
| 1 **DONE f5626d6 (UfoPlot follow pet, C.PETS_FIX.FOLLOW)** | **One equipped pet follows the player** around the hub, a few studs behind, walking (Capybara/Bunny) | none - no follow pet anywhere (grep follow/companion: 0 hits) | Client-only follower: clone the player's best Active animal (or a "Follow" pick in the Paw panel) locally for EACH player's character; target = HRP * (2.5 right, 0, 4 back) on the floor (raycast); move with the same walk loop (speed = max(player WalkSpeed x 0.9, WALK.SPEED), snap if > 30 studs), face the move direction, leg swing from the pen loop; hide during Boarding..Escaping (we're in the UFO) and show again at Delivering; cull > 120 studs; no billboard (name only, small) | UfoPlot.luau (new block after :680) + C.PET_WALK.FOLLOW in UfoConfig | high - TAEVIS_13 (V8 1530 s), RW 51-53 s, Visual Bible s5 |
| 2 **DONE f5626d6 (feed line + 2-line tag, rays/confetti Legendary+)** | **Hatch = no screen card**: green feed line top-centre "You hatched a Common Cat!" (stacks 4 deep, `RTP_0450`), + 2-line world billboard over the new pet ("COMMON" rarity colour, big "Cat") for ~2 s, pet appears where the egg was; no camera move | 3 cracks 0.8 s then a BIG centred 3-line card (56/64/60 px) + rays + confetti for 2.0 s at y 0.42 (UfoPlot.luau:109-170, :749-782); in V7_5 it overlaps "Claim your egg!", the growing toast and the offline banner = 4 texts at once | Keep cracks + sounds + burst (juice). Replace the screen card with: (a) `R.feed`-style green line "You hatched a <Mutation> <Species>!" (Legendary+ add " (xN cash)"), top-centre feed; (b) BillboardGui over the new animal 2.2 s: rarity 36 px rarity colour + name 48 px white, black 3 px stroke, pop scale 0.6 -> 1 Back 0.3 s, fade 0.3 s. Keep rays + fanfare ONLY for rank >= 5 (Legendary+), behind the billboard. Mute the "Your egg is growing" toast while a reveal runs | UfoPlot.luau | high - 6BC_0053, RTP_0450/0735, 1to1 Reference s"Pets" |
| 3 **DONE f5626d6 (LegStyle rig gait; head nod skipped - eyes are separate parts)** | Pets **walk, never hop**; idle = standing still | legless animals hop (HOP 0.7 stud) UfoPlot.luau:658-659; owner wants custom walking anims | Legless (fish, puffer, frog-on-pad, snail-likes): glide + body tilt +-6 deg pitch at 3 Hz + 0.08 bob, no hop. Give every legged model a 2-pose gait (already: SWING 30 at STEP_HZ 2.6) and add head nod +-4 deg (part "Head") at 2x step; birds (Wobblechick, Honkling): waddle = ROLL 8 + SWING 35. Add per-species `Gait` attr in UfoModelBuilder (Walk / Waddle / Glide / Slither) so the loop picks the pose | UfoPlot.luau:523-524, :650-660 + UfoModelBuilder.luau:587-616 (gait attr) | high (no hop) - Visual Bible s5 (15 videos, 4-10 fps); med (gait detail) |
| 4 **DONE f5626d6 (name first, 6x3.2, 70 studs, stagger)** | Pet tags **big and readable** from across the pen: "Normal" (small grey) / name (big white, black stroke) / rarity (colour) / "+$N/s" green; kg + gender + "6.30x" also shown | 4 rows in a 3.6 x 1.9 stud box, rarity FIRST then name, $/s, kg; MaxDistance 40 (UfoPlot.luau:430-447, UfoConfig.luau:749) - in Models_Animals_Pen the tags overlap each other and read tiny | Order: mutation (only if not Normal, 0.5 row, grey/gradient) / name (row 1.4x height, white) / rarity / +$N/s / kg. TAG_W 3.6 -> 6, TAG_H 1.9 -> 3.2, TAG_DIST 40 -> 70; stagger tag height +0.6 stud for every 2nd animal in a cell so neighbours don't overlap | UfoPlot.luau:436-447, UfoConfig.luau:749 | high - TAEVIS_13, 6BC_0053 |
| 5 **DONE f5626d6 (whole unlocked pen via hidden fence edges)** | Pets wander the **whole pen** (~40 x 34), random points, pause, go again | each animal is boxed to its own 24-stud CELL (UfoPlot.luau:531-547, :594-610); 1-cell start pen = 3 animals in 24 x 24, they bunch at the fence (Models_Animals_Pen) | Bound = rectangle of all UNLOCKED cells of that plot (min/max of their Centres +- CELL/2) minus MARGIN + radius; keep the 4-try spread pick; resting animals still go home | UfoPlot.luau:531-547, :594-610 | med - Visual Bible s5, TAEVIS_13/30 |
| 6 **DONE 7d95d1e** | Carried egg overhead **with its label** ("Common Egg" + "0.95x") the whole way home; egg big, covers much of the avatar | CarryEgg 3 studs overhead, no label (UfoRunServer.luau:375-413, UfoConfig.luau:628); V7_4 egg reads small + plain | BillboardGui on CarryEgg root: "<Rarity> Egg" 24 px rarity colour + "x1.35" 20 px #FFD83A, StudsOffset (0, size.Y/2 + 1.2, 0), MaxDistance 120, AlwaysOnTop false. CARRY_EGG_SIZE 3 -> 4 (CARRY_EGG_MAX_MULT stays 1.5) | UfoRunServer.luau:375-413 + UfoConfig.luau:628 | med - Run audit row 8, Research "Return-to-safety feel" |
| 7 **DONE f5626d6 (look sway removed)** | Pause = stand still facing one way | pause sways yaw (LOOK 28 deg) but the pose is only written for the first 3 s (UfoPlot.luau:665-670): w.yaw keeps drifting (up to ~21 deg) after that, so the animal **snaps** that much when it next walks (bug, code read) | Either drop the look sway (TAE has none) or write the pose every tick while w.look < PAUSE_MAX; simplest: delete `w.yaw += ...LOOK...` (:670) | UfoPlot.luau:662-671 | med - code read (not seen in play); Visual Bible s5 "idle = standing still" |
| 8 **DONE 7d95d1e** | Flight cam **directly behind + slightly above**, egg lower-middle third | offset (-8, 6, 22) = left of the UFO (UfoRun.luau:669) | CFrame.new(0, 9, 26), look at pos + forward 40; FOV curve unchanged | UfoRun.luau:669 | med - Run audit row 10, flight cam frames |
| 9 **DONE 7d95d1e (word over UFO; no pad wobble hold)** | "PERFECT!" over the thrower (pink stroke), single "!", ~1-2 s before the egg leaves | "PERFECT!!" centre-screen, launch the same frame (UfoRun.luau:329) | BAND_WORD PERFECT = "PERFECT!", GREAT = "GREAT!"; show as BillboardGui over the UFO 48 px, PERFECT stroke #FF4FD8; optional 0.5 s pad wobble before liftoff (check Timing timeout budget) | UfoRun.luau:329, :601-616 | med (word), low (hold) - Run audit row 9 |
| 10 **DONE f5626d6** | Ready egg: "Ready!" + **big red bobbing down-arrow** over it, "[E] Hatch" | "Ready! Hold E" text + green glow ring (V7_5); no arrow (grep: 0 hits in UfoPlot) | Red down-arrow (shaft 1.2x3x0.8 + 2 wedges, #B84049) 4 studs over a ready egg of MY plot, bob +-0.75 stud 1.0 s Sine ping-pong, client only, hide on hatch (Visual Bible 8.8) | UfoPlot.luau (egg tags :276-300) | high - TAEVIS_15, FJ 22 s |
| 11 **KEPT (owner ladder wins)** | Pets **bigger than the avatar** from the start (Common Cat ~1.2x avatar, Capybara ~1x, late pets huge) | Farm animals ~0.9x (Wobblechick ~4.5 studs, A_ZONE Farm 1, UfoModelBuilder.luau:583); owner style ladder says zone 1 = 4-5 studs | Keep the owner's ladder (Owner-Animal-Models rule 5 wins). Optional: A_ZONE Farm 1 -> 1.15 if the owner says pets look small | UfoModelBuilder.luau:583 | med - 6BC_0053, TAEVIS_13; owner rule overrides |
| 12 **DONE 7d95d1e** | Caught OR too slow -> instantly at your pen | Caught -> pen, **Timeout -> pad** (UfoRunServer.luau:318) though both say "You are too slow!" | `if why == "Caught" or why == "Timeout" then R.toPen(p)` | UfoRunServer.luau:318 | med - Research 8:39-8:41 |
| 13 **DONE f5626d6 (C.PETS_FIX.WALK)** | Walk speed ~4-6 studs/s, pause 1.5-4 s | SPEED 3.2 x size factor (~3.9 for Wobblechick), PAUSE 1.5-4.5 (UfoPlot.luau:523, :587) | SPEED 3.2 -> 4.5, PAUSE_MAX 4.5 -> 4.0 (C.PET_WALK) | UfoConfig (new C.PET_WALK) | low - Visual Bible s5 ESTIMATE |
| 14 | Hatch = hold E on the egg | hold 0.4 s (UfoConfig.luau:679) | matches - keep | - | high |
| 15 | Landing hold ~3 s with count-up | EXTRACT 3.0 s beam beat sheet | matches - keep (twist) | - | high |
| 16 | Chaser revealed, run home behind you | reveal + tag done; cam behind facing home | matches - keep | - | high |
| 17 | Safe = reach the sand, no banner, keep walking with the egg | "EGG SECURED!" + confetti + teleport to pad, then carry to pen (UfoRun.luau:829-833) | keep (SAE banner = owner-approved COMBINE piece) | - | low - Research f30-31 |
| 18 | Time between runs: walk to pen, place, walk back ~6-12 s | LAUNCH_COOLDOWN 1.0, DELIVER_IDLE 2 + walk pad <-> pen | close - keep | - | med |

## What we'd lose by copying (do NOT copy)
- On-foot run back -> would remove the piloted UFO escape (core twist). Keep the flight; only copy the reveal/tag/feed, already done.
- Tsunami wall -> would remove the flying guardian (Honkzilla etc.). Keep.
- Egg landing in the open -> would remove the buried-egg beam extraction. Keep the beam, the count-up already matches.
- Hatch in the zone before the run (Animal-Chase variant) -> breaks the locked loop (carry egg -> hatch at plot). Keep.
- TAE hatch timers / meter speed -> numbers are ours (rule 0.2.6).

## Footage that would settle unknowns
Pet walk speed + leg cycle at 30-60 fps close up; follow-pet offset + whether it teleports when far; hatch billboard duration; any hatch sound (videos are voice-over).
