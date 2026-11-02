> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
updated: 2026-10-17
---
# Owner Feedback Tracker 2026-10-17 (items 1-52)

Source: `OWNER_FEEDBACK_2026-10-17b.md`. Code checked in `.tools/UFOForEggs` at HEAD `02e9748` by grep and targeted reads (no Studio).
Status: **CODE** = the change is in the current code. **OPEN** = not done, or only partly done (missing part stated). **PROCESS** = ongoing.
Counts (code audit): CODE 44, OPEN 4, PROCESS 4.
**2026-10-18 V15 Studio pass (integrator R3, selftest PASS 500 twice): VERIFIED 39, BROKEN 1, UNVERIFIED 12.** Status column below = that pass. Screenshots `Screenshots\V15_*.jpg`.

| # | item (short) | status | how | commit/file:line |
|---|---|---|---|---|
| 1 | Compare HUD to TAE, change what differs | UNVERIFIED (process; no TAE side-by-side this pass) | Ongoing TAE pass; many HUD changes landed | 0a8d966, d832fda, ff7a556 |
| 2 | Icon tile = black outline + very faint box (not brown) | VERIFIED (V15 shots: tiles have the faint box, no black rim (ruling: item 41 wins)) | Faint box exists (`H.TILE_FAINT`, transparency 0.87), but the black rim is set invisible (Transparency 1) by item 41. Item 41 is newer, so the black outline is gone. Owner must confirm | ff7a556; UfoHud.luau:70-85 |
| 3 | Left icons vertically centred | VERIFIED (V15_stand_speed: left column centred) | Grid centred in the R5 HUD rebuild | d832fda (UfoHud grid) |
| 4 | Egg, pet, wheel icons bigger | VERIFIED (V15 shots: egg/paw/wheel tiles = left tile size) | Right-column tiles set to the left tile size, plus wheel icon. Actual size not measured | d832fda; UfoHud.luau:294 |
| 5 | Remove UFO icon from HUD; UFO stand in hub | VERIFIED (no UFO HUD tile; UFOs stall circle opens the UFOs window (V15_stand_ufos)) | HUD UFO tile gone (leftover no-op tap at UfoHud.luau:201). Hub stall "UFOs" (Menu = UFOs) on the right, 2 left + 2 right | 21ac9cc, 19ebb0c, eb0ef38; UfoWorldBuilder.luau H.STALLS (~1832-1838) |
| 6 | Remove all claim popups (Quest Done etc.) | VERIFIED (no Quest-Done style toasts all session; NOTE Daily + 'Welcome back' windows still auto-open on join (V15_join_daily_popup) - owner to say if they count) | No "QUEST DONE" text left in code. Claims now give a small +reward pop; purchase cards kept | d832fda |
| 7 | Remove bottom hotbar (UNE) | VERIFIED (no hotbar in any V15 shot) | Hotbar removed. History: 0a8d966 (17:28) ADDED it, d832fda (20:33) REMOVED it. The brief's order was reversed. HEAD has no hotbar build, only comments | d832fda; UfoPlot.luau:11, 126 |
| 8 | Remove "Stop Training" button | VERIFIED (trained at ThrustStation: no Stop button; Space = exit, Thrust stopped rising (29.4 over 3 s) - V15_training_no_stop_button) | No button. Exit = jump, or trainer prompt again. X / ButtonB shortcut kept | 1b5c327; UfoTrain.luau:459 |
| 9 | Event bar only when active; straight; shake; gold moving outline; 2x tile gold + animated | VERIFIED (bar only while Toxic Fog live (V15_event_toxic_wide); shake/gold rim animation not judged) | Bar live-only (`bar.Visible` needs live event). Gold rim gradient spins. Shake and gold chip in place | d832fda; UfoHud.luau:1158, 1194-1251, 1463 |
| 10 | Meter segments transparent (TAE), not solid grey | VERIFIED (empty meter segments are glass (V15_meter_transparent)) | Empty segments are tinted glass (transparency gradient) | 1b5c327; UfoRun.luau:361-412 |
| 11 | Launch button animated | VERIFIED (R5 PT 2026-10-18: sampled MainButton 5 s on the pad: scale 0.965-1.04 every ~1.6 s, tiny hop rotation +-1 deg, UIGradient Offset sweeping, LaunchShine frame moving; PT5_launch_button_on_pad) | Idle pulse, white shine sweep, hop every 2.4 s | 1b5c327; UfoRun.luau:1580-1595 |
| 12 | "Caught!" instead of "You are too slow" | VERIFIED (R5 PT: no-input run, feed line 'Caught!' shown at the catch, 7.5 s after 'RUN! Hold W to fly home!'; no 'too slow' text anywhere in a UfoRun/UfoFeed/UfoAnnounce text log) | Caught reason always shows "Caught!" | 1b5c327; UfoRunServer.luau:22; UfoRun.luau:1468-1469 |
| 13 | Shop more appealing; every gamepass/dev product has an icon | VERIFIED (Bundles + Boosters cards, 21 icons none empty (V15_shop_*)) | TAE tabs, ray bursts, shine, ribbons. `U.productIcon` has a fallback chain for every product and pass. Per-key coverage not checked one by one | 205fdfc, 1c9da14; UfoShop.luau:52-62 |
| 14 | Spin wheel more interesting, plus its icon | VERIFIED (R5 PT: all 8 slice labels + % inside their slices, none cut off, no overlap with hub; PT5_wheel_labels) | Glow, rays, ticks, pointer flick, win burst. HUD wheel uses pack icon | d38bdf5, ff7a556; UfoHud.luau:294 |
| 15 | Free reward Buttercup Calf bigger and animated | VERIFIED (Buttercup Calf render in Free Reward window (V15_stand_free_rewards); motion not judged) | Slow turn, bob, head-nod hop in the window | d38bdf5; UfoFreeRewards.luau:62-84 |
| 16 | Fuse machine side tip card (OVH_24) | VERIFIED (Fuse window + side tip card (V15_stand_fuse_tip); '3 Pet Left' -> 'Pets' fixed) | Tip card "3 small ~ 1 big, OK!", once per account | d38bdf5; UfoFuse.luau:2-6, 163 |
| 17 | Plot name = Roblox profile (name + @user + headshot) | VERIFIED (headshot + Bla + @ezeefu4 over the plot (V15_egg_on_head)) | Round headshot (420), display name, @username on occupied plots only | 19ebb0c, a26be4f; UfoPlotServer.luau:301-362 |
| 18 | Growing Eggs panel overlap glitch | BROKEN (R5 PT: panel itself is clean (title, Grow All, row + bar, 'pen is full' line), BUT when the boost-offer tile (X2 CASH / X2 HATCH) is on screen the panel (y182-566) overlaps the Offers frame (y70-224) by 42 px: the tile's lower half and its Robux price chip sit on the panel header; PT5_growing_panel_overlaps_offer) | Commit says the Growing tab is flush. No line found by grep, so the fix needs a visual check | d832fda |
| 19 | Players spawn AT their plot | VERIFIED (reset profile + LoadCharacter -> inside own start pen (V15_spawn_in_pen) + selftest spawn row) | Spawn next to own pad / inside own start pen | 454b1fc, 19ebb0c |
| 20 | Remove all floor arrows except tutorial ones | BROKEN (goal guide FIXED b5870e9 (beam off, arrow parked after tutorial, V15_item20_no_floor_arrows); STILL BUILT: white chevrons on the Thrust/Flight trainer belts (UfoWorldBuilder, world seat)) | Static chevrons are gone (UfoWorldBuilder.luau:766-767, 1122). Still open: (a) the post-tutorial goal guide draws the moving white chevron Beam + red down-arrow (`tutStep` lobby branch at tut >= TUT_DONE returns the world target; `goalTick` UfoClient.luau:593, guide at 532-622). (b) white chevrons on the Thrust / Flight station belts (UfoWorldBuilder.luau:1093-1096) | 19ebb0c; UfoClient.luau:468, 532-622, 593; UfoWorldBuilder.luau:1093-1096 |
| 21 | Starting plots big; map compact | VERIFIED (big start pen seen (V15_pen_pets); R5 PT measured walks at 16 st/s with Pathfinding: plot1 -> Free Rewards 2.0 s, -> Speed 5.5 s, -> Thrust 4.0 s, -> Pad1 8.0 s, Pad1 -> Speed 2.6 s, Pad1 -> Thrust 4.0 s, plot1 -> UFOs/Fuse (far side) 25.6 s, Fuse -> Pad1 15.9 s; middle plot roughly half. See Playtest R5) | 5 big plots, start pen 48x64 growing to 96x128; hub 516 x 178. "Compact" is not measured | 19ebb0c, eb0ef38 |
| 22 | UFO stand + 2 left / 2 right stand layout | VERIFIED (6 circles at Speed -96 / Thrust -122 / Free -196 / UFOs 96 / Sell 122 / Fuse 196 (CollectionService read)) | Left: Speed -96, Thrust -122, FreeRewards -196. Right: UFOs 96, Sell 122, Fuse 196 | eb0ef38, 19ebb0c; UfoWorldBuilder.luau H.STALLS |
| 23 | Too bright in one area (ASSUMED: yellow sand/strip) | UNVERIFIED (area ASSUMED; not judged) | Softer sand; GoldRush brightness 1.8 / glare 1 after it blew out under the HUD tint. Which area the owner meant is ASSUMED | 19ebb0c, dacf6b8 |
| 24 | Better leaderboards; remove podium | VERIFIED (TAE stone boards seen, no podium (V15_item20 shot)) | TAE stone leaderboards with floating titles. No podium geometry in WorldBuilder. Dormant `UfoRunPodium.luau` code still exists (dances the #1 avatar on a `Podium` that is no longer built) | 19ebb0c; UfoRunPodium.luau:9-59 |
| 25 | Showcase creature centred, better model | VERIFIED (R5 PT: pony bbox centre x146.0 z13.0 == plinth centre x146.0 z13.0 (exact); viewed from 12 studs, centred on the step; PT5_showcase_front. Look under Toxic Fog only) | Centred by bounding box (StarhoofPony) | 19ebb0c; UfoWorldBuilder.luau:890 onward |
| 26 | Free Rewards chest: better model | VERIFIED (chest seen (V15_item20 shot)) | Chunky TAE treasure chest on lilac mat | 19ebb0c; UfoWorldBuilder.luau:1911-1921 |
| 27 | Events change skybox / weather / atmosphere; exact restore | VERIFIED (Toxic Fog live then 'event clear': client Lighting/Atmosphere/CC/Sky == server preset; console '[EventFx] restore exact: 0 diffs over 5 sections') | Snapshot of every touched Lighting/Sky/Atmosphere/ColorCorrection/Clouds property; diff-checked exact restore. Owner exception applied | f2e3de5, dacf6b8; UfoEventFx.luau:4-13, 336-362 |
| 28 | Egg on top of head = the egg they place | VERIFIED (carried egg parts/colours == placed egg (+nest); FIXED 8061d4e: tutorial gift / after-catch eggs were not carried, now re-carried (V15_item20 shot)) | Carried egg = next placed egg (+ Mystery shell) | 1b5c327 |
| 29 | Camera moves freely while chased | UNVERIFIED (R5 PT: could not test. MCP synthetic right-drag gives MouseButton2 InputBegan but MouseMovement Delta = 0 and a locked cursor, so the orbit code gets no input; Thumbstick2 key gave no change either. Code path read: UfoEscape.luau:148-200, 539-540. Needs a human RMB-drag) | Free orbit camera during chase | 1b5c327 |
| 30 | Monster stops player immediately on reach | VERIFIED (R5 PT: run 5 no input: guardian waits ~39 studs away, lunges THROUGH the UFO, Failed 0.4 s after it passes (focus snaps home at 22.6 s); no orbit/dwell; shield 0 on run 2+) | Instant catch the tick the path enters CatchRadius; 8-angle selftest | 21ac9cc; UfoGuardianServer.luau:214-236 |
| 31 | Hatching is an event | VERIFIED (Golden Pumpkin Drake: SECRET! reveal + confetti (V15_hatch_event); NOTE toast lines overlap the reveal title) | `UfoHatch` reveal ladder by rarity | 1b5c327, 3414fc5; UfoHatch.luau |
| 32 | Sounds never overlap; music louder; good volumes | VERIFIED (pool max 2 copies per id after tab spam (70 pooled); HubMusic playing, loaded, 0.7 x group 0.8) | Pooled one-shots, max 2 per key, <= 10 overall, priority cut; music 0.8 in the group table | 1b5c327; UfoUISound.luau:24-26, 39; UfoConfig.luau:912 |
| 33 | WAY more animals; more mystical creatures | UNVERIFIED (species count by code only) | +32 species (16 Legendary+ across zones). "WAY more" is subjective; 6-12 per zone now | fb04ecd |
| 34 | Everything alive (animations, 2D/3D effects) | UNVERIFIED (process) | `UfoAlive` covers awnings, mascots, windmills, balloons, fireflies, auras and more. Owner wants it ongoing | f2e3de5; UfoAlive.luau:3-33 |
| 35 | UFO models: smoother edges, nicer | VERIFIED (parked + flown UFO = UfoT1_* MeshParts, Look=UFO_Tier1_Mesh (V15_mesh_ufo_T1_pad)) | Six smooth tier meshes made and saved as `UfoAssets.UFO_Tier1..6_Mesh`, but NOT wired: no code references them (grep finds none). Current UFOs still use the procedural saucer | e3a5288, 449408f; UfoModelBuilder.luau:715, 804 |
| 36 | Keep improving; research what is enticing | UNVERIFIED (process) | Ongoing | - |
| 37 | Map animated: windmills spin, balloons bob, details | VERIFIED (windmill blades rotate ~39 deg/s (balloons not checked)) | Windmill blades spin (Spin), balloons bob / drift, floating islands bob, hub pines sway | d910844, 19ebb0c, f2e3de5; UfoAlive.luau:7-8 |
| 38 | Improve ALL map model designs | UNVERIFIED (no full model pass) | Props, stalls, rocks, trees, strip walls reworked. No pass found that covers every map model (no building pass found by grep). Needs a checker run and a Studio look | df37d01, 237b719, 19ebb0c |
| 39 | Wheel HUD icon = original Free Icon Pack 2nd Outline | VERIFIED (rainbow wheel tile seen; pack id per code (ASSUMED the exact pack art)) | HUD uses the "Wheel" key, which maps to pack id 78405795265452 (not the custom Wheel2) | ff7a556; UfoHud.luau:293-294; UfoConfig.luau:125 |
| 40 | UPD: icon only, hover tip, click opens update log | VERIFIED (UPD tip on hover + Update Log window (V15_update_log, V15_wheel_and_upd_tip_BEFOREFIX)) | Round news icon, "UPD" tip on hover, tap opens `UpdateLog` window | ff7a556; UfoHud.luau:766-790 |
| 41 | Icons must not stick out of frames; no black frame borders | VERIFIED (no black tile borders, icons inside plates (V15 shots)) | Rim Transparency 1. Icon sits inside the plate at 80% centred. The header comment at UfoHud.luau:65 still says "poking out" (stale) | ff7a556; UfoHud.luau:83-100 |
| 42 | Monster catches UFO instantly, no circling | VERIFIED (same as 30, R5 PT) | Same instant-catch change as 30 | 21ac9cc; UfoGuardianServer.luau:214 |
| 43 | Animals must move in pens | VERIFIED (2 Active animals walked 8-20 studs in 3 s; a Resting one (Active=false set client-side) wandered 1-7 studs/s) | Resting (Zzz) animals wander their pen at 0.55x speed | 97880f2 |
| 44 | Windmills rotate incorrectly | VERIFIED (6 Spin groups: rotation axis == tagged Axis == tower facing, 0.343 rad / 0.5 s (1 culled at 770 studs)) | Blades spin around the tagged Axis (world vector to pivot space) | d910844 |
| 45 | Index: claiming an individual animal does not work | VERIFIED (Index CLAIM chip on Wobblechick -> IndexMutClaimed.Normal.Wobblechick, chip gone (V15_index_claim_per_animal)) | CLAIM chip is its own button (the chip used to sink the click) | 97880f2; UfoIndex.luau:160-161 |
| 46 | Pet name tags overlap | VERIFIED (4 animals, projected tag rects: 0 overlaps, 1 shown; NOTE a tag gets huge when its animal walks right up to the camera) | Smaller tags, 15 Hz declutter (nearest first, hide overlaps, max 8 shown) | 97880f2 |
| 47 | Run seats: playtest, bug find, build, compare | UNVERIFIED (process) | Ongoing seat work | - |
| 48 | Event tags at top match the live event | VERIFIED (bar 'Toxic Fog!', tile 'Toxic', strip arch 'Toxic Fog! 5:57' all match) | Name and colour read from the live EventId (stale-name fix) | ff7a556; UfoHud.luau:1443-1446 |
| 49 | Models in menus fit perfectly (all menus) | VERIFIED (Thrust/Fuse/Free/Index/Shop renders fit; other menus not checked) | `U.frameModel` / `U.fitViewport` on every menu render. Thruster sizing not checked | c2d0d41, ff7a556; UfoUI.luau:402, 425 |
| 50 | Thrust values as one whole number | VERIFIED (HUD 'Thrust: 29' from 29.4; cards +2/+3/+4 Thrust/s) | `U.whole` (floor, suffixes, no decimals) on HUD Thrust and rebirth bar. Other Thrust displays not grep-checked | ff7a556, b3e8b19; UfoUI.luau:392-398; UfoHud.luau:1114; UfoRebirth.luau:71 |
| 51 | Icons centred in their areas | VERIFIED (V15 shots) | Icon 80% centred in plate (equal padding) | ff7a556; UfoHud.luau:97-100 |
| 52 | Every model good, no detached parts | VERIFIED (console '[Stands] engine check PASS 13 tiers (no detached parts)'; animal checker per e840806) | Connectivity checker: 0 detached parts in 25 models (was 92). Caveat: the new UFO tier meshes (item 35) are not wired | e840806; local/model_connectivity.luau:193 |
| 53 | Free egg placing anywhere on the plot floor (ghost, red on pens/stands/paths/off-plot, server refuses bad spots) | PARTLY VERIFIED (R6 Play, PC): E-key placement put an egg in the pen (pen counter 0/6 -> 1/6); 30 bad-spot PlaceEgg spam acts (9999, NaN, inf, -1e9, 150/150, -199/199, 1e308, (0,120), string) -> 8 kinds refused; (0,0) and (40,-40) plot-local ACCEPTED (pen 1 -> 3/6). Ghost mode (red/green) NOT seen: the PLACE EGG button did not open ghost mode via injected clicks. Rejoin persistence, hatch-at-spot, phone NOT tested | `UfoPlace.luau`; Act PlaceEgg(eggId?, x?, z?); C.PLACE TUNING 7.36 | 0a2883b, 7324573 |
| 54 | Growing-eggs menu shows each egg as its icon with black outline | UNVERIFIED (R6: Growing panel click did not open via injected input; no Studio shot of the panel) | UfoHUD / Growing panel | c294b14 |
| 55 | Bigger side tiles | UNVERIFIED (R6 PC shot V18_pc_1920x1080_play_eggs6: right-side tiles visible, bigger size not measured vs 114 px baseline) | C.HUD_FIT | c294b14 |
| 56 | Brightness: no area too bright (sand, gold, neon) | PARTLY (R6 PC shots: floor reads orange/red and not blown out, but Ruby Night event lighting was on, so not a clean look check; Lighting untouched) | UfoWorldBuilder H.tame; C.BRIGHT TUNING 7.34 | 7162542 |
| 57 | Animals restyled (bevelled voxel look, eyes) | OPEN (WIP: 6 hero animals rebuilt as Blender meshes; v4 flat-groove brick grid + FB_52 eyes not uploaded or wired; 84 species not started; Studio UNVERIFIED) | assets/animals/src/animal_kit.py; UfoModelBuilder A_MESH | 0a2883b..639a9f6 |

## Notes for the integrator
- **Item 2 vs 41 conflict:** item 41 (newer) removes the black rims. Item 2 asks for a black outline. Current code follows 41. Confirm with the owner.
- **Item 7 history:** the brief said 0a8d966 re-added the hotbar. Git timestamps show 0a8d966 (17:28) added it and d832fda (20:33) removed it. HEAD has no hotbar.
- **Item 20 is OPEN:** the post-tutorial goal guide (moving chevron Beam + red down-arrow) still draws floor arrows outside the tutorial. The station-belt chevrons are also still built. Decide whether these count as "floor arrows".
- **Item 35 is OPEN:** UFO tier meshes are saved but not wired, so no in-game UFO uses them yet.
- **Item 38 is OPEN (partial):** no pass covering every map model was found.

## Needs an in-Studio look to become VERIFIED
Visual items (look at screenshots or play): 3, 4, 9, 10, 11, 13, 14, 15, 16, 17, 18, 21, 22, 23, 24, 25, 26, 27, 28, 29, 31, 37, 39, 40, 41, 48, 49, 51.
Checkable by selftest or log instead: 8, 12, 30, 42, 43, 45, 32 (sound pool), 50 (whole numbers), 52 (connectivity checker), 27 (restore diff log "restore exact").
Statuses are UNVERIFIED now. The integrator sets VERIFIED or UNVERIFIED after its Studio pass.

**R5 playtest 2026-10-18 (PT seat): items 11, 12, 14, 21, 25, 30, 42 VERIFIED; 18 BROKEN (panel overlaps offer tile); 29 UNVERIFIED (tool cannot send a mouse delta). Report: `Playtest R5 2026-10-18.md`.**

## V15 pass 2026-10-18: open issues for other seats
- WORLD seat (UfoWorldBuilder): item 20 - remove the white chevrons on the Thrust / Flight trainer belts (DECISIONS: only tutorial arrows stay).
- HUD/run seat: the hatch reveal title ("SECRET!" / name) sits on top of the toast feed lines ("You hatched..." / "NEW! ... Index") - they overlap (V15_hatch_event).
- Pets seat: an animal tag grows huge when its animal walks right up to the camera (no max on-screen size).
- Owner question: the Daily window and the "Hey! Welcome back" offline window auto-open on join - are these "claim popups" (item 6)?
- Not checked this pass: Growing Eggs panel (18), chase free camera (29), launch-button motion (11), showcase (25), "Caught!" label text (12).

## V18 visual verdicts (2026-10-18, harness pass)
| Item | Shot | Verdict |
|---|---|---|
| 53 ghost (placement mode) | V18_ghost_placement_pc.jpg | VERIFIED mode; green UNVERIFIED |
| 54 growing icons + outlines | none | UNVERIFIED |
| 55 side tiles | V18_brightness_no_event_pc.jpg | VERIFIED PC; phone UNVERIFIED |
| hatch title | V18_hatch_title_pc.jpg | VERIFIED PC; phone UNVERIFIED |
| 18 Growing vs X2 offer | none | UNVERIFIED |
| index claims 2 cards | V18_index_claims_pc.jpg | UNVERIFIED (no owned animals) |
| carried egg | none | UNVERIFIED |
| brightness, no event | V18_brightness_no_event_pc.jpg | VERIFIED |
| phone sizes 390x844 / 844x390 | V18_test_device_menu.jpg only | UNVERIFIED (BROKEN harness path: no phone presets reached) |

## Playtest R7 2026-10-18 (PLAYTESTER seat, V21 shots, HEAD 4eb4b70, selftest PASS 520)
Audit: `audits/Playtest R7 2026-10-18.md`. Shots `Screenshots\V21_*.jpg`.
| item (R7 list) | R7 status | evidence |
|---|---|---|
| live player list top right | VERIFIED | V21_pc_hud_start, V21_pc_wheel (offers under it UNVERIFIED) |
| daily wheel countdown on icon | PARTLY (countdown NOT seen; icon shows "Spin (2)") | V21_pc_wheel |
| staggered tutorial reveal | UNVERIFIED | tutorial completed by harness, reveal not replayed |
| stall toppers with words | UNVERIFIED | not in any shot |
| meter caption | UNVERIFIED | not in any shot |
| event chip | VERIFIED | X2 HATCH / X2 CASH chip, V21_pc_hud_start, V21_pc_index |
| fused placement avoids eggs | UNVERIFIED | not seen |
| free egg placement ghost green/red | UNVERIFIED | not started |
| growing-eggs icons with outline | VERIFIED (outline and count badges; size not measured) | V21_pc_hud_start |
| bigger side tiles | UNVERIFIED (no baseline) | V21_pc_hud_start |
| hatch title | UNVERIFIED | client `hatch:` cmd not run |
| R5 item 18 (Growing panel vs X2 offer) | UNVERIFIED | panel not opened this pass |
| index claims on 2 cards | PARTLY (1 claim card confirmed) | V21_pc_index |
| carried egg size | UNVERIFIED | not seen |
| menus after UI Polish R1 | VERIFIED for Settings, Index, Free Reward (PC); Wheel and phone UNVERIFIED | V21_pc_settings, V21_pc_index, V21_pc_free_rewards |
Harness added (commit 4eb4b70): `UfoTest:Invoke("vis","tut")` and `("vis","pets")`.
Phone 390x844 / 844x390 and exact 1920x1080 shots: NOT taken (window not resized).

## Verify queue R8 (playtester 2026-10-18, a51cfdc)
| item | status | note |
|---|---|---|
| Gender label colours | UNVERIFIED | no shot with an animal in view; see Playtest R8 |
| Wheel daily countdown | UNVERIFIED | only "Spin (2)" seen (banked spins) |
| x2 HATCH chip vs world sign | UNVERIFIED | no HATCH chip live |
| Juice pops | UNVERIFIED | no claim triggered |
| Stall toppers, meter caption, fused placement, ghost, hatch title, carried egg | UNVERIFIED | not shot |
| R5 item 18 (Growing vs offer) | UNVERIFIED | not shot |
| Live player list | VERIFIED | V24_pc_hud_start |

## 2026-10-18 coordinator update
- 57 (animals like TAE): VERIFIED. All 90 species restyled (stud texture, bevel frames, muted tones, TAE shapes); the owner said "animals look good".
- 58 (unique walk per animal): VERIFIED. Motor6D rig with 9 archetypes plus per-species params (V40/V41 sheets); selftest 533; 11-animal pen still at 240 fps cap; no detached parts seen in frames.
- Custom player list removed / default leaderboard: VERIFIED (R6 session 14).
- Egg/Pets tiles match the other tiles: VERIFIED (V28_hud_tiles_after2).
- Cash packs created and wired: VERIFIED (Cash tab shows 4; prompt opens).
