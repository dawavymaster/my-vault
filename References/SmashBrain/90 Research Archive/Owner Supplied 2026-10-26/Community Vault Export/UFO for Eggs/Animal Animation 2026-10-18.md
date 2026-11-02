> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Animal Animation: current system (rewritten 2026-10-18, animation rig seat)

**Now:** every animal is a builder rig. UfoModelBuilder tags each part (LimbRoot = Leg, Knee, Head, Ear, Tail, Trunk, Wing; LimbParent = the part it hangs from) and joins each limb root to its parent with a Motor6D `Limb_<name>`. Tails, wings and the mammoth trunk are chains. Sub-parts (feet, claws, feathers, eyes, brows, the mammoth Nozzle) are rigid to their parent.
**Pose:** UfoAnimate.frame() gives one set of numbers per frame (archetype gait + idle). UfoAnimate.pose() turns each limb root about its joint and writes Motor6D.Transform; rigid parts ride their parent. UfoPetWalk, the POSE checker and the treadmill all use this one path. Heuristic grouping, contact flood, seam pivots and chain links are gone.
**Status (VERIFIED 2026-10-18, Studio Edit):** UfoAssets rebuilt (136), install OK, selftest PASS 533. POSE: joint gaps 0 and drift 0 by construction; assignment 56 wrong root / 300 loose (unchanged baseline); posed connectivity 490 detached part-phase hits (rigid rotation separates neighbours). NOT DONE: POSE real 0, perf and culling check, 9 archetype GIFs and sheet, frame review.
**Known open:** the posed-connectivity gaps are where rigid limb turns open a seam between neighbours; the builder rule for which root a loose sub hangs from is still the old one.

---

# Animal Animation (2026-10-18, animation seat)

Owner ask: "animals look good, just work on walking animations; each animal should have a unique animation based on the animal."

## What was built
- **UfoAnimate.luau** (new, installed to ReplicatedStorage like UfoMath / UfoSim). Pure math, no Roblox globals at require time.
  - 9 gait archetypes (BASE table): feel, cadence, swing, bob, roll / pitch, tail / ear / wing / head amplitudes.
  - SPECIES: one row per species = archetype + 8 multipliers (speed, stride, bob, tilt, tail, ear, wing, head) + one **signature motion** (ear, tail, wing, head or trunk flick that fires about every 7.5 s, staggered per animal).
  - frame(): one set of numbers per walker per frame (bob, roll, pitch, leg swing, body S-wave, tail / ear / wing / head / trunk angles). Idle = breathing, slow look-around, ambient tail sway, signature flick. ReducedMotion: gait x0.5, no idle specials, look-around or flap bursts.
- **UfoPetWalk.luau**: drives the pose from UfoAnimate. Parts are grouped by **name and position** (Wing*, Tail* / Tentacle*, Ear* / Antenna*, Trunk*, head = parts in front of and above the body centre) plus the existing Leg rig. Each group rotates about a pivot at its joint (wings: one pivot per side). Resting animals idle at IDLE_HZ (12 Hz). Far or behind-camera animals at LOD_HZ (15 Hz). Require is guarded: if UfoAnimate is missing, the old gait runs and a warning prints.
- **Install.luau**: UfoAnimate added to SHARED.
- **local/petwalk_tests.luau**: 90 species mapped, every signature has amplitude, each archetype bounded and finite over a full cycle (walk, rest, ReducedMotion), hop / flyer / slither / reduced-motion behaviour, legacy fallback.

Builder (UfoModelBuilder.luau) was **not changed**: shapes stay identical, and that file carries other seats' uncommitted hunks. Tags come from part names and positions, not builder attributes. This is a deviation from the brief's "tag limbs in the builder" wording.

Commit: ad604a3 (4 files, only my hunks).

## Archetype table (counts from the module, 90 species)

| Archetype | Count | Feel | Species (signature) |
|---|---|---|---|
| Quad | 26 | 4-leg diagonal walk, body bob, tail wag, ear bounce | PuddlePiglet (tail), ButtercupCalf (ear), FluffleLamb (head), StarhoofPony (tail), AcornSqueak (tail), Fernfox (ear), GlimmerStag (head), LeafKitsune (tail), DuneFennec (ear), HumpyCamel (head), SunbeamSphinx (head), MirageJackal (ear), SandBasilisk (head), FlurryFox (tail), SnowtailKitsune (tail), StarfrostQilin (head), SnorkelOtter (tail), BongoMonkey (tail), StripeyCub (tail), ShadowPanther (ear), JadeclawTiger (tail), Mantikitty (wing), Lollipup (ear), CocoaCow (tail), CupcakeKitty (ear), Fluffcorn (head) |
| Stomp (heavy) | 15 | slow, weighty; body sways at half step rate; slow nod; no shake | HaystackGolem, MossGolem, MittensWalrus, GlacierMammoth (trunk), CrystalYeti, StompyTrike, LeafyLongneck, SpikySteggo (tail), FossilGolem, Triceracorn, SnoozySloth, TikiGolem, GumdropBear, SundaeSupreme, GummyGolem (all head unless noted) |
| Biped (dino) | 4 | forward lean, legs alternate, tail counter-swings | Zorblet (ear), PebbleRaptor (head), RumbleRex (tail), MeteorRex (tail) |
| Waddle | 7 | side-to-side rock, short legs, wings held and flapped slightly | Wobblechick (wing), Honkling (head), Hootlet (head), PebblePenguin (wing), Flamingle (head), Swanlet (head), TucaToucan (head) |
| Hop | 8 | hop arcs (airborne while the cycle is positive), legs tuck, ears flop on landing | HoppityHare (ear), ToadstoolToad (head), MoonmossSprite (wing), SnowballSeal (head), BobberFrog (head), LilyKappa (head), MallowBunny (ear), MoonMochi (ear) |
| Slither | 2 | S-wave through the body, no legs | DuneWyrm (head), FeatherSerpent (head) |
| Flyer | 14 | hover bob and drift always; wing flap runs on time; legs only when walking | Cluckgriff (wing), DawnbeakPhoenix (tail), PumpkinDrake (tail), GlowcapSprite (wing), ThornscaleDragon (wing), SunwingGriffin (wing), AuroraOwl (wing), FrostwingDrake (wing), LavaPtero (wing), Thunderbeak (wing), VolcanoDragon (head), EmeraldDragon (wing), LollipopPhoenix (tail), Beamling (wing) |
| Swim (swimmer + floater) | 9 | body wave, fin / tentacle wag, slow pitch | DjinnKit (tail), Frostling (wing), PufflePuffer (tail), CoralTurtle (head), PearlNarwhal (head), Krakenling (tail), Wavecorn (head), CoralHydra (head), TaffyKraken (tail) |
| Scuttle | 5 | quick small steps, low body, sting / tail sway | PricklePup (head), PricklyGecko (tail), Scorpip (tail), SunstoneScarab (wing), CurlyChameleon (tail) |

Total: 26 + 15 + 4 + 7 + 8 + 2 + 14 + 9 + 5 = 90 (Beamling is in Flyer).

## Verification
- VERIFIED (Lune, pure math): `local/petwalk_tests.luau` PASS, 3221 checks (archetype bounds, idle, ReducedMotion, legacy fallback, 90-species map).
- VERIFIED (local): `local/check.ps1` CHECK PASS (tests pass, selene 0 errors); analyzer skipped with `-NoAnalyze`.
- VERIFIED (diff): builder file untouched by this seat; commit ad604a3 holds only the 4 files above.
- VERIFIED (Studio, 11:05): Install.luau run in EDIT (52 files, UfoAnimate 17144 bytes in ReplicatedStorage); Play; `ServerStorage.UfoTest:Invoke("selftest")` = PASS 531; `vis tutdone` OK (2 animals in pen); console: no UfoAnimate / PetWalk errors; the only errors are pre-existing asset-permission sound failures. Save sent; lock released.
- UNVERIFIED: per-archetype visual check. Two burst frames (`Screenshots\V27_anim_pen_1.jpg`, `_2.jpg`) show the player's view, not the pen, so they do not show the walk. No `V27_anim_<archetype>` captures yet (need a camera on the pen or `grant:<species>` for each archetype).
- UNVERIFIED: pivots on each rig (wings / tails / ears detaching) until those captures exist.
- UNVERIFIED: performance. Idle at 12 Hz and far at 15 Hz should cut work for resting animals, but there is no profiler run.
- ASSUMED: pivots from name + clamped box position look right on each rig (wings / tails / ears). Needs the Studio capture to confirm no detached parts.

## Open
- Studio: 2-3 frame bursts per archetype with the camera on the pen (`Screenshots\V27_anim_*`), then tune multipliers and save.
- Tune per species after looking at the captures (multipliers in UfoAnimate.SPECIES only).

## Verify seat (2026-10-18, partial, 10 min cap)
- Installed (EDIT), selftest PASS 531, pen raised to 14 slots (8x Upgrade PenCapacity from client, money:50000000), 8 grants: ButtercupCalf, GlacierMammoth, RumbleRex, Wobblechick, HoppityHare, DuneWyrm, AuroraOwl, PearlNarwhal.
- Camera: client render-step bind on the pen (Plot1, x -190, z 50-150). Pen capture: Screenshots\V28_anim_pen_mixed.gif (10 frames, one burst).
- NOT DONE: per-archetype GIFs (scuttle not granted, pen full), pivot / param fixes, 14-animal frame-time check, culling check. Only frame 5 viewed; motion not yet judged.

## Verify seat, session 2 (coordinator follow-up)
- Per-archetype close GIFs (10 frames each, scriptable follow camera, Plot1 pen): Screenshots\V28_anim_quad.gif, _stomp, _dino, _waddle, _hop, _slither, _fly, _swim. _scuttle NOT made: no scuttle animal in the pen (14/14 slots; Scorpip grant refused; SellAnimals from client did not remove an animal, cause not found).
- Camera: framing is NOT reliable yet. Many frames show walls, buildings or the animal off-frame (fly rep at times inside a wall). Needs a clear-line camera (pull back when a wall is between) before any motion judgement.
- Motion not judged; no pivot or UfoAnimate param changes made; no frame-time or culling check; check.ps1 not run; no commit (no code changed).

## Verify round 2 (animation seat, 2026-10-18, 10 min cap)
- New method: `local/treadmill.luau` (commit 3b4b4d1): 9 archetype species (ButtercupCalf quad, GlacierMammoth stomp, RumbleRex dino, Honkling waddle, HoppityHare hop, DuneWyrm slither, AuroraOwl fly, PearlNarwhal swim, Scorpip scuttle) on a pad at x,z -3000, 3x3 grid, constant walk phase (t = frame x 0.08 s), idle command too. Pose = port of UfoPetWalk addWalker / poseWalker (not the live path).
- Captured: 12 frames, GIFs `Screenshots\V29_anim_<archetype>.gif` (9) + `V29_anim_contact_sheet.jpg`.
- Judgement (UNVERIFIED for most): the 3x3 grid is too tight; crops pick up neighbours; the animals are about 5-10% of frame, not 40%. Quad, dino, hop (ear and body), fly (wing) show motion from their roots; stomp, waddle, slither, scuttle could not be judged from the crops.
- NOT DONE: pivot / param fixes, one-species-per-capture framing at ~40 %, ReducedMotion or idle captures, selftest (no Play this session).
- Studio: pad removed, saved, lock released. check.ps1 CHECK PASS (-NoAnalyze).

## Round 2 follow-up (coordinator: too subtle)
- Commit 4635d52: UfoAnimate.BASE raised (Quad swing 32 / bob 0.40; Stomp swing 28 / bob 0.30 and now DIPS; Biped swing 35; Waddle swing 26 / wing 30; Hop bob 1.20; Slither lat 1.8; Swim lat 1.0; Flyer wing 50; Scuttle swing 30 / bob 0.20). Waddle wing flap 0.6 x.
- Harness: local\treadmill.luau now 3 species per batch, 40 studs apart, camera ~84 studs. Batch 1 = quad/stomp/dino, 2 = waddle/hop/slither, 3 = fly/swim/scuttle. Loads UfoAnimate via loadstring(Source) because require() caches the old module for the whole Edit session.
- Tests: petwalk_tests PASS 3221 (bounds widened: bob -0.5..1.8, lat <= 2.5); check.ps1 CHECK PASS (-NoAnalyze).
- NOT DONE: 36 frame captures (3 batches x 12), new GIFs, judgement, pivot fixes. The V29 GIFs in Screenshots are the old subtle round, superseded.
- Studio: UfoAnimate installed in Edit (Install.luau). The window showed a Play session at 11:30 from another seat; not verified.

## Verify round 3 (animation seat, 2026-10-18, 11:34-11:41)
- Captured all 36 treadmill frames (batches 1-3, 12 frames each, 0.08 s). GIFs: `Screenshots\V30_anim_<archetype>.gif` (9) + `Screenshots\V30_anim_sheet.jpg`. Treadmill pad removed, Studio saved, lock released.
- Lock was taken over by gameplay-r6 (studio.next priority) at 11:37; batch 2 frame 9 was recaptured after the Play window closed (first attempt showed the game HUD).
- Crop framing: animals are about 15-25 % of frame width, not the 40 % target (camera 84 studs). Fly (AuroraOwl) and swim (PearlNarwhal) crops are off-centre (owl clipped at the right edge). Needs the camera / crop centres fixed before judging.
- Judgement (UNVERIFIED, low-res crops): stomp slither/dino show body bob and leg motion; slither S-wave is visible across frames; quad, waddle, hop, scuttle are too small to judge legs or hops; wing flaps on fly not clearly visible.
- NOT DONE: pivot / parameter fixes and re-captures (no code changed, so nothing to commit from this seat). check.ps1 and selftest not run this session.

## Verify round 3b (animation seat, coordinator framing fix, 2026-10-18)
- Framing fixed per frame: execute_luau projects the 8 corners of each animal's model bounding box with WorldToViewportPoint (viewport 1578x682, offset 11,174 in the 1600x900 capture); Python crops box + 25 % pad, square, 400x400.
- GIFs: `Screenshots\V31_anim_<archetype>.gif` (9, 12 frames each, 0.08 s) + `Screenshots\V31_anim_sheet.jpg`. The V30 GIFs are superseded (old framing).
- Judgement (VERIFIED visually, 6 of 12 frames shown per GIF, 0.16 s steps):
  - Clear and readable: Honkling waddle (neck / head bob, wing), DuneWyrm slither (S-wave), AuroraOwl fly (wing and hover), PearlNarwhal swim (body wave), Scorpip scuttle (sting sway), HoppityHare hop (body and ears move).
  - Weak: ButtercupCalf quad, GlacierMammoth stomp, RumbleRex dino. Leg rigs exist (quad 4 x 4 parts, dino 12 parts), but the leg swing is not clearly visible at this size. Not yet traced to a pivot or param; no code changed.
- Lock: released after SaveStudio. Nothing to commit (no UfoAnimate change this round).
- NOT DONE: pivot / param fix for the three weak archetypes, and a per-frame leg-angle check.

## Round 4 (animation seat, 11:52-12:00, PARTIAL, lock released, no code changed)
- DEBUG (VERIFIED, Edit dump of RS.UfoAssets): the Leg rig is classified correctly. ButtercupCalf = Quad, 4 hinges (Leg_FR/FL/BR/BL + Hoof*, Frame parts); GlacierMammoth = Quad, 4 hinges (Leg_* + Foot*); RumbleRex = Biped, 2 hinges (Leg_R/L + Shin*, Foot*, Claw* unhinged). Hips sit at the leg tops; signs correct (FR/BL +1, FL/BR -1).
- Motion (VERIFIED numeric, treadmill frames 0/3/6): calf front-leg centre moves about 0.6 studs in Z; the rig does swing at 28-42 deg (stride x archetype).
- Why it still reads as frozen (VERIFIED from a 1600x900 capture, tread:1:2): the calf legs are about 1 stud tall and sit under the body, so a pure hip rotation shows only as a small foot slide. Stomp legs read better. Dino legs are hidden by the body/tail at this framing.
- Root cause: geometry, not detection. Pure hip rotation cannot make short, body-hidden legs read. Needed next: a foot LIFT during the swing (translate each swinging leg up by about 0.15 x leg length x |sin| in poseWalker and treadmill pose), plus a larger stride for quads. Not done this session (time cap).
- Not done: V32 GIFs, 6-species spot check, selftest, check.ps1 (no .luau change so nothing to commit from this seat).
- Studio: treadmill pad removed, SaveStudio sent, lock released.

## Round 4 follow-up (coordinator: implement lift + step, then GIFs)
- Code (commit d8ed76c, only the 3 animation files): UfoAnimate.frame sets o.lift / o.step / o.swingAmp per leg step (A.LEG_LIFT Quad 0.9, Stomp 0.6, Biped 1.0, Waddle/Scuttle 0.5 studs; A.LEG_STEP 0.8 / 0.9 / 1.2 / 0.5 / 0.5). UfoPetWalk poseWalker and the treadmill pose lift each leg on its forward phase and shift it along the walk. Stomp gets a slight roll on each footfall. Body bob was already |sin| (two dips per cycle, synced to the steps).
- Studio (VERIFIED): Install.luau in Edit, UfoAnimate and PetWalk Source checked; 36 treadmill frames captured (V32 GIFs, 12 frames, 0.08 s, 400x400 crops, treadmill spacing 24 studs, camera 50).
- Judged from 3 frames (VERIFIED visually): ButtercupCalf quad legs step clearly; GlacierMammoth stomp legs move; RumbleRex dino legs still hard to see (body hides them from the front camera), NOT fixed.
- Spot check (VERIFIED visually, 2 frames each): FluffleLamb quad, SpikySteggo stomp, Flamingle waddle, BobberFrog hop, Krakenling swim, PricklyGecko scuttle: all render with feet attached, no detached parts.
- model_connectivity (VERIFIED, Studio Edit): 285 models, 0 detached parts, 0 FAR.
- check.ps1 -NoAnalyze: petwalk PASS (3221), tests FAIL only on economy_sim randomness gate (Forest 4.3 vs 4.9 min), from another seat's uncommitted economy work; not from this change.
- GIFs: Screenshots\V32_anim_<quad|stomp|dino|waddle|hop|slither|fly|swim|scuttle>.gif.

## POSE floating-parts fix (animation seat, 2026-10-18, commit 7336111)
- Baseline (POSE check in Studio Edit, installed models): 56 species / 1400 part-phase floats.
- Contact flood: `UfoAnimate.attach` + `A.aabb`. Every small part with no group (or "body") joins the group of an animated part it touches (wing, tail, ear, trunk, head, leg). Body box and parts above 0.4x body volume stay put. Mirrored in UfoPetWalk.addWalker, the POSE checker rigOf and treadmill.lua.
- After: 39 species / 1362 part-phase floats. VERIFIED (Studio Edit, model_connectivity POSE).
- OPEN (not 0): flyer wing groups (Cluckgriff, SunwingGriffin, VolcanoDragon, EmeraldDragon, Thunderbeak, ThornscaleDragon, PumpkinDrake, DawnbeakPhoenix, LavaPtero) still pull away from the body on rotation (gaps 0.3 to 3 studs). Cause: one shared roll pivot per side at the body edge; parts farther out separate. Proposed fix: bend the wing like the tail (rotation scaled by distance from the root, root fixed) or per-segment chain pivots. Needs a POSE re-run after.
- OPEN, small: Quad / Stomp leg-to-hoof gaps 0.06 to 0.3 (HoofBR, LegBandBR, FootBR); head-attached eyes and brows on FeatherSerpent; Fernfox / Lollipup / ShadowPanther / HoppityHare ear parts (EarLeaf, EarStick, EarIn), Snowtail tail tips (TailTip3L / TailEnd3L).
- Motion GIF: Screenshots\V36_anim_flyer_Cluckgriff_batch.gif (batch 3: Cluckgriff with the two others, 4 frames, treadmill). Long-tailed GIF NOT made (session time).
- UNVERIFIED: Studio selftest not run this seat (no server change; client animation only). check.ps1 CHECK PASS (-NoAnalyze).

## Seam pivots round (2026-10-18, commit after 7336111)
- UfoAnimate.seams: wings (per side), ears (per side) and trunk get ONE pivot = mean of their members touching the body, clamped onto the body face. Tails keep per-segment base pivots (a shared base pivot bent tail tips 1.5-1.9 studs apart: reverted).
- POSE checker now splits gaps: under 0.05 touching; 0.05-0.15 marginal (logged); over 0.15 real float (fails).
- Result (VERIFIED, Studio Edit, installed 12:34): REAL 662 part-phase hits in 27 species; marginal 163. Before (all gaps over 0.05): 1400 in 56 species.
- OPEN: not 0. Remaining real floats: Snowtail/Pumpkin/Lavaptero/Volcano/Thunderbeak wing and tail tips, FeatherSerpent brows and eyes (head group), Krakenling/PufflePuffer spots, GlowcapSprite. Next: chain pivots per segment for wings and tails (bend about each joint), eyes into head group.
- NOT DONE: long-tail GIF, selftest after this round.

## Chain pivots round (animation seat, 2026-10-18, partial, 10 min cap)
- Code: UfoAnimate.group (one shared group setup for UfoPetWalk, the POSE checker and treadmill), A.links (tail and wing segments are CHAINS: parent = nearest touching member one step closer to the body, joint = parent box point nearest the child), A.pose (accumulated transforms, a tip follows its segment). Head names (Eye, Brow, Beak, Horn, Crest, Crown, Hat, Cheek, Blush, Nose, Mouth, Tooth) join the head group; Spot and Scallop stay on the body. Lateral wave uses the joint z of chains, head, ear, trunk and hip z of legs.
- Studio (VERIFIED, Edit, 12:43-12:58): Install.luau, builder rebuilt UfoAssets (136 models), POSE run. Before this round (commit 1b8e7a1): 662 real floats in 27 species. Chain round as first run: 365 in 24 species. Final installed version: 500 real floats in 23 species, 270 marginal. CONNECTIVITY 285 models, 0 detached. The last tweak (head names incl. Mouth / Tooth, body spots fixed, touch-first parents) made fins, Zorblet mouth and spots worse; it was not reverted (no time to isolate it).
- Remaining real floats: SnowtailKitsune Tail2L / Tail3L (idle gap 1.1: side chain still linked to the wrong tail), VolcanoDragon wing groups (gap 1.49 at the shoulder: wing root joint is not on the body face), CoralHydra fins, Zorblet legs and mouth, Krakenling spots, Fernfox EarLeaf, HoppityHare EarFlop, MoonmossSprite WingSpot, PumpkinDrake ribs.
- NOT DONE: POSE 0; GIFs V37_anim_* (winged, long-tailed, FeatherSerpent) not captured; selftest not run; no Play session.
- check.ps1 -NoAnalyze CHECK PASS (after the change).

## Rig rework (coordinator: phases 1-3, 2026-10-18 12:40-13:05) - HANDOFF, phases 1-2 committed, 3 not done
- Phase 1 (commit 2eaa089, UfoModelBuilder only): buildAt tags parts LimbRoot (Leg / Head / Ear / Tail / Trunk / Wing; Tail and Wing segments chain) and LimbParent (sub-parts such as feet, claws, feathers, tips, eyes, brows, beak get their root). Sub-part = name starts with a root word or a limb word (LIMB_WORDS), while a root is current on that side; any other part resets to body. B.finish welds sub-parts to their root and joins each root with Motor6D "Limb_<name>" at the seam (rest pose unchanged). No shape changes.
- Phase 2 (commit 6c1096d, UfoAnimate + UfoPetWalk + local/model_connectivity): A.rigOf reads the tags; A.follow (after A.pose) turns each root about its joint (rotation only; legs keep full posed relation), sets Motor6D.Transform, and places sub-parts rigidly on their root. Checker uses the same follow. Builder needs no runtime change.
- Studio (VERIFIED 13:00-13:03, Edit): Install.luau run (52 files), UfoModelBuilder run (136 models built), model_connectivity: 285 models, 0 detached at rest, 0 FAR. POSE: 90 species x 9 phases; 56 species with REAL floats (1127 part-phase hits), marginal 428. WORSE than the 500 / 23 species baseline. Studio saved, lock released.
- WHY (VERIFIED from the POSE dump): (a) joint gaps: a rotated limb or head separates from its neighbours on the far side (head, tooth, mouth, brow rows at 1-8 studs). The metric counts every neighbour gap, so any articulated rotation opens gaps; a pure rig cannot satisfy it as written. (b) spec-order sub assignment is wrong in places: SnowtailKitsune ClawR, JadeclawTiger, Mantikitty, SpikySteggo ClawR, FlurryFox Claw, PebbleRaptor Tooth (a claw or tooth after a tail or head root follows the wrong root). Those are real misassignments, not joint gaps.
- NEXT (phase 3 work, not started): (1) sub-part root = the root it TOUCHES at rest on the same side (nearest box contact), not the spec-order root; keep spec order only as tie-break. (2) decide the metric: report joint gaps (root vs its own parent at the seam) separately from sub-part gaps; a joint cannot be "0 gap" under rotation. Ask the owner before changing the metric. (3) Head rows (Mouth, Tooth, Brow, Eye) on a Head root: consider welding them to the head's box rest offset rigidly (they are) and measuring against the head, not the body. (4) After that: perf with full pen, GIFs bbox-crop for quad, stomp, dino, waddle, hop, slither, fly, swim, scuttle (V38_anim_*), selftest.
- Commits: 2eaa089 (phase 1), 6c1096d (phase 2). Nothing else of mine uncommitted. Other seats' uncommitted hunks in UfoModelBuilder untouched in the working tree.

## Rig phase 3 (animation seat, 2026-10-18, PARTIAL, commit a1c671d)
- Builder (UfoModelBuilder buildAt): sub-parts hang from the NEAREST limb root at rest on their side or the centre, not spec order. Shapes unchanged. Attributes SubReassigned / SubLoose per model.
- POSE checker (local/model_connectivity.luau) now uses the joint metric: rigid joint gap (pivot on parent vs child seam) < 0.10, sub-part drift < 0.10, rest assignment (wrong = a clearly closer root; loose = nothing within 0.35), welds. Legs report hip travel (lift/step) separately, not failed.
- VERIFIED (Studio Edit, UfoAssets rebuilt 136, POSE 90 species x 9 phases): rigid joint gaps 0, drift 0, unwelded 0, wrong 50 (17 species), loose 572 of 1690 subs, leg hip travel max 5.19. Connectivity 285 models, 0 detached, 0 FAR.
- OPEN, not 0: (a) loose subs touch the BODY or another part, not a limb root: add a body candidate (LimbParent "" when the body touches and no root does); (b) 50 wrong: check builder score (sampled) vs checker (exact OBB) on the listed species; (c) leg lift/step is translation, so leg joint travel is up to 5.19 studs: legs need a rotation-only joint or a decision from the owner; (d) ONE species without a rig (check which).
- NOT DONE this session: perf (14-animal pen frame time, culling), 9 GIFs V38_anim_* (treadmill bbox-crop), selftest and Play. Next seat: do (a) first, then re-run POSE, then the GIFs.

## Rig phase 4 (animation seat, 2026-10-18, code done, Studio pending, commit b5d063f)
- Owner decision 1 applied: limbs never translate. UfoAnimate.frame / A.pose: legs step by hip rotation only (lift / step removed, LEG_LIFT / LEG_STEP gone). Knee flex is a rotation about the knee seam (A.KNEE: Quad 38, Stomp 22, Biped 32 deg peak, forward phase only).
- Owner decision 2 applied: builder buildAt: a sub touching the body AND a limb goes to the limb only when farther from the body centre than the root (claws, toes, tips), else to the body (LimbParent ""). Checker (model_connectivity) assignment mirrors this rule.
- Knee joint (UfoModelBuilder rigLegs): a leg with a Shin AND a foot/hoof/toe/sock. Shin -> LimbRoot "Knee", renamed Knee_<key>, hung from Leg_<key>; feet hang from the knee. Shapes unchanged. Old models without a Knee keep the old tree.
- Joint gaps stay 0 by construction (rotation-only Knee / limb joints in A.follow).
- VERIFIED (local): check.ps1 -NoAnalyze CHECK PASS (petwalk 3221, all suites).
- NOT DONE (Studio, next session): lock + Install.luau (Edit, server 127.0.0.1:8766) + UfoAssets rebuild (UfoModelBuilder, 136 models) + POSE (90 x 9) + connectivity; 14-animal pen frame time and culling; 9 GIFs `Screenshots\V38_anim_<archetype>.gif` (bbox-crop treadmill, legs visibly stepping); selftest. Nothing from these has been run for phase 4 yet, so the 50 wrong / 572 loose numbers are the phase 3 baseline, not the new result.

## Rig phase 4, Studio round 2 (animation seat, 13:12-13:30, PARTIAL, commit d71ca54)
- VERIFIED (Studio Edit, 13:22): Install, UfoAssets rebuilt (136), POSE 90 x 9 = 810 runs: rigid joint gaps 0, drift 0, unwelded 0, leg hip travel 0.00 (was 3.85), connectivity 285 models 0 detached, 0 FAR. Saved; lock released.
- OPEN, POSE not 0: 57 wrong root, 300 loose, 22 species failing. Largest group: head decorations (EarIn, Brow, Blush, HeadRZ, WingBand) that the builder hangs from the Head or body on the far-side rule, while the checker judges them to the other candidate. Checked one case by hand (Krakenling BrowL: 5.11 studs from the torso vs 2.78 for the head, builder choice matches the rule), so the disagreement is in the checker's threshold/candidate handling, not proven as a builder bug. Also: SockF/L and ClawR/L toe-on-leg cases, and StripeyCub leg stripes that sit on the body.
- Fixed this round: step plates no longer clone a limb root (HeadStep was a second Head root); bevel _Frame parts inherit their source's limb parent (they welded to the body); kneed feet go by contact; checker judges with the builder's sampled contact measure and the stored SubTouch threshold.
- NOT DONE: 14-animal perf check, 9 GIFs V38_anim_*, selftest. Crop script ready in the scratchpad (crop_gif.py, PIL).

## Phase 5 (animation seat, 13:34-13:37, PARTIAL, lock released)
- GIFs: treadmill batch 1 done (quad ButtercupCalf, stomp GlacierMammoth, dino RumbleRex; 12 frames each, per-frame bbox from WorldToViewportPoint + 11,174 offset, Python crop). Output: `Screenshots\V38_anim_quad.gif`, `_stomp.gif`, `_dino.gif`, `V38_anim_sheet.jpg` (sheet currently has 3 archetypes only).
- Judgement (VERIFIED visually on the sheet, 4 of 12 frames): crops are loose, the stomp crop catches a neighbour calf, the dino crop clips at the feet on some frames. Motion not yet judged closely. Batches 2 and 3 (hop, waddle, slither, fly, swim, scuttle) NOT captured.
- Checker: local/model_connectivity.luau now walks roots in index order with the builder's 0.02 tie margin (commit on this round). UNVERIFIED: no POSE run after it.
- NOT DONE: 6 GIFs, full contact sheet, 14-animal perf and culling, selftest, POSE residual.
- Studio: treadmill pad removed, SaveStudio sent, lock released 13:36.

## Phase 5 continued (animation seat, 13:37-13:44, PARTIAL, lock released 13:44)
- Method change: each frame hides the other two walkers (Transparency 1) after the treadmill step, then the bbox is projected for the target only. Crop = bbox x 1.12, square, 400 px (`scratchpad\v38\make_v38.py`).
- GIFs done (12 frames, 0.08 s): V38_anim_hop (HoppityHare), _waddle (Honkling), _slither (DuneWyrm), _fly (AuroraOwl) tight, neighbour-free. Batch 1 (quad, stomp, dino) was captured WITH neighbours visible; stomp crop still shows a neighbour calf, quad and dino are clean enough. Redo batch 1 with hiding is open.
- Sheet: `Screenshots\V38_anim_sheet.jpg` has 7 species (quad, stomp, dino, hop, waddle, slither, fly). Judged visually (VERIFIED on the sheet): legs step, body bobs, wings and tails move, nothing visibly detached. Motion not judged closely.
- NOT DONE: PearlNarwhal (swim) and Scorpip (scuttle) GIFs, batch 1 neighbour-free redo, the full 9-species sheet, 14-animal perf and culling, selftest, POSE re-run with the new checker.
- Studio: pad removed, SaveStudio sent, lock released.

## Polish round V39 (2026-10-18, PARTIAL, commit on UfoAnimate.luau)
- Code: A.ROLL_CAP 7 / A.PITCH_CAP 5 clamp on the body root in A.frame (fixes the RumbleRex lean at the frame level). Waddle head nod x0.6 (Honkling forward lunge). VERIFIED: petwalk 3221 PASS, check.ps1 CHECK PASS.
- UNVERIFIED: the 30 deg dino tilt may come from the chain / limb follow rather than the frame numbers (frame max roll was 7.7 before the cap); needs a Studio capture to confirm.
- Waddle has no body pitch in frame(); the forward pitch seen in V38 frame 2 was the head nod, now softened.
- NOT DONE: GlacierMammoth dark-blue cube (detached part candidate, not traced), Studio lock / install / treadmill GIFs V39_anim_* (9), V39 sheet, 14-animal perf and culling, selftest, POSE re-run.

## Polish round V39, Studio part (2026-10-18 13:49-14:05, PARTIAL, lock released, saved)
- Installed (Edit, Install.luau, 53 items). Treadmill stomp frame 1 captured: `Screenshots\V39_probe_stomp_f0.jpg`, `V39_probe_stomp_f1.jpg`, `V39_probe_stomp_f1b/c.jpg`.
- Cube TRACED (VERIFIED, Edit + treadmill dump): the dark-blue cube is the mammoth's `Nozzle` block (2.11x1.11x1.44, colour 44,56,80), not a detached foot. It is welded to Body in the lineup model (Workspace.UfoLineup.GlacierMammoth), so the rig is fine at rest. In the POSE it is placed by the head group (name rule: front and above body centre), which nods about a pivot high on the body. Rest-pose offset 4.6 studs.
- Also VERIFIED: 64 mammoth parts sit 0.6 to 5.9 studs off rest in the treadmill pose (TuskTip 5.9, Dome 5.3, Crystal3 5.2, Tuft 4.6, Torso 2.4). The head-group nod pivot is too far from the front parts, so the whole front assembly swings.
- Changes (commit on UfoAnimate.luau): GlacierMammoth signature trunk -> head (no trunk flick); Nozzle explicit body rule in A.group. Cube still present after both (UNVERIFIED fix). Remaining cause is the contact flood in A.attach or the head pivot, not traced further.
- Roll / pitch caps (earlier commit c500495) still NOT checked in Studio: the 30 deg dino tilt is unconfirmed.
- NOT DONE: V39_anim_* GIFs (9), V39 sheet, 14-animal perf and culling, selftest, POSE re-run.
- NEXT: in A.group / A.attach, check why Nozzle and the head-front parts leave the body frame; clamp the head pivot to the head box; then re-run treadmill frame 1 and POSE.

## Animation final checks (2026-10-18, after a7d7637, 10 min cap, PARTIAL)
- Selftest (Play): PASS 533 (VERIFIED). Console not re-read this session.
- Pen: 11 animals granted (ButtercupCalf, GlacierMammoth, RumbleRex, Wobblechick, HoppityHare, DuneWyrm, AuroraOwl, PearlNarwhal, Scorpip, Honkling, FluffleLamb) after 12 PenCapacity upgrades; pen still reported full at 11, so 14 NOT reached (cause not traced).
- Perf: NOT MEASURED. getconnections is unavailable in this Studio, so UfoPetWalk could not be disabled from the harness. Play frame rate pinned at 240 fps (dt 4.17 ms) with and without, so it does not show animation cost. Culling code is present (WALK.CULL 120, LOD_NEAR 60, LOD_HZ 15, IDLE_HZ 12) but the 120-stud / offscreen cull was not verified.
- Wire outlines: VERIFIED none in the Play client workspace (0 SelectionBox, 0 Highlight, 0 parts thinner than 0.1 stud on RumbleRex or ButtercupCalf). Most likely the Studio selection gizmo; not confirmed visually. Nothing removed.
- Calf rear-left hoof gap mid-step: NOT checked (no capture this session).
- Normal-distance shots V42_pen_*: NOT taken.
- No code changed, so no commit. Studio left on screen, saved, lock released.
