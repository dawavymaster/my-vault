> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
seat: COMPARER (R12)
updated: 2026-10-19
tags: [ufo-for-eggs, audit, tae-compare, chase, pen, egg-flow, hud]
---
# TAE Compare R12 2026-10-19 (UFO for Eggs vs Throw an Egg)

Read-only seat (no code edits, no Studio). Baseline = `TAE Compare R11 2026-10-19.md`. Head `0af20c2`. Scope = the ~40 commits since R11: guardian = TAE tsunami (2b10809, 2821882), pen expansion + single PenUpgradeSign (b0c0d1c, 10eb444), egg flow (ghost, arms-up carry, auto hatch 0af20c2), collect juice (9046575), walk speed (5ddf64a), toast queue, tag declutter, EscapeMusic 0.25.
Tags: VERIFIED = viewed in a shot or read in a file today. ASSUMED = from a commit or doc. UNVERIFIED = needs Studio.
Shots viewed: ChaseBest_1, ChaseBest_3, PenSign_Front, PenExpansion_PenAfter, EggFlow_armsup_front_v3, EggFlow2_2_ghost_red_noroom (others listed in Screenshots read by name only). TAE frames: pen income labels, run back + "You are too slow", Safe Zone floor text.
Owner rulings kept (DECISIONS 2026-10-19): chase = TAE tsunami with instant catch; pen sign is the only pen buy point; no hold step (auto hatch); no Lighting changes; owned UFOs stack walk speed; decorations outside the map; keep AnimalStud; default Roblox leaderboard. No row below asks to undo one.

## 1. Area scores (R11 -> R12)

| Area | R11 | R12 | Why |
|---|---|---|---|
| First 5 minutes | 7 | 7 | Egg flow now matches the owner spec in code and shots (ghost green/red, timer, auto hatch). Hint line + red text + Place Egg button stack three messages in one spot; extraction hold still untimed |
| Core loop | 7 | 7 | Caught outcome now SEEN (ChaseBest_3 "You are too slow!"). Escape outcome and hatch frames still not shot |
| Animals (look) | 5 | 5 | Pen animals read well in PenExpansion_PenAfter; guardian model is a lime cube with arm-stalks (ChaseBest_3), off the pet style |
| Animations | 5 | 5 | Arms-up carry finally visible (v3 shot, both arms up). Walk freeze fix and mammoth pivot still unseen |
| Map | 5 | 5 | Pen is clean; grass still neon (shots PenExpansion_PenAfter, EggFlow2); stale "Unlock $300K" board in that shot is pre-10eb444 |
| HUD | 6 | 5 | Tags and floating text still land under Shop / Index tiles (PenSign_Front); Gold Rush pill sits on the chase pop; tutorial hint overlaps the pen sign |
| Menus | 7 | 7 | Unchanged, no new device shots |
| Monetization | 7 | 6 | Auto Hatch pass (99 R$) now adds nothing after the no-hold ruling (UfoConfig:153) |
| Retention | 6 | 6 | Event tokens line is clear in HUD; still no Friend Boost / community goal |
| Events | 6 | 6 | No new event frame |
| Juice and sound | 6 | 6 | Collect burst added (UNVERIFIED); chase music retargeted (UNVERIFIED by ear); no landing or hatch frame |
| Performance | 5 | 5 | Nothing measured since R11 |
| Security | 7 | 8 | Migration only stamps V after all steps pass, egg cap holds on every path, walk speed ruled cosmetic |
| Chase / guardian (new row) | n/a | 6 | Tsunami rules and sims done, caught state seen; fresh vs upgraded still only simulated |

Average of 13 (same rows as R11): 6.1 -> 6.1. Lowest: HUD 5, animals 5, animations 5, map 5, performance 5.

## 2. Top 12 remaining gaps vs Throw an Egg (ranked)

| # | TAE does | We do | Fix | file:line | Fits? | Conf. |
|---|---|---|---|---|---|---|
| 1 | Chase enemy is a readable wave/tsunami that fills the screen behind you; "You are too slow!" 3 s after the cut, clean frame (run back + caught frames). | ChaseBest_3: guardian is a lime studded cube with two bent stalk arms and three white-yellow glow balls; the Gold Rush pill and the zone bar sit under the pop text. Reads as a plant block, not a monster, and the glows are the brightest thing on screen. | Cut or tint the three light balls, add eyes/mouth silhouette to the Farm guardian, hide the event pill while the caught pop shows. | UfoModelBuilder.luau:297 (Honkzilla), UfoEscape.luau:236 (cue), UfoHud.luau:1239 (event banner) | Yes | med |
| 2 | Pen text is world-space and small: names over animals, one income label; HUD corner stays empty (pen income labels frame). | PenSign_Front: "Common Egg x1.0", "3 kg", "$0..." and a "+$6" pop run underneath the Shop and Index tiles; tags overlap the tile art. Rect hide exists but only for pet and egg tags. | Extend the HUD-rect hide to floating +$ pops and the egg label billboard; widen left-column rect to the Rebirth / Gift rows. | UfoPlot.luau:431 (tag), UfoPlot.luau:317 (billboard) | Yes | high |
| 3 | Plot sign is a small post board next to the pen; gameplay view stays open. | PenSign_Front: the 9.4 x 6.6 stud board fills 40 % of the screen at the pad and hides the pen; the tutorial hint text and "Place your egg!" sit on its lower edge. | Shrink to about 6 x 4.4 studs and move 6 studs back; keep the 44 px price button by scaling the SurfaceGui, not the part. | UfoWorldBuilder.luau:1130 | Yes | high |
| 4 | Carrying an egg keeps COLLECT and pen visible (clone carries egg overhead frame). | EggFlow_armsup_front_v3: the 1.22x egg on the head is taller than the avatar, hides the COLLECT $304 sign and the top of the view, and the pink ring is bright. | Cut carried egg to about 0.75 of character height again (C.CARRY_FIX.MAX_CHAR_H check is overridden by EGG_VIS 1.22) and tone the ring. | UfoConfig.luau:1634 (MAX_CHAR_H), :1640 (EGG_VIS) | Yes | high |
| 5 | One short line per state ("Equip your egg and click your plot to place it!"). | ghost_red_noroom shows "Click the ground to place - Q to cancel" bar, red "No room here!", "Tap PLACE EGG, then pick a spot" and the hint panel at once, and the hint panel covers the red text. | One line only: hide the Objective hint while the ghost is active; red text above ghost, bar below. | UfoClient.luau:282, :338; UfoPlace.luau:24 | Yes | high |
| 6 | Auto Hatch is a paid upsell next to Growing Eggs (CTSE Growing Eggs READY CLAIM + Auto Hatch upsell). | Everything hatches by itself (owner ruling), so the pass sells nothing; players who bought it get no benefit. | Owner call: repurpose the pass (e.g. hatch speed x2, or 2 eggs per hatch) or retire the id with a refund note. Not code until decided. | UfoConfig.luau:153, UfoPlotServer.luau:801 | Yes | high (problem), low (best use) |
| 7 | Landing and hatch are the big beats; frames exist (TAECHASE_03-09). | Still no frame of the landing; the 2026-10-19 hatch frames were deleted by a cleanup (STATUS egg flow QA2). | Re-run the harness: 4 landing shots (0 / 0.25 / 1.6 / 3.0 s) and 6 hatch frames, keep them in Screenshots. | UfoRun.luau:870, :1302; UfoHatch.luau:271; UfoConfig.luau:1214 | Yes | high |
| 8 | Bright but muted lime, soft ground (TAE map frames). | Grass still a hard green with strong stud contrast in every pen shot, and the yellow Farm floor + Gold Rush light make PenSign_Front near white at the sign. | Compare 8DB04F against TAEMAP side by side; lower saturation of the pen grass part colour only (Lighting stays the owner's). | UfoWorldBuilder.luau:52 | Yes | med |
| 9 | Phones/low-end keep 60 fps with full pens. | Still one measurement (4.1 ms, 3 animals); pen now allows 14 animals x 5 plots. | `vis fillall`, low preset, MicroProfiler, record in Performance note. | UfoPetWalk.luau:520, :580; UfoVisServer.luau | Yes | high |
| 10 | Guardian outcomes tested by real play: fresh caught, upgraded escapes. | Only Lune sims (100 % each) plus one caught shot; the escape side and Speed L1 timing ($250, 1.5-2 min) never played. | Two Studio runs: fresh (caught) and Speed L1 after the buy (escape); log distance margin. | UfoGuardianServer.luau, UfoConfig.luau (RecFlight, Pursuit) | Yes | high |
| 11 | Sound plays on first listen. | EscapeMusic id 1847684988 and 114 sfx keys never preloaded or heard; ~40 "not authorized" ids. | `ContentProvider:PreloadAsync` on every C.SFX id in Edit, list Failed. | UfoConfig.luau:937-1006 | Yes | high |
| 12 | Events show moving props and tint (GX 27:19). | Gold Rush pill and token line fine, meteors never framed; Ruby studs faint. | Shoot Meteor and Ruby at 1600x900 and 390x844. | UfoEventFx.luau:41, :223-250 | Yes | med |

Carried from R11 and unchanged (not re-ranked): extraction hold ~10 s unexplained (plan 6.3 s), animal walk proof, mammoth pivot, streaming (leave off).

## 3. Flags in the newest shots

Overlap
- PenSign_Front: Common Egg label / "3 kg" / "$0" under Shop and Index tiles; Place Egg button under hint panel; hint text on the sign edge.
- EggFlow2_2_ghost_red_noroom: "No room here!" hidden by the hint panel; leaderboard text behind X2 CASH tile corner at top right ("Bla @ezeefu" runs into the X2 CASH label).
- ChaseBest_3: Gold Rush pill under "You are too slow!"; Luck x2.0 beside the zone bar tile.
- EggFlow_armsup_front_v3: carried egg covers the COLLECT sign ("COL... 304").

Off-style
- ChaseBest_3 guardian: plain lime cube with stalk arms, no face; glow balls look like a different game.
- PenExpansion_PenAfter: stale "Unlock $300K" board still shown (before 10eb444, expected gone; recheck in a fresh shot).
- Pink magenta ring around the carried egg (v3) reads as a neon outline, not the studded style.

Too bright
- Grass in PenExpansion_PenAfter and EggFlow2 shots (saturated lime, high stud contrast).
- White-yellow glow balls in ChaseBest_3.
- Yellow Farm floor + sign in PenSign_Front, sign text reads fine but sky and floor wash the scene.
- Pink ring on the carried egg.

## 4. Owner calls
- Row 6: what should Auto Hatch do now? Default: make it "hatch faster (x2 timer speed)".
No other blockers.
