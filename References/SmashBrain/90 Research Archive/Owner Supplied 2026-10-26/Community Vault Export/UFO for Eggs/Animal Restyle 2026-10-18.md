> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Animal Restyle (owner item 57) - 2026-10-18

Owner decision (DECISIONS.md 2026-10-18): animals are Blender bevelled voxel MESHES with subtle brick/stud lines, uploaded like the UFO meshes. Luau bevel work stopped.

## Done (batch 1: 6 heroes)
- Blender kit `assets/animals/src/animal_kit.py`: boxes per part, one object per colour, Bevel modifier (0.07, 2 segments), eyes (white sclera, black pupil, glint) in the mesh. Hero FBX in `assets/animals/hero/`.
- Uploaded via `assets/upload_model.py` (Open Cloud, same creator as UFO meshes). All six moderation Approved. IDs in `assets/animals/ids.json`:
  Wobblechick 87786996753045, HoppityHare 80070829611622, Honkling 118688152329230, AuroraOwl 86177394303077, GlacierMammoth 129926123200388, RumbleRex 95188908134715.
- Builder: `A_MESH` table in `UfoModelBuilder.luau`. The part model keeps its rig/attributes; its parts go invisible (Transparency 1); a MeshPart from the uploaded asset (loaded with InsertService:LoadAsset, because scripts cannot write MeshId) is welded to Body in the same bounding box.
- Commit `0a53ef3`. Studio: builder re-run in Edit (136 models built). Place saved (Ctrl+S).
- Blender lineup `Screenshots\V17_animals_lineup_heroes_blender 2026-10-18.png` (6 heroes, rendered from the exported meshes).

## Self-critique against FB_52 (VERIFIED from the Blender render)
- Chunky blocks, bevelled edges, saturated colours, big square eyes: MATCH.
- Brick/stud texture: NOT DONE (plain colour). Owner asked for subtle brick lines; needs a baked texture or normal map.
- Legs/tails: thick enough on the hero meshes; GlacierMammoth trunk reads small at lineup distance.
- Rarity colour variants and mystical FX: not yet re-applied on the mesh path (FX attributes are still set on the model).

## Not done
- Studio lineup of the mesh heroes: UNVERIFIED. The Studio viewport rendered blank in screen_capture (possibly the window state), so no Roblox-side lineup yet.
- Per-species Blender builds for the other 84 species: not started. Needs one spec per species (ported from the Luau part specs or new), batches of ~10 with upload + commit each.
- Connectivity: moot for single MeshParts; the checker still reports the hidden parts as invisible (ignored).
- Selftest: UNVERIFIED. Blocked by `UfoPlace` (coder seat owns the Install fix). Re-run after their integration.
- Orientation of the FBX in Roblox (Blender -Y front vs Roblox -Z): ASSUMED correct from the export settings; UNVERIFIED in Studio.
- Mesh colours: the FBX material colours may not carry into Roblox (possible grey): UNVERIFIED.

## Tags
VERIFIED: uploads approved (ids above), Blender render, builder run in Edit (136 models), commit 0a53ef3, Studio saved.
ASSUMED: FBX orientation; the welded MeshPart sits in the old footprint.
UNVERIFIED: the Roblox-side look, selftest, colour survival, connectivity on the mesh path, the 84 remaining species.

## Batch 1 v2 (brick kit, WIP) - 2026-10-18 later
- Kit: `assets/animals/src/brick_kit.py` = bricks per box (~0.7 stud), gaps 0.1 as brick lines, bevel per brick, per-brick tone (0.7-1.14), square eyes with white frame. Heroes: `assets/animals/src/heroes_v2.py`. FBX v2 local in `assets/animals/v2/` (1.5k-10k polys per hero). Commit recorded in git log.
- Renders (VERIFIED from Blender): `Screenshots\V17_animals_close_A_blender 2026-10-18.png` (Wobblechick, HoppityHare, Honkling) and `..._close_B_...` (AuroraOwl, GlacierMammoth, RumbleRex), plus `V17_animals_heroes_v2_lineup_blender` and `V17_animals_heroes_v2_blender`.
- Self-critique vs FB_52: brick courses, bevel and square eyes now read. Still short: eye pupils look notched at 3/4 (eye plate needs to sit proud of the head), Rex reads as a stack of blocks with thin crown posts, mammoth trunk is hard to read, the ground and sky are flatter than FB_52's saturated look, and no baked brick texture or normal map yet.
- NOT uploaded and NOT wired: v1 uploads (IDs above) are still the ones in the builder until v2 passes the bar.
- Roblox-side capture: BLOCKED. Studio viewport screen_capture renders blank (window parked/minimized; the owner rule forbids restoring it). Orientation and colour in Roblox remain UNVERIFIED.
- Remaining 84 species: not started (the coordinator said batch them only after the Roblox-side check passes).

## Batch 1 v3 (solid + baked texture, WIP) - 2026-10-18 late
- Kit `assets/animals/src/solid_kit.py`: each hero = one solid bevelled body (no separated cubes) + a flat eyes mesh (white frame, white sclera, black pupil). Brick look is a surface pattern: Brick Texture grooves + AO, baked to one 1024 PNG per hero (`assets/animals/v3/<Name>_tex.png`), embedded in the FBX. Heroes: `assets/animals/src/heroes_v3.py`. FBX v3 local (body 270-450 polys, eyes ~36).
- Renders (VERIFIED from Blender, Standard view, warm key + sky fill): `V17_hero_Wobblechick_v3_close_b.png`, `V17_animals_v3_front_blender 2026-10-18.png`, `V17_animals_v3_back_blender 2026-10-18.png`.
- Self-critique vs FB_52:
  - MATCH: solid chunky silhouettes, big square eyes with dark frame, saturated colours after the sRGB->linear fix (mammoth blue, Rex purple, Wobble yellow).
  - GAP: brick courses do not read. Smart-project UVs turn the grooves into vertical streaks on tall parts. Cube projection gave colour bleed (red comb smeared over the head) because one body mesh carries several parts' colours across shared faces.
  - GAP: lighting still soft; the mint ground takes a lot of the frame.
  - GAP: ears and trunks are plain slabs; no per-part bevel detail beyond the 0.1 body bevel.
- NOT done: upload, wiring, Studio Play capture, the 84 other species. Held on purpose: the grooves and colour bleed need a per-part UV or atlas fix first, and uploading below the bar would put sub-par assets in the group.
- Proposed fix (needs a decision): give each part its own UV island (or one atlas per part colour) so the groove pattern follows each part's faces without bleeding, then re-run the three renders.

## v4 atlas (WIP) - 2026-10-18 latest
- Kit `assets/animals/src/atlas_kit.py`: each part is its own bevelled object with its own UV island packed into one 2048 atlas; colour x Brick Texture in object space (horizontal grid, 0.5 stud tiles, offset rows); AO multiplied in (strength 0.25). One material and one texture per animal. Heroes: `heroes_atlas.py`.
- Eyes (FB_52 rule, VERIFIED in render `V17_hero_Wobblechick_v4b.png`): white square, thin dark rim, centred black pupil about 45 %, same on both sides.
- Colours clean; no vertical streaks; no colour bleed between parts.
- GAP vs FB_52 spec (Animal Style Spec FB_52.md): tiles are FLAT grooves in the colour texture, not raised, bevelled bricks with a top highlight and bottom shadow. Needs a baked normal map (or real brick geometry) plus AO. Not done.
- GAP: mammoth ears are not yet rimmed panels; tusks are not tapered/curved; trunk not yet stepped segments.
- Heroes built so far: Wobblechick, HoppityHare, Honkling, AuroraOwl (v4 files in assets/animals/v4). GlacierMammoth and RumbleRex: not rebuilt in v4.
- NOT done: upload, wiring, Studio capture, the 84 other species, close side-by-side with FB_52.

## Batch 1 v5 (HD raised bricks) - 2026-10-18 evening
- Kit `assets/animals/src/hd_kit.py`, heroes `heroes_v5.py`. Raised bevelled running-bond bricks built as a high-poly copy, normal + AO baked onto the low-poly atlas (1024). Local output `assets/animals/v5/`. Commit 42790b6.
- Mammoth: rimmed ears (raised frame, darker inset), tapered ivory tusks, stepped trunk, stretched taller, deep red-brown per FB_52 (the name GlacierMammoth is kept). RumbleRex: crown band and arms.
- Uploaded (Open Cloud, Approved): meshes and colour/normal decals, ids in `assets/animals/ids.json` under `v5`. Builder wired (commit 1580421): A_MESH v5 + SurfaceAppearance from A_TEX.
- Self-critique vs FB_52 (VERIFIED from the Blender render, `Screenshots/V18_animals_heroes_v5_vs_FB52.png`): bricks, bevel, colours, eyes MATCH. Mammoth still short on head size and ear angle. Rex still reads as blocks.
- Studio (VERIFIED, read-only): all six v5 mesh ids LoadAsset in Edit with plausible sizes. Not done: builder rebuild, Play capture, orientation check, selftest.
- ASSUMED: image id = decal id + 1 (check Decal.Texture in Studio).
- UNVERIFIED: in-game look and orientation of the FBX, SurfaceAppearance rendering, 84 remaining species (not started).

## Progress log (ANIMAL LEAD, r14, 2026-10-18) - for the successor
- DONE: heroes colour pass (commit d8f4baa). Wobblechick, HoppityHare, Honkling, AuroraOwl, RumbleRex and GlacierMammoth are muted to TAE-like tones (mammoth slate blue, was neon). Local CHECK PASS.
- DONE: Studio Edit rebuild of the 136 models with the muted heroes (builder run, no errors). Place saved. Lock released.
- NOT DONE (hero shapes, step 2/3): mammoth head chamfer and ear/trunk/tusk checks, angled legs, chamfered snouts, brows, claw/teeth wedges, stripes. Most parts already exist in code (HeadCham, rimmed Ear/EarRim/EarInset, Tusk/TuskTip, stepped Trunk); they still need a visual check in Studio.
- NOT DONE: lineup shot. A clean one needs the six heroes spaced in a row on the real map (the first attempt overlapped and was not saved as V22). Target file: Screenshots\V22_animals_batch1.jpg.
- NOT DONE: gold + sparkle rarity check (step 4). A_AURA already sets AuroraOwl and GlacierMammoth to frost aura; gold for Legendary+ is unverified.
- REMAINING: 84 species in batches of ~10, in this order of the roster in UfoModelBuilder.luau (animal() calls): Farm (Wobblechick ... StarhoofPony, Zorblet, HaystackGolem...), then Forest, Frozen, Dino, etc. Each batch: shape pass, muted colours, lineup shot, check.ps1, commit (Opus co-author line), save.
- REMAINING checks: model_connectivity (0 detached), selftest PASS, weight/gender tags and size-by-egg are NOT this seat's job.

## Side-by-side comparison (r14, owner: "compare them to the image and fix what's wrong")
- Shot: `Screenshots\V22_heroes_spaced_lineup.jpg` (6 heroes spaced 12 studs, camera on the back side, so NOT a true front view), `Screenshots\V22_heroes_front_r14.jpg` (front view, camera at z -165 facing -Z), side-by-side `Screenshots\V22_side_by_side_heroes_vs_FB52.jpg` (left FB_52 lineup, right our front view).
- Mammoth (GlacierMammoth): DIFFERENT. TAE mammoth is red-brown with curved tusks and a clear trunk; ours is slate blue (owner r7 colour) and the trunk does not read at lineup distance. Trunk tone lightened (r14 Luau edit, not yet confirmed in Studio). Open: the spec says deep red-brown, the owner chose blue; ask the owner before recolouring.
- Rex: DIFFERENT. TAE rex is a bulkier, more forward-leaning shape with angled legs; ours is a stiff block with a flat crown. Not yet fixed.
- Owl (AuroraOwl): CLOSE. Pale face disc, brows and eyes match; wing bands are a cut-out look rather than FB_52's ring bands.
- Goose (Honkling): CLOSE in colour and proportion. Hat and scarf read.
- Hare (HoppityHare): CLOSE. Tall ears and carrot present, but the body is blocky.
- Wobblechick: not in the comparison view (ended off-frame).
- Still to do: rex shape, mammoth trunk and tusk check with the trunk-tone edit in Studio, rarity/gold check (not started), 84 species (not started).

## r14c comparison (rex + mammoth vs FB_54 and the in-game TAE reference)
- Shots: `Screenshots\V22_heroes_front_r14c.jpg` (front view after edits), `Screenshots\V22_side_by_side_rex_mammoth_r14c.jpg` (left TAE rex FB_54, middle our rex, right our mammoth).
- Rex: STILL DIFFERENT. TAE rex is a long horizontal body with a low forward head and thick legs; ours is an upright block with a crown. Edits applied (torso pitched -12, bigger jaw, thicker tail, Torso 3.4x2.8x3.6) but the upright pose is still there. Next: pitch the whole body forward more (about -25 on the torso and neck), lower the head to torso height, and angle the legs.
- Mammoth: trunk now reads as a dark column hanging from the head centre. Forehead dome and chamfered brow added; ears angled out 50. Still different from TAE: TAE mammoth is red-brown with tusks that curve down and out; ours are short and tucked. Colour stays slate blue (owner: keep our species in TAE style).
- Gold + sparkle rarity check (step 4): NOT DONE as a real test. Legendary+ get an aura (A_AURA / A_AURA_DEF in UfoModelBuilder.luau, sparkle/flame/frost), but a whole-animal GOLD body is NOT implemented. This is a gap to build, not a verified result.
- Rollout batch 1 (next 10 species): NOT STARTED this session. Hand off to the next seat with the side-by-side method above.
- HANDOFF: lock released after this save; commits 70277f9 (trunk tone), 608050c (rex/mammoth shapes).

## r15 (ANIMAL LEAD, gold + shapes)
- GOLD rarity body: DONE in code (`goldBody` + `GOLD_SET` in UfoModelBuilder.luau, commit 4590647). Legendary and above (rank 5+) turn gold with a `GoldSparkle` ParticleEmitter on the PrimaryPart. VERIFIED in Studio Edit: AuroraOwl, RumbleRex and GlacierMammoth render gold (`Screenshots\V22_r15_gold_front.jpg`). The sparkle emitter is built in but NOT visually checked in a Play session.
- Rex long/low/forward-leaning: edited (torso pitched -20, neck -40, head lower and forward). ASSUMED pose from the numbers; in the gold shot the rex still reads upright. Needs a side view to confirm.
- Mammoth tusks long and curving forward: edited (Tusk 2.0, Tusk2 1.6, tip 0.9). The gold colour hides them in the front shot; UNVERIFIED.
- Batch 4 (21 species): NOT STARTED. Next seat: follow the side-by-side method above.

## r16 (ANIMAL LEAD, final for this seat)
- Gold mutation fix: DONE. The tier-based gold body is reverted (commit b1e0aef). Gold is the existing Golden MUTATION: UfoPlot recolours any pen animal to PET_LOOK.GOLD with sparkles, for any species. Gold is NOT on Legendary+ by rarity. Mapping: GOLD = Golden mutation (no new mutation added).
- Rex side view: `Screenshots\V22_r16_rex_side.jpg` showed the torso and neck pitched so hard the body looked detached from the legs. Fixed in commit 4d20430 (torso -8, neck -18, head -8). Pitch fix NOT yet re-captured in Studio.
- Mammoth tusks, normal colour: in `Screenshots\V22_r16_heroes_front.jpg` the tusks read as white beside the dark trunk. Long curving tusks are in the code; visual check of the curve still needs a side shot.
- Six-hero side-by-side vs TAE: `Screenshots\V22_side_by_side_6heroes_TAE_r16.jpg` (left FB_52 lineup, middle FB_54 rex, right our front view of the six heroes).
- Batch 4: dropped (assigned to another seat).

## Batch 3 (animal-batch3 seat, 2026-10-18) - handoff
Species (21, from assets/animals/species/batches.json "batch3"): sub-batch 1 Mantikitty, MeteorRex, MirageJackal, MittensWalrus, MoonMochi, MoonmossSprite, MossGolem; sub-batch 2 PearlNarwhal, PebblePenguin, PebbleRaptor, PricklePup, PricklyGecko, PuddlePiglet, PufflePuffer; sub-batch 3 PumpkinDrake, SandBasilisk, Scorpip, ShadowPanther, SnoozySloth, SnorkelOtter, SnowballSeal.

DONE (VERIFIED where stated):
- Edits in UfoModelBuilder.luau, only the 21 species blocks (commits ef190c7 sub-batch 1, 37affbd sub-batches 2-3). Muzzle/snout wedges ("w"), brows (dark, tilted), wedge claws (SmoothPlastic "kw"/"mkw"), two-tone legs. MeteorRex and PebbleRaptor rebuilt on the RumbleRex / TAE FB_54 pattern (long low forward torso, forward neck, chamfered snout, big jaw + teeth). check.ps1 CHECK PASS after each edit.
- Studio: builder re-run in Edit after sub-batches 2-3 (136 models built, no failures), place saved (VERIFIED by builder report).
- Lineup harness (shared): local/lineup.luau (commit e4b5e13 + f91db3c). `_G.LINEUP_CMD = "lineup:A,B,..."` clones species onto a clean grass pad at x,z=3000, 25-26 studs apart, 3/4 camera, LookVector check (VERIFIED: camera now faces the row). `lineup:clean` removes. Capture: local/pwcap.ps1 (VERIFIED, PrintWindow 1600x900).
- Shots (VERIFIED visually, all 7 species visible per set, clean grass background):
  - Screenshots\V22_rollout_b3_shot1_lineup.jpg (sub-batch 1)
  - Screenshots\V22_rollout_b3_shot2_lineup.jpg (sub-batch 2)
  - Screenshots\V22_rollout_b3_shot3_lineup.jpg (sub-batch 3)
  - Earlier, not clean: V22_rollout_b3_part1.jpg (sign behind), V22_rollout_b3_part1_r2.jpg (overlap, camera behind wall).

NOT DONE:
- Review vs TAE and fixes: NOT DONE as a real pass. Read of the shots: at this distance the small species (PricklyGecko, PebbleRaptor, PuddlePiglet, PebblePenguin) read as small blobs; brows, claws and snout wedges are not legible. Need a closer framing (3-4 species per shot) before judging against FB_52 / FB_54. Weakest visually: PricklyGecko, PebblePenguin, SnoozySloth (no change made), ShadowPanther (dark brow hard to see).
- SnoozySloth: no edits in this pass (only the builder and shot).
- model_connectivity (0 detached): NOT RUN.
- selftest (ServerStorage.UfoTest "selftest" PASS): NOT RUN.
- Install.luau: NOT run this pass (builder-only change). Run before the owner sees the animals in play.
- Gold/sparkle rarity check for these species: NOT DONE.

TAGS: VERIFIED = builder report, check.ps1, lineup shots, commits above. UNVERIFIED = TAE likeness, connectivity, selftest, play-mode look. ASSUMED = wedge orientation (w = tall face +Z) matches the mirrored-side rule in the builder.

NEXT SEAT: (1) lineup:3-4 species per shot at closer framing, 3/4 view, review each against FB_52/FB_54; (2) fix weak species; (3) run local/model_connectivity.luau in Edit; (4) selftest; (5) update this section (append only).

## Batch 4 (21 species, seat animal-batch4) - 2026-10-18
- DONE (commits): bc3f049 = wedge snouts / muzzles / beaks on Snowtail, Starhoof, Starfrost, Stripey, Triceracorn, Sundae, Stompy; brow wedges on Spiky + Stompy; front claw on Spiky; Swanlet beak. e4b5e13 carries round A = brow + claw wedges on 16 species (Snowtail, Starfrost, Starhoof, Sunbeam, Sundae, Swanlet, Thornscale, Thunderbeak, Tiki, Toadstool, Triceracorn, Tuca, Volcano, Wavecorn, Zorblet, Sunwing). Round A landed inside another seat's commit because the git index was shared; no content lost.
- VERIFIED: builder runs in Studio Edit (136 models), local check PASS, lineups shot on the shared harness: `Screenshots\V22_rollout_b4_part1.jpg`, `V22_rollout_b4_part2.jpg` (before round A), `V22_rollout_b4_g1.jpg`, `V22_rollout_b4_g2.jpg`, `V22_rollout_b4_g3.jpg` (after round A).
- NOT DONE against the bar (honest read of g1-g3): thick legs with feet on Starhoof, Starfrost, Swanlet, Wavecorn, Thunderbeak (legs still thin); big head on most; teeth wedges on most; SunstoneScarab, TaffyKraken, SunwingGriffin got no new parts; the stud texture is not readable at lineup distance; brows are too small to read in the shots. Needs a close-up pass.
- PENDING: model_connectivity (0 detached) and selftest. Not run yet.

## Batch 2 (rollout seat, 2026-10-18)
- Species (21, batches.json "batch2"): FluffleLamb, FlurryFox, FossilGolem, Frostling, FrostwingDrake, GlimmerStag, GlowcapSprite, GumdropBear, GummyGolem, HaystackGolem, Hootlet, HumpyCamel, JadeclawTiger, Krakenling, LavaPtero, LeafKitsune, LeafyLongneck, LilyKappa, LollipopPhoenix, Lollipup, MallowBunny.
- Sub-batch 1 (7 species) edits, UNCOMMITTED in UfoModelBuilder.luau: muted colours (FluffleLamb, FlurryFox, FossilGolem, Frostling, FrostwingDrake, GlimmerStag, GlowcapSprite) and wedge snouts (FluffleLamb, FlurryFox, FossilGolem, GlimmerStag). Brows, claws, rimmed-ear and stripe work NOT done. Check PASS.
- Studio (VERIFIED): lock taken 09:52, installed via Install.luau fetch, builder run in Edit (136 built), place saved, lock released.
- Lineup shot: NOT obtained. Two attempts showed the map with no animals in frame (camera/placement issue), so no V22_rollout_b2_part1.jpg was kept. UNVERIFIED look.
- Remaining: sub-batch 1 shot + TAE comparison + commit; sub-batch 2 (GumdropBear ... MallowBunny, 7 species after LeafKitsune) and sub-batch 3 (LilyKappa ... MallowBunny) not started. Connectivity and selftest not run this session.
- DONE (later in batch 4): model_connectivity = 285 models, 0 with detached parts, 0 FAR, 0 zero-size (Animal 98 models / 0 detached). Selftest (Studio play, UfoTest selftest) = PASS 528, play stopped. Console: asset-permission sound load errors (owner asset access, not from this change); selftest-deliberate warnings only otherwise. Lock released, place saved.

## Batch 2 handoff (rollout seat, 2026-10-18 later)
- DONE: sub-batch 1 committed as 9c6801c (7 species: FluffleLamb, FlurryFox, FossilGolem, Frostling, FrostwingDrake, GlimmerStag, GlowcapSprite). Only my hunks staged; the builder file still has other seats' uncommitted hunks (batch 1/3/4 species, tech seat helper). Do not stage whole-file.
- NOT DONE for sub-batch 1: lineup shot via local\lineup.luau + local\pwcap.ps1 (3-4 per shot), TAE review, and the full bar (brows, claws, rimmed ears, thick legs with feet). Colour + wedge snouts only.
- NOT DONE, sub-batch 2 (7): GumdropBear, GummyGolem, HaystackGolem, Hootlet, HumpyCamel, JadeclawTiger (stripes as dark bars per FB_58-60), Krakenling. Edit only these blocks.
- NOT DONE, sub-batch 3 (7): LavaPtero, LeafKitsune, LeafyLongneck, LilyKappa, LollipopPhoenix, Lollipup, MallowBunny.
- NOT DONE: connectivity (model_connectivity, 0 detached), selftest, final shots Screenshots\V23_batch2_*.jpg.
- Studio protocol: take studio.lock (noclobber, 8 min max), install via Install.luau fetch (HttpEnabled on, then off), run UfoModelBuilder.luau in Edit, shot, SaveStudio, release lock. Studio stays on screen; never StudioOffscreen.ps1.
- Lesson from this seat: the first two captures had no animals in frame. Place the row in front of the camera on the open floor and verify the shot before saving.
- VERIFIED: check.ps1 CHECK PASS on the sub-batch 1 edits; Install + builder Edit run succeeded earlier (136 built); STATUS and this note updated.

## Batch 3 review (animal-batch3 seat, 2026-10-18, second pass) - VERIFIED
- Close lineup shots (3-4 species per shot, 3/4 view): Screenshots\V23_batch3_shot1..6.jpg (all 21 batch 3 species, Studio on screen). Pre-fix close shots: V23_batch3_review_A..F.jpg.
- Reviewed each species against FB_52/FB_54/hero bar. Weak ones fixed (commit 74149cc, only these hunks): PricklyGecko (taller body, 0.5-wide legs), PebblePenguin (bigger white belly), SnoozySloth (bigger head, bigger eye patches, thicker legs and feet). SnoozySloth had no edits before.
- Still weakest, NOT changed: PricklyGecko remains small and low at lineup range; PearlNarwhal reads as a pale blob from 3/4; SnorkelOtter and MittensWalrus tusks hard to read. ASSUMED fine for now, owner to judge.
- model_connectivity (Edit): 285 models, 0 with detached parts, 0 FAR, 0 zero-size.
- selftest (Play, ServerStorage.UfoTest "selftest"): PASS 528. Play stopped. Console: only asset-permission warnings (sound IDs not authorised to the experience) and UIBlox warnings, none from batch 3 code.
- Builder run in Edit (UfoModelBuilder.luau via HTTP): built 136 models, no failures. Install.luau not run (no server or plug-in change).
- Tags: VERIFIED = lineup shots, connectivity, selftest, commit. UNVERIFIED = TAE likeness by owner eye, play-mode look. ASSUMED = wedge orientation per builder rule.

## Batch 4 (animal-batch4 seat, 2026-10-18 later) - final pass
- Edits: only the 21 batch 4 species blocks in UfoModelBuilder.luau, commit ac86dcb (45/45 lines, staged by hunk; the shared index was reset once by another seat's commit, so the hunks were restaged and committed in one step).
- Thick legs + wider feet/hooves: Starhoof, Starfrost, Swanlet, Wavecorn, Thunderbeak. Big heads (in place): Starhoof, Starfrost, Snowtail, Tuca, Sunbeam, Stripey, Sundae, Stompy, Triceracorn, Wavecorn, Thunderbeak, Volcano, Thornscale, Sunwing, Swanlet. Teeth wedges (kv) on every species with a mouth: Starhoof, Starfrost, Zorblet, Sunbeam, Stripey, Sundae, Snowtail, Triceracorn, Wavecorn, Taffy. Birds with beaks, toads and the existing-teeth species unchanged.
- Real passes: SunstoneScarab (thicker legs and feet, bigger head plate, bigger mandibles); TaffyKraken (thicker tentacles, bigger head, teeth); SunwingGriffin (thick eagle and lion legs, bigger head, bigger ruff). These are dimension passes, not new silhouettes: still judged moderate against FB_54/FB_58.
- VERIFIED: check.ps1 CHECK PASS; Studio Edit builder run (150 assets built, no error); model_connectivity 285 models, 0 detached, 0 FAR, 0 zero-size (the 75 hidden-inside brow/tooth parts are waste, not failures); selftest PASS 528 (Play stopped); lineup shots Screenshots\V23_batch4_s1.jpg .. V23_batch4_s7.jpg (3 species per shot, 3/4 view, clean pad); place saved.
- NOT DONE: a dedicated close-up stud check (the 3-up lineups are at lineup distance; close-up not captured); the brows on the enlarged heads are hidden-inside on several species (waste only, visible in shots as small); no TAE side-by-side for batch 4 this seat. UNVERIFIED: how the bigger heads read against the hero bar in Play.
- Studio lock: taken 10:00:50 after waiting for ANIMAL ROLLOUT B1 part1 to release; released 10:01:51 (within 8 min). studio.next named tech-bevel after that; no further Studio work by this seat.

## Batch 2 final (rollout seat 2, 2026-10-18 10:05)
- DONE (commit 5a202d7, Haiku co-author): all 21 batch 2 species edited, only batch 2 blocks. Brows on all 21 (dark or tinted "m" boxes), claw wedges ("mkw") on feet/paws of most, bunny buck tooth, JadeclawTiger body bands now dark (15221E) per FB_58-60, rimmed-ear inset on HumpyCamel. Sub-batch 1 bar items added in the same commit (brows, claws).
- VERIFIED: check.ps1 CHECK PASS; builder run in Studio Edit (no build failure in console); lineup shots `Screenshots\V23_batch2_shot1..4.jpg` (16 species, all visible on clean grass); model_connectivity: 285 models, 0 detached, 0 FAR, 0 zero-size (hidden-inside parts are expected, e.g. brows inside the head); place saved (SaveStudio).
- NOT DONE: selftest (not run this session; lock time limit); thick-leg/big-head pass on Starhoof-style species not re-checked against FB_52 in close-up; rarity/gold not touched; AnimalStud already the body material (BRICK constant).
- UNVERIFIED: look vs TAE beyond the lineup shots; the brow and claw sizes are a first pass (read from the shots at lineup distance, not close-up).
- Lock released after ~2 min of Studio work.

## Batch 1 (animal-batch1 seat, 2026-10-18) - 21 species
- Commits: b1a2cbe (the 7 muted/wedge-snout hunks left by the previous seat: AcornSqueak, Beamling, BobberFrog, BongoMonkey, ButtercupCalf, Cluckgriff, CocoaCow) and a51cfdc (bar pass, 28 lines). Only batch 1 blocks staged; the shared index was reset once by another seat, so both commits were re-staged and committed in one command. Tech helper and BEVEL flag hunks left alone.
- Bar pass (VERIFIED in code, CHECK PASS): brows added on 17 species (AcornSqueak, Fernfox, DuneFennec, BobberFrog, CurlyChameleon, CocoaCow, CupcakeKitty, Fluffcorn, Cluckgriff, DawnbeakPhoenix, DjinnKit, DuneWyrm, FeatherSerpent, EmeraldDragon, Flamingle, CoralTurtle, ButtercupCalf); claw wedges on AcornSqueak and BongoMonkey; legs thickened on ButtercupCalf, Fernfox, DuneFennec, CurlyChameleon, CocoaCow, Fluffcorn, Cluckgriff (front/back 0.6), DawnbeakPhoenix, Flamingle (0.4).
- NOT changed: CrystalYeti (already had brow, claws, teeth, legs); CoralHydra (brow needs a per-head offset, not done); Beamling (one big eye, no legs; chin wedge only). Rimmed ears with dark insets, teeth wedges and AnimalStud were NOT audited per species: ASSUMED present via BRICK on all animal bodies; UNVERIFIED per species.
- Studio (VERIFIED): builder run in Edit via HTTP (150 UfoAssets children, HttpEnabled off). Lineup shots, 3 species each: Screenshots\V23_batch1_shot1..7.jpg (all 21 species covered). model_connectivity: 285 models, 0 detached, 0 FAR, 0 zero-size. Selftest (Play, ServerStorage.UfoTest selftest): PASS 528, Play stopped. Console: asset-permission sound warnings and UIBlox warnings only, none from batch 1. Place saved.
- Tags: VERIFIED = commits, check PASS, builder, shots, connectivity, selftest. UNVERIFIED = TAE likeness of each species by owner eye, rimmed ears and teeth per species, AnimalStud rendering on these 21.
