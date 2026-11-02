---

title: Timeline

tags: [history, timeline]

date: 2026-10-11

---

# Timeline



Dates are UTC from the session logs. "Installed" means placed in Studio; most items were not play-tested when reported. Version numbers are explained in [Version numbering](../../14%20Studio%20Production/Workflows/Version%20numbering.md).



## Before 2026-10-04 (previous assistant)

- Game built up to update ~164 by an earlier assistant; handoff written 2026-10-03.

- Update 165: Duel/Campaign ("Injustice mode") pass. Story cutscene actors face each other, VFX Forge template library `VFXLibrary165`, `DuelVFX165`, `DuelAtmosphere165` night lighting.



## 2026-10-04

- Tool setup: graphify, Ponytail, Roblox Dev plugin, 9 roblox-claude-skills, Node.js, Rokit, Rojo, selene, StyLua, Roblox Studio MCP (fixed with absolute `npx` path), Blender MCP plus add-on.

- Connected to Studio; first Injustice mode pass verified in a live playtest (Spider-Man vs Superman bot).

- Lighting toned down after "characters are literally glowing". Owner's ui-resources textures uploaded through Studio's Import Queue.

- Hit feel (punch impacts, forward lunge), super move and clashes requested.

- Background workflow upgraded VFX of all ~150 arena heroes (Cues135A–O), each reviewed by a second agent.

- 51 projectiles rebuilt as Blender meshes (`build_batch1-3.py`) replacing part-built props in `ProjectileProps166` (Update 167).

- Duel: physical props for every projectile; Napalm Vomit remade as molten globs; 310 signature moves for 126 heroes.

- Campaign expanded to 8 battles per chapter with a LOADOUT switcher.

- Studio hazard found: stuck ChangeHistory recording makes `edit_script_lines` write stale copies later.



## 2026-10-06

- Graphify map of the RobloxGames folder built.

- Locomotion rework in Blender from the owner's reference video: walk, run, jump for ~140 heroes with per-hero quirks (Darkseid hands behind back, Naruto run, Vader walk, fliers fly).

- Fixes after feedback: seamless loops (limbs had jumped up to 97° per frame), blends 0.15–0.3 s, step timing from foot travel, torso bob damped, strafe and backpedal arm swing reduced, body faces diagonal travel.

- One-hand-forward flight fist fixed (was authored in world space and blended behind the back).

- Owner gets everything unlocked; matches wait until the map is loaded.

- Superboy-Prime added: Blender armor, walk plus Superman-style sprint flight, Reality Punch, Crisis Impact, Heat Vision, Cataclysm. Unlocked for owner.

- Studio at ~20 GB; 104 old backup folders moved to `ZZ_OldBackups_DeleteMe` for the owner to delete.



## 2026-10-07

- Prime fixes: heat vision beams now clear, red/black crack effects removed, craters clear in ~2 s.

- Gotham: ambient raised, fog thinned, lit skyscraper windows; later reverted to darker look with only streets lighter.

- Gotham street litter (Figma labels, Blender cans, chip bags, wrappers) and NYC sidewalk scaffolding.

- Shared hit/swing/cast VFX layer for every hero (`VFX181`, `VFXClient181`).

- Female R6 body (`FemaleBody181`), Supergirl skirt, Daredevil cowl, Doc Ock arms self-repair (`Cues135J`), weapon grip audit (Battle Beast mace flipped, Harley and Ichigo fixed).

- Gotham: full-detail loading, loading screen with preload, crane, gargoyles, Wayne Enterprises tower with office floor, bat-signal (~2,800 pieces).

- Superboy-Prime 14 s cinematic ultimate (Prime184) built from the owner's brief; subagent cinematography review 4.5/10 drove fixes.



## 2026-10-08

- Owner replaced the brief with a 45 s version: 9 beats, 14–18 moving shots, physical 3D fracture.

- Fracture rebuilt as 49 real 3D shards with cropped images; wind-up added to every strike; slower windy ending with map hidden. Plays through in Play mode (run 11, ~60 fps).

- "No real brands" rule found to be wrong and removed from memory.

- Work queue set: Prime, Metropolis, Hall of Justice lobby, four cutscenes.



## 2026-10-09

- Prime clarity pass: no pictures behind the glass, fewer rings and sparks, smooth crossfades (run 13).

- Gotham baked meshes: first attempt shifted every piece by half its height (floor rose, lighting looked off); owner demanded a full revert. Reverted, then redone correctly with 1,982 uploaded meshes; four buildings made closed brick.

- Metropolis: Crossroads completely re-laid out (Centennial Circle, Daily Planet, Galaxy Broadcasting, S.T.A.R. Labs, Kent Tower, etc.) by 7 parallel Blender builders; ~1,700 parts replace ~15,000. Old map at `UltimateBackups.CrossroadsCity_pre186`.

- Floating trees grounded, z-fighting ground layers separated, street signs, background city (1,070 pieces), 160 street-life props, 10 animated ad screens, Figma newspapers and litter.

- Hall of Justice lobby built in Blender (exterior arch, star fountain, rotunda, leaderboards, Hero Armory shop).

- Four 30 s ultimates (Aang, Aquaman, Ash, Atrocitus) built by helper teams; code installed.

- Studio's 3D importer hung on a blank white window; needed a restart.

- Owner's account got a Roblox ToS warning from texture text ("STARLABS.MET").



## 2026-10-10

- Moderation clean-up: risky text removed from ads and 333 litter pieces.

- Hall of Justice imported and wired as the lobby; 6 DC + 6 Marvel statues; RMB look; hologram Earth; statues centred on plinths.

- Textures stuck in "pending review" drew black; re-uploaded and swapped onto 1,656 Metropolis parts.

- New Figma ad screens (8 animated brand ads, 56 layers).

- Hall rebuilt with correct names, flicker-free floor, realistic materials; lighting dimmed.

- Every map pre-placed 6,000 studs apart (Metropolis centre, Egypt west, Gotham north, Safehouse north-west, Watchtower north-east).

- Gotham: 1,982 detail meshes re-uploaded and always full detail; lighting kept dark (re-applied continuously, also in Test Arena).

- Metropolis monorail installed; first import was ~7.6x too big, fixed with true sizes.

- Atrocitus cutscene crash at ~9 s fixed; `QAUlt188` harness plays all 23 ultimates without errors.

- Cutscene VFX rework (Cine189): Blender effect meshes for all 23 ultimates, installed in 5 groups.

- Bigger Hall of Justice: statues at 47 studs from centre, 2x statues, 85-stud dome.

- SKIP LOADING button; speedster speed trails (Reverse-Flash style); walk/run animation work in a second session.

- Obsidian vault (SmashBrain) set up.



## 2026-10-11 — quests (Codex)



- Installed [daily/weekly quests](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Daily%20and%20weekly%20quests.md): Figma-authored gold/charcoal drawer, left arrow slide, daily/weekly tabs, saved server-confirmed progress, Credits and Rare+ Mega Packs. Midnight UTC / Monday UTC rotations; completed unclaimed rewards auto-settle at reset. Verified pure rules, 10,000 Rare+ rolls, failed-save/duplicate-claim/reload transactions with mock profiles, desktop interaction and simulated portrait/landscape layout. No test grants to the owner, no save/publish; Studio left in Edit.



Related: [Owner feedback log](Owner%20feedback%20log.md), [Decisions](Decisions.md), [Open issues](Open%20issues.md), [History](INDEX.md)



## 2026-10-10 (late)

- Obsidian vault made mandatory for every task (CLAUDE.md updated).

- UI style guide with 5 owner screenshots; Required tools per job (Blender, Figma, Injustice references).

- All 65 owner screenshots and 7 Hall of Justice references copied into References/.

- Idle flicker for A-Train, The Flash, Reverse-Flash (see-through copies twitch in place, Cues135F IDLE189).

- Speedster running trail for Flash, A-Train, Sonic, Shadow (Cues135F dressSpeed189).

- SKIP LOADING button on the loading screen.

- Speedster afterimages switched to untinted see-through clones of the real character (realGhost189 in Cues135F).

- Idle flicker limited to The Flash. Fixed Flash floating upward: ghost clones now live under the local Camera (no physics/collision).

- Flash idle flicker rebuilt as a motion-blur smear (3 fading clones); clones have no joints, no root part, collisions off, humanoid state machine off, parented to the Camera.

- Flash float fix: ghost clones are now in collision group Ghost189 (collides with nothing), Locked, anchored, humanoid neutralised. Cause: clone Humanoids re-enable limb collisions every frame, shoving Flash up.

- Flash flicker clones: placed part-by-part at the character's root (were sitting low), tags/attributes stripped, and Presentation087 + CapePhysics089 now ignore SpeedGhost189 models (they were getting health bars). Verified in playtest: Flash height stays constant.

- Restored A-Train blue / Reverse-Flash red coloured running blur; Flash keeps real-model clones.

- Speedster blurs made less transparent; idle twitch restored for A-Train (blue) and Reverse-Flash (red).

- A-Train/Reverse-Flash blur had vanished: old ghost() refuses to run when FX135 tracks >1500 parts (F.Busy). Switched their running + idle blurs to realGhost189 with a colour tint (glowing silhouette of the real avatar), no budget gate.

- A-Train blur fix: speedster speed now measured from root travel per frame (A-Train runs are server-swept with zero velocity, so velocity-based checks saw him as idle).

- A-Train blue blur moved into Cues135G dressATrain (his own look script, which is known to run).

- Loco190 animation update installed (`Blender/Loco190/install190.luau`): new Walk + reference-replica Jog/Run clips in `BlenderClips178` for 56 standard heroes (Sprint/Rise/Apex/Fall/Land untouched). Speedsters Flash, Reverse-Flash, A-Train, Sonic, Shadow and all custom-arm heroes left alone (85). Backup: `ServerStorage.UltimateBackups.BlenderClips178_pre190`.

- Flash clones pushing players again: collision group Ghost189 had gone missing from the place (registered earlier but never saved), so clones fell back to colliding. Re-registered it and added `ServerScriptService.GhostGroup189`, which registers Ghost189 (collides with nothing) at every server start.

- Loco190b: new walk/run widened to 34 more regular heroes (Spider-Man, Captain America, Thor, Kratos, Nightwing, Deadpool, athletes, fighters...; `Blender/Loco190/install190b.luau`). Weapon heroes keep their old held-weapon arms (clips ArmWalk/ArmJog/ArmRun). Backup `UltimateBackups.BlenderClips178_pre190b`.

- Walk vs run fix: normal walking (16) was playing the Jog clip, which Loco190 made identical to Run. `LocomotionMotion178` now uses `gaitWeights190` for v190 heroes: Walk clip up to 17 studs/s, Run from 18-21 (sprint). Backup `LocomotionMotion178_pre190b`.

- Build 191: RMB specials removed. Q is every hero's special: a 2 s movement dash with no damage. Heroes whose special already moved them keep it (same VFX); everyone else gets a plain dash with avatar afterimages (`Dash191`, `Dash191Client`, SpiderCombat 191 block, `Combat.Hit` DashOnly191). Speedsters unchanged. Server-tested: dash 16 studs, 2 s cooldown, ability hits blocked during the window, M1s land, Spider-Man web zip on Q, Q off in lobby. See [Q dash](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Q%20dash.md).

- 191b: grapple heroes never dash; Spider-Man/Batman zip only to the white aim-assist circle, reach 50 (Config.ZipRange), 4 s cooldown. Server-tested: no circle = nothing, ledge at 30 zips, ledge at 80 refused.

- 191c: plain-dash effect removed (Dash191Client deleted). New Blender directional dash clips (Blender/Dash191, DashClips191, LocomotionMotion178 hook); hero keeps facing, clip picked by travel direction. Server-tested: F/B/L/R poses correct, 16 studs, facing unchanged.

- 191d: DashFX191 hero-themed dash effects for the 45 plain-dash heroes (thruster, lightning, sonic, lantern, magic, psychic, sand, cosmic, ground, human + extras). Checked visually on 10 stand-ins in a test run; lights toned down.

- Dexter Morgan: default Roblox head + face hidden (ServerScriptService.HideHead191) so only his face model shows.

- 191e: Q dash glides over 0.38 s with smooth easing (was a 0.2 s snap); dash animation plays slower (0.5 s). Fliers dashing in the air keep their flight animation (no dash pose). Bane, Ronaldo, Arman Tsarukyan, Ash, Cyclops, Darth Maul, Gordon Ramsay, Green Arrow, John Wick, LeBron, Michael Jackson, Michael Jordan, Oliver Aiku, SpongeBob, Sukuna, Vegeta moved to the plain directional dash (their old specials went sideways/backwards).

- 191e: DashFX191 now triggers from the dash itself (Dash191At/DashDir191 attributes), uses the owner's VFX Forge texture pack (fire/electric/smoke flipbooks, flare, spark streak), and Green Lantern's dash is rebuilt from his Blender cutscene meshes: neon ShockRing he bursts through, green Comet energy construct streaming behind him, construct shards, energy-strip particles, closing ring. Visually checked on stand-ins.



- 2026-10-10: Codex built Blender block-avatar redesign assets for Doomsday, Hulk and Beast Boy, with custom textures and R6 attachment rigs. Offline renders/FBX round-trip checked. NOT installed: Studio disconnected. Sources: Blender/AvatarReworkCodex.

- 191f: hover heroes (BlenderClips178 meta.fly+hover: Superman, Supergirl, Thor, Iron Man, Green Lantern, Homelander, Storm...) never take the dash pose, so they stay in their flight animation; owner reported Superman switching to the dash pose.



## 2026-10-10 — Owner correction: Roblox assets only for avatar rework

Owner explicitly rejected the Blender approach for Doomsday, Hulk, and Beast Boy. Use actual classic Roblox avatar bodies with found Roblox clothing and accessories. The earlier AvatarReworkCodex Blender package is superseded and must not be installed as the approved redesign. Catalog candidate IDs were gathered; appearance, asset loading, and fitting still require verification. Studio MCP currently reports no connected studios, so no live avatar modifications or tests have occurred.

- 191g: real fix for fliers: the 191f server check could not work (game scripts cannot read Script.Source at runtime). The hover check now lives in LocomotionMotion178's Dash191 sample hook on the client (hero data meta.fly+hover -> no dash pose). Tested: Superman/Thor get no pose, Batman does. Lesson: never read .Source from game code.

- Loco190 rework (install190.luau updated 16:42): new walk/run clips applied to all 90 v190 heroes with exact-key replacement (keeps weapon heroes' ArmWalk/ArmJog/ArmRun). Backup UltimateBackups.BlenderClips178_pre190c.

- Loco190 re-applied (install190.luau updated 17:54) to all 90 v190 heroes; backup BlenderClips178_pre190d.

- Build 191 map borders: every map has a Border191 folder (collidable ForceField energy wall 150 high with a scrolling VFX_energy_strip texture, neon ground line + glow strip, top line, corner pillars). Squares: Crossroads ±182, Egypt ±151, Gotham ±264, Safehouse ±150; Watchtower circle r210 (48 panels). Templates in ServerStorage.UniverseMaps also got it (Crossroads has no template). StarterPlayerScripts.Border191Client scrolls the texture, pulses edges and lights up a wall as you get near (refs: References/ref-border-*).

- Borders rebuilt after owner feedback ("isnt what i asked for, isnt even ground level, not animated"): floor height now measured along every edge (old version used one ray at the map centre, which hit a roof, so lines floated mid-air). Walls are invisible-collision parts carrying scrolling VFX_energy_strip + VFX_noise_tile textures, a 14-stud glowing band at the floor (VFX_trail_soft, pulsing), neon ground line + ForceField glow strip, top line, corner pillars; height 120. Border191Client animates textures and brightens a wall section as you approach. The old pale ForceField sheets (the "thingy in the middle") are gone.

- Borders v3 (owner: neon brick lines look weird far away, gap between edge and texture): removed all neon edge parts (top line, corner pillars, ForceField strip); ground line is now a textured energy strip on the floor (2.2 high), the glow band starts at the floor (no gap) with VFX_energy_strip; wall textures stay visible far away (transparency .78 far / .45 near). Owner preference: borders use textures, not neon bricks.

- 191 UI pass: hero cards rebuilt from Figma art (file "SmashUniverse Hero Cards 191": CardPanel_Tint, CardFrame_Gold, Icon_Heart, Icon_Fist; PNGs in Blender/UI191, uploaded via Studio 3D importer as textured quads: panel 72628377433732, frame 105140163370830, heart 112525199943094, fist 71370661712855). Panel tinted by rarity from CampaignCatalog162 (starter=Common blue, campaign ch1-2 Rare green, ch3-4 Epic purple, later Legendary gold; milestone unlockCount <=20 Epic, <=45 Legendary, more Mythic red). Hero 3D model in a Blender stance per fighting style (Blender/UI191/card_poses191.py, 12 stances, std heroes alternate/mirror). Heart = HP, fist = damage. Names capitalised and bigger; small menu text +2/+3 pt.

- HUD: health and ultimate fills masked to the gold rhombus slant (CombatStyle172 Slant191, slope 0.21); Q card raised level with X/C/V/G (SpiderClient). Backups: UniverseMenu_pre191b, CombatStyle172_pre191.

- Hero card previews fixed: card poser now solves every joint outward from the root keeping the game's solved offsets (accessory welds, weapon grips, capes, weld constraints), so heads/masks/hair/weapons stay attached; SurfaceAppearance colour maps copied to TextureID for viewports (Godzilla); body-only camera framing and occluder hiding (Darth Vader); brute stance changed to a flex (Hulk T-pose).

- Rarity tiers renamed: Common blue, Uncommon green, Rare purple, Legendary gold, Mythical red, Special white (Superboy-Prime only). Rarity key strip added under the hero search bar, each word in its colour.

- Card previews round 3: costume pieces that articulate with limbs (Motor6D PoseKey133) now take the limb's pose; heads hidden only for full head coverings (Ronaldo, Ghost Rider, Daredevil, Green Arrow; generic detection hid Kratos's head); Ghost Rider's skull snapped onto his head; models framed with headroom under the name so nothing is cropped at the top. Global readable text: StarterPlayerScripts.TextSize191 enforces min 16 px (tags) / 18 px (info) on every ScreenGui after UI scaling (Figma "Type Scale 191").

- Card previews: the 3D viewport now covers the whole card (no clipping edge under the name); the model is framed into the band between the name and the stats and refit whenever the card resizes (owner: heads/hair cropped at the top).

- TextSize191 no longer touches the combat ability cards (SpiderAbilities): owner asked to revert the X/C/V/G/Q card text to its original size.

- Borders: glow band + ground line rebuilt as 8-stud segments, each at the ground height measured under it (lowest of 3 rays) and sunk 0.6 into the floor, so they follow the street/curbs (owner: bigger stream not aligned with the ground edge). Textures carry a U0 offset so the scroll stays continuous; client animates only segments within 350 studs.

- Borders v4 (owner: add the border on the ceiling too, Rematch/PUBG storm look, more gradient, middle less apparent): walls are now colliders only; 10 stacked Veil layers per wall carry the energy/noise textures with a vertical gradient (Base transparency .62 at floor/top to .98 in the middle, brightening near the player); a flipped glow band + line runs along the top of every wall; an invisible collidable Ceiling caps each arena at floor+120. Border191Client rewritten for veils/bands.

- Borders v5 (owner: "it just isnt gradual, and there is no ceiling"): each wall's veil is now 24 thin layers on a smoothstep curve (transparency .55 at the floor and top, .98 in the middle) instead of 10 hard steps. A visible energy ceiling was added: a 10x10 grid of downward-facing CeilTile textures at floor+120, nearly invisible in the centre and stronger toward the walls (round for Watchtower). Border191Client drifts the ceiling texture within 400 studs. ZZBeamTest removed. UniverseMaps templates updated.

- Release192 (owner: release a smaller game, full roster only for the owner and chick291947 (CrazyMixedGamerYT removed later the same day)): new `SpiderCombat.Release192` list gates heroes (59), maps (Metropolis, Sunfall Village), modes (FFA only; 2v2, Zombies, CLASH hidden) and skins (10) on server and client. Released heroes are open to everyone without campaign unlocks. See [Public release](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Public%20release.md). Also fixed hero cards showing no 3D figure (a comment had swallowed `vp.ZIndex=6`) and Spider-Man's card (preview has no root part).

- Release192: Aquaman added to the public roster (owner), so the Hall of Justice statue is pickable. 60 public heroes.

- Faster joining: ReleaseMaps192 drops held-back arenas from the world at server start; LoadingScreen182 waits only for lobby + released arenas + menus + pickable previews (rest loads in the background). Studio test: in the lobby in about 6 s. CrazyMixedGamerYT removed from Release192 staff (owner).

- Borders replaced (owner: "remove the borders honestly, just replace it with an energy barrier"): every arena's Border191 now holds only the collider walls + ceiling, using Roblox's animated ForceField material in blue (70,170,255). Removed veils, bands, edge lines, top bands and ceiling tiles, and deleted Border191Client. Backups: UltimateBackups.Border191_pre192, Border191Client_pre192. Templates in ServerStorage.UniverseMaps updated.

- RMB look now works in matches too (CityShoulderCamera: rmbLook no longer needs LobbyUI171).

- Ability cards colour-coded (owner): X/C/V/G cards keep the exact HUD card shape (chamfered top, grey rim) with the body recoloured: blue = ranged, red = close up, green = hold & release. Figma frame "Ability Kinds 192 (1:1)"; art rendered by `Blender/UI192/cards192.py` and uploaded (card R/M/H 120528424639750 / 114537577352186 / 112802545855199, key 128051965220643 / 105747539661530 / 135525844077794). Per-hero letters in `SpiderCombat.AbilityKind192` (141 heroes, sorted from ability descriptions); applied by `CombatStyle172.Kind192` from SpiderClient. Owner rejected a first glow/rounded version ("has to be in the exact same style").

- Ability cards: owner approved the in-game look as it renders now (black card body, coloured top and bottom edge per kind: blue ranged, red close up, green hold). Keep it; don't brighten the body.

- Training dummy dressed (shirt, pants, face, hair) from the Civilian NPC template; first step toward a tutorial (owner).

- Shop revamp 192: Daily Shop (3 released skins per UTC day + Character Pack tile with coloured odds), pack opening with darken + CLICK TO OPEN + 5-frame realistic tip tear + card jump, Mythical anticipation. Heroes now unlocked from packs (Common free). Pack price 1,750; odds 61/28/8/3. Pack art rebuilt in Figma with real in-game hero renders (owner rejected vector silhouettes and AI art). Credit coin icon (C split by a lightning bolt) on the credits bar and price buttons. Preview framing uses body parts only (lightsabers no longer shrink heroes). Loading screen: skip after 3 s, 8 parallel preload lanes.

- Robux credit packs: GET CREDITS row (4 packs) + secure ProcessReceipt with receipt de-dup; Figma Robux icon. Developer products still to be created (Chrome extension was not connected).

- Developer products created (2,500/7,000/15,000/32,000 Credits for 99/249/499/999 R$) and wired into Shop192; Mythical reveal song id 122203213204144 set.

- Loading 192b: UI/lobby essentials guaranteed before SKIP appears; 10 parallel preload lanes. Studio join to lobby with everything loaded in about 15 s.

- Pack opening: star sparks removed; reveal music switched to licensed APM Ode to Joy (1836280076) because the owner upload was moderated.

- Atrocitus ultimate: fixed Ysmault set crash (select inside table.insert) so the portal now takes the fight to Ysmault.

- Admin PACK LUCK slider (1x-10x) for any player; luck-weighted pack rolls (10x ≈ 72% Mythical).

- Pack opening: rays removed for every rarity (owner: no star effect); revealed card now floats (bob, sway, tilt, breathing scale) with a shine sweep; Mythical music starts as the card jumps out. Verified a 10x-luck Mythical (Saitama) reveal runs; music not audible to me.



## 2026-10-11 — Roblox asset avatar rework installed

- Installed in Studio Edit, place 123183928199368. Native R6 limbs and torso remain visible; no Blender body replacement.

- `ServerScriptService.BlockAvatarsCodex` consumes sanitized `ServerStorage.BlockAvatarTemplatesCodex`. Scoped hooks in `Costume151` (Hulk/Doomsday) and `Wardrobe157` (BeastBoy). Original scripts backed up under `ServerStorage.UltimateBackups/*_preCodexR6_20261011`.

- Hulk: classic muscle shirt 8902152985, purple torn pants 8902153496, hair 102661184610880, classic Grr face 19398554.

- Doomsday: comic shirt 111657034, JLU pants 76099043657626, fitted bone clusters 107288785248645, classic face; retained small bone details/white crest from the existing costume. Rounded body shell removed from this route.

- Beast Boy: suit 17285136224/17285135927, hair 88880698003563, face accessory 77612913205411. Native body remains visible.

- Runtime tests passed for all three existing costume routes, repeated dressing/no duplicate clothes, visible native limbs, accessory welds/noncollision, Hulk scale round trip, hero switching, and Tiger/Gorilla/Hawk/Trex/Hare restoration.

- Visual fittings inspected in Studio. Review rigs stored in `ServerStorage.AvatarFitReviewCodex`; no review stage left in Workspace. Full combat/skin/menu preview review remains outstanding. No save or publish performed.

- Applied PATCH193/194 (Blender/UI192/_unapplied_reveal_music_patch): Mythical music starts at 0.06 s, fades in over 1.6 s, fades out when the card is dismissed; soft 'heaven' light (sky glow, light shafts, halo, rising motes) behind the Mythical card. Backup DailyShop192_pre193.

- Mythical music fade-in shortened to 0.65 s (owner).

- Mythical music now starts at 0:06 of the track (owner).

- Mythical music start set back to 0.06 s (owner: practically the very start).

- Mythical music start set to 0.94 s (owner: just before 0:01).

- Fix: reveal music TimePosition is now set after Play() (Play was resetting it to 0), and again once the sound loads.

- Reveal music start enforced with Sound.PlaybackRegion (0.94 s) so the engine itself skips the first second.

- Mythical music now starts 0.28 s before the card jumps out (scheduled during the anticipation shake).

- Reverted the 0.28 s early music start; music again starts as the card jumps out (owner).



- 2026-10-11: Added exactly 100 base HP to all characters: 129 HeroCatalog084 entries plus 12 original fallback heroes in UniverseRounds, and all 140 DuelCatalog158 entries. Fresh server checks verified catalog deltas. Existing percentage-preserving hero equip behavior retained. Backups: UltimateBackups/*_preHealthPlus100_20261011. No save/publish performed.

- Kahndaq rework started: brief/layout written, 7 Blender/Figma builder agents dispatched (Blender/Kahndaq195).

- 2026-10-11: Kahndaq first install in Studio: 17 FBX imported (703 meshes), placed by `Blender/Kahndaq195/import/` truth.json + k195_data.json, 1549 collision boxes, 129 props, old Sunfall content removed (backup ServerStorage.EgyptianVillage_pre195 and EgyptianVillageTemplate_pre195), spawns moved, Border191 moved to ±153.5, dunes rebuilt as Roblox smooth Terrain (dune meshes rendered as ribbons), Sand terrain colour 201,164,110, Sphinx mirrored east (sun is west), menu name KAHNDAQ (UniverseMenu_pre195 backup), animated flames (StarterPlayerScripts.KahndaqFire195).

- 2026-10-11: Owner feedback after first look: no faceted low-poly models (smooth sculpted only), Black Adam statue replaced by a sphinx, grittier/dirtier/sandier with little gold or colour, calmer ground texturing, animated fire, fix Z-fighting. Builders are revising; re-import pending.

- 2026-10-11: Kahndaq scaled 1.2x (owner: map a bit bigger); escape edge 186, Border191 ±184, terrain regenerated.

- 2026-10-11: Owner asked for a complete new Kahndaq map; Kahndaq195 builders stopped; Kahndaq196 brief/layout written and 9 builders started.

- 2026-10-11: K196 backdrop reviewed (6 -> fixed, 7.5) and accepted; dunes rebuilt in Studio as smooth Terrain from Blender/Kahndaq196/Backdrop/out/terrain_h.py (import/k196_dunes.json, ±1536, max slope 38.5°, no terrain inside |coord| 176).

- 2026-10-11: Owner sent 8 cutscene/VFX reference videos (Sukuna, Asta Evo, Rell Seas vs Blox Fruits gravity, cutscene tutorial, JJS VFX, Chromatic Opus, BZ1 Ultimate VFX Pack, Smile_Dev VFX Pack 3); copied to 01 Cutscenes/References/cutscene-vfx/videos; a study agent is extracting frames and writing 91 Shared References/Reference Collections/Cutscene and VFX references.md (playbook).

- 2026-10-11: Cutscene/VFX study done: 103 frames in 01 Cutscenes/References/cutscene-vfx/frames, playbook in References/Cutscene and VFX references.md.



## 2026-10-11 — autonomous arena AI (Codex)



- Installed [Arena AI](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Arena%20AI.md): five bots for a solo player, six total slots, player-arrival replacement, five personalities, bounded pathfinding, imperfect perception/reactions and native combat. Very rare Legendary/Mythical/Darkseid rolls. Integrated bot KOs/results and mid-round FFA entry without stat inheritance. Policy and synthetic brain tests passed; two Studio Play sessions verified bot fights/KOs/respawns, solo FFA, Metropolis and Kahndaq, and controlled 5→4→5 replacement/refill. Real multi-client arrivals remain unverified; bots do not initiate cinematic ultimates. Backed up originals. Studio left in Edit; no save/publish.

- 2026-10-11: Kahndaq196 installed in Studio (all groups except the sphinx, which is being re-sculpted after a 5/10 review): 15 FBX, 840 meshes in EgyptianVillage.Kahndaq196 (Ground, Buildings, Perimeter, Temple, Backdrop, GroundDetail, Props, Collision 2014 boxes), prop library ServerStorage.K196_PropLibrary, spawns (±150,5,150)/(±150,5,-118), flames animated (script renamed KahndaqFire196). Previous Kahndaq195 install and K195_PropLibrary deleted (owner request). Import data: Blender/Kahndaq196/import (truth.json, k196_data.json, k196_dunes.json).

- 2026-10-11: Owner review of Kahndaq196 in Studio: patchwork floor, missing wall/house faces (backface culling), no visible carpets/rags/coins/jewellery, no centrepiece yet. Fixes: K196_Ground_Floor sand tiles deleted and arena filled with Roblox Terrain sand (WriteVoxels h=0.9 gives a surface just under Y 3 because of the 4-stud voxel offset); all builders asked to fix flipped/single-sided faces with backface-culled previews; props asked for many more visible carpets, rags, coins, jewellery and clusters in the empty sand; rocks warmer; wood warmer.



## 2026-10-11 — arena AI movement/parry follow-up

- Owner reported passive movement. Updated [Arena AI](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Arena%20AI.md) to sprint patrols, immediately seek new fights, investigate audible fighting, move between M1s and take safe local detours. Fixed RootPart rotation canceling MoveTo, failed casts stopping motion and a slow decision schedule. Added fallible visible-windup parry taps through native combat. Eight movement tests, ten parry tests, and native 3/12 actual parry trials passed. Live hunting movement improved from 3/24 to 44/48 sampled observations after the navigation fix. Tests cleaned, backups retained, Edit mode; no save/publish.

- 2026-10-11: Kahndaq196 re-imported (16 FBX, 1119 meshes, 2054 collision boxes, 188 props, 20 animated flames, sphinx centrepiece in place). Root cause of the owner's "misaligned / floating / missing" reports found: the Roblox importer turns each mesh 180° in yaw around its own centre and the integrator never rotated it back; fixed by rotating all 1486 MeshParts 180° (attribute K196MeshYaw180). Arena floor is Terrain sand. ServerStorage.UniverseMaps.EgyptianVillage template replaced with the new map.

- 2026-10-11: Owner asked for more clutter: 209 extra clutter props (pots, baskets, sacks, crates, barrels, rope, jars, dry shrubs, statue bits) scattered by script into EgyptianVillage.Kahndaq196.ExtraClutter, hugging walls and kept out of spawns, plaza ring, processional, souk and south street; collision boxes added for the bigger ones. Extra ground litter (rugs, rags, coins, jewellery) needs the K196_GroundDetail library imported (Blender/Kahndaq196/import/gd) - pending owner OK to use the mouse. Template ServerStorage.UniverseMaps.EgyptianVillage must be re-cloned after.

- 2026-10-11: Ground litter added: K196_GroundDetail library imported to ServerStorage.K196_GDLib (43 meshes, 180-degree yaw applied) and 203 pieces scattered into EgyptianVillage.Kahndaq196.ExtraLitter (rugs/carpets 26, rags 46, copper pans/bowls/plates/ewers 28, clay bowls, shards, straw, dates, scrolls, coin piles/spills 21, jewellery 19, one coin chest). Template re-cloned.



- 2026-10-11: Added Figma-designed hold-TAB scoreboard, current-character head portraits, player/bot roster, vanquishes, server-authoritative assists and randomized Roblox-style bot usernames. Native assist, lifecycle, controlled replacement/refill and hold/release/typing tests passed. [Details](../../11%20UI%20and%20UX/SMASH%20Production/Menus%20and%20UI.md). Owner save/publish pending.



- 2026-10-11: Saved all seven owner thumbnail/icon references with art direction and six-character roster in [Thumbnail and icon references](../../91%20Shared%20References/Reference%20Collections/Thumbnail%20and%20icon%20references.md). Built-in image generation was rejected twice by the tool safety system; no final artwork was produced.



- 2026-10-11: Removed training dummies from Metropolis/Kahndaq and fixed Kahndaq bot spawning on Terrain. Queued FFA verified five live moving bots and no dummy. Backups created; owner save/publish pending.



- 2026-10-11: Fixed health/ultimate fill silhouettes and vertical gradients using existing Figma HUD vectors; added cancellable red damage trail. Seven transition and ten geometry cases passed, with live full/partial-charge/damage screenshots. [Details](../../11%20UI%20and%20UX/SMASH%20Production/Menus%20and%20UI.md). Save/publish pending.





- 2026-10-11 (197): Removed 30/10 Hz remote animation distance throttles, filtered remote gait velocity, and replaced bot root-CFrame turns with physical AlignOrientation steering. Reduced ability damage 10% across arena/duel pipelines while preserving basic punches, guns and bow. Seventeen native damage checks passed; 241-frame client sample averaged 16.67ms, 402 moving bot samples had zero large position steps. Backed up ten scripts; no save/publish. See [Movement](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Movement%20and%20speed%20tiers.md), [Arena AI](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Arena%20AI.md), [Duels](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Duels.md).





- 2026-10-11 (198): Added subtle red enemy damage flash and clearer tightening/fading hit marker on the existing crosshair, designed in Figma 46:98. Rapid hits reuse effects. Native three-hit test passed; heal/max-HP/immune negative checks passed; cleanup verified. Existing damage numbers preserved, old duplicate marker removed. Updated [VFX](../../03%20VFX/SMASH%20Production/VFX%20pipeline.md) and [Camera](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Camera%20and%20controls.md). No save/publish.

- 2026-10-11: Cutscene smoothing (Atrocitus, Aang, Ash): Choreography188 modules now filter the decoded animation (8-pass binomial smoothing on joints, 3 on roots and camera, never across cuts), bridge flip glitches and cap joint turns at 20°/frame (Ash 10°); one-frame snaps went from 87-153 per actor to 0. Backups *_pre197.

- 2026-10-11: Atrocitus Ysmault set: the "giant black wall" was the sky walls built at the set origin (CF(pos,look) bug) — fixed with CFrame.lookAt, so the sky now encloses the set and the battery lantern is visible; sky box set to black so no blue sky shows; brighter lighting (Brightness 2.2, warmer ambient, exposure +.35, redder sky gradient and atmosphere); new detail pass (_detail197: 46 horizon ridges + spires with lava seams, 30 mid spires, lava rivers, 60 extra rocks). Backup AtrocitusSet188_pre197.



- 2026-10-11: Owner clarified that the animation-polish instructions were for notes only. The mistaken animation199 implementation changed CityDirectionalAnimation and LocomotionMotion178; both were restored exactly from preAnimation199_20261011 backups and verified. Play stopped; no save/publish. Saved the full [animation workflow](../../02%20R6%20Animation/Production%20Guides/Animation%20quality%20workflow.md), [cinematic master prompt](../../01%20Cutscenes/Production%20Guides/Cinematic%20master%20prompt.md), and [video study](../../91%20Shared%20References/Reference%20Collections/Wydkendrixk%20cinematic%20reference.md). Source video and contact sheets preserved. This documentation work made no further Studio changes.



- 2026-10-11: Clarified creative flexibility inside the [cinematic master prompt](../../01%20Cutscenes/Production%20Guides/Cinematic%20master%20prompt.md): examples and timing are starting points, not mandatory structure. Documentation only.



- 2026-10-11: Wrote the detailed [Spider-Man cutscene production prompt](../../01%20Cutscenes/Production%20Guides/Spider-Man%20cutscene%20prompt.md) with subagent choreography/environment review. Includes a 32-second shot schedule, supported roof/balcony/court staging, visible net deployment, Figma texture manifest, Blender workflow, VFX sourcing and gameplay QA requirements. Documentation only; no Studio, Blender or Figma assets changed.



- 2026-10-11: Independent final review of the Spider-Man prompt corrected slingshot anchor geometry, distinguished tension from tangential motion, and required a guiding tether/coordinated slow motion or revised pacing for the long approach. Three subagent review roles contributed; documentation only.

- 2026-10-11: Spider-Man WEB OF MANHATTAN cutscene build started (Blender/Spider197, 3 builders; voice lines received).

- 2026-10-11: SpiderVoice197 gameplay voice-line script added (local-only, occasional); audio upload pending.

- 2026-10-11: Spider197 FX/sound/subtitles built locally in `Blender/Spider197/FX` (SpiderFX197 webs + deformable N1..N4 net + spider-sense + kick accents, SpiderSound197 with the 5-line dialogue table, SpiderSubtitle197 panel designed in Figma frames SP_Subtitle_Desktop/Mobile, Spider197_FX.fbx 5 meshes). Not installed or playtested; see [Spider-Man](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Spider-Man.md).

- 2026-10-11: All 10 Spider-Man audio files uploaded (ids in Blender/Spider197/AUDIO_IDS.md); SpiderVO_* attributes set so gameplay voice lines are live; cutscene ids written into FX/lua/SpiderSound197.lua.

- 2026-10-11: Spider197 set done (Blender/Spider197/Set: anchors v3, 9 Figma textures https://www.figma.com/design/YPkTmgcdUKGpU4LulVZ2XH, 3 FBX ~56.6k tris, SpiderSet197.lua at origin (46000,-38000,30000)). Waiting on the lead (choreography/camera/director).

- 2026-10-11: Spider197 modules installed in ReplicatedStorage.SpiderCombat (Director/Choreography/Data+4 parts/Set/FX/Sound/Subtitle 197); UltimateConfig101 SpiderMan entry replaced (32 s, damage 22.70) and UltimateClient101 maps SpiderMan to SpiderDirector197 (backups UltimateConfig101_pre197, UltimateClient101_pre197; old SpiderDirector132 untouched). QAUlt188 headless run: OK. Meshes (Set 3 FBX + FX 1 FBX) not imported yet (fallback parts used); independent reviewer running.

- 2026-10-11: Spider197 meshes imported (108 into ReplicatedStorage.SpiderCombat.Spider197Assets, SpiderSet197 MESH_YAW_FIX=math.pi for the importer's 180° yaw). Studio frame check via ServerStorage.QAHold197 (holds the director at a time for screenshots; _G.QAClean197() cleans up): set, net catch good; final perch pose still illegible -> lead re-staging.

- 2026-10-11: Spider197 final perch re-staged (front-on crouch on the capstone, hand on stone, head turns to the city 29.6-30.3, low 3/4 camera FOV 44); SpiderData197 reinstalled; QA OK. Remaining: live playtest as Spider-Man (voice/subtitles/damage at 22.70/hand-back), net not in the final frame, feet overhang capstone slightly.

- 2026-10-11: Owner: Spider197 too stiff/slow -> lead reworking for snap and more fighting; runtime smoothing reduced to 2 passes and rate limit raised to 45 deg/frame.

- 2026-10-11: Owner: Web Slam voice line fired on any heavy hit (FX 'Slam' is generic). SpiderVoice197 now needs my WebPull then my Slam within 3.2 s. Spider197 subtitles now plain white centred text (no backing/accent/speaker label) and a cinematic letterbox (black bars 11% top and bottom for the whole cutscene) in SpiderSubtitle197 (backup SpiderSubtitle197_pre198; Studio copy is the master, disk FX/lua copy is older).

- 2026-10-11: Spider197 fight rework installed (snap strikes 4-8 frames, roof flurry 5.2-10, balcony parry/flip 15.3-16.8, gantry exchange 19.25-19.7, slow-mo only 17.9-18.3 at 0.7x, 23 fast-cut shots; filters 2 passes / 45 deg per frame). QA OK. FX builder adding accents for the new hits and web B2b.

- 2026-10-11: SpiderFX197 rework for the faster fight: reads only C.Events (no embedded draft), draws every web id (B2/B2b/A2 retimed), adds per-hit accents (jabs, rib hook, spark-free parry flick) and scuffs on every feet contact. Local only.

- 2026-10-11: SpiderFX197 updated (all webs from C.Events, hit accents for jabs/rib/parry, contact scuffs) and installed; QA OK; Studio frame at 7.3 shows the web tether between the fighters. Next: live playtest by the owner.

- 2026-10-12: HeroVoice200 voice-line script added for 13 heroes (65 files received); upload pending.

- 2026-10-12: Hero voice lines transcribed and ability lines mapped to keys by content (12 Audio and Voice/SMASH Production/Hero voice lines.md); HeroVoice200 uses a per-hero key map.

- 2026-10-12: 65 hero voice files uploaded (ids read from Creator Dashboard API, stored in SpiderCombat attributes HeroVO_<HeroId>_<Kind>; Harley=HarleyQuinn, Captain=CaptainAmerica); HeroVoice200 live.

- 2026-10-12: Lobby diorama (UniverseLobby.Concourse.EgyptianVillageDiorama) caption changed to KAHNDAQ and a small sandstone sphinx miniature added. Full install audit: Spider197 modules/config/client mapping/assets, 70 voice ids, Kahndaq196 + reset template, menu name, fire script, cutscene smoothing, Atrocitus set all present.

- 2026-10-12: 75 more hero voice lines received (Punisher, Magneto, Iron Man, Hulk, Ghost Rider, Doctor Strange, Doc Ock, Cyclops, Black Panther, Ant-Man, Wonder Woman, Flash, Supergirl, Reverse-Flash, Martian Manhunter); transcribed and key-mapped (12 Audio and Voice/SMASH Production/Hero voice lines.md); queued for upload in Studio, uploaded and live (see next line).

- 2026-10-12: Batch-2 voice lines uploaded (75 ids from Creator Dashboard API) and set as HeroVO_<HeroId>_<Kind> (DocOck -> DoctorOctopus); HeroVoice200 SLOTS extended for 15 heroes (backup ServerStorage.HeroVoice200_pre201). Lobby checked after an accidental drag (undone): pivot (0,57.2,455).

- 2026-10-12: Owner: spawn voice lines play EVERY spawn. HeroVoice200 + SpiderVoice197 Spawn = chance 1, no cooldown, ignores the global gap (backups *_pre202).

- 2026-10-12: Skins fix: COLLECTION cards used to navigate('Shop') (now the daily shop) so equipping opened the shop and there was no way to unequip. Collection card click now equips, or unequips (Equip Default for that hero) if already equipped; label 'CLICK TO EQUIP' / 'EQUIPPED - CLICK TO UNEQUIP'. Daily shop owned tile shows UNEQUIP when equipped and unequips. Backups UniverseMenu_pre203, DailyShop192_pre203. Untested live.

- 2026-10-12: Spawn voice line faster: fixed 2.5 s delay replaced by ~0.15 s (waits for InMatch up to 3 s); spawn clips preloaded via ContentProvider at join. HeroVoice200 + SpiderVoice197 (backups *_pre204).

- 2026-10-12: Owner: M menu inaccessible during matches. UniverseMenu: M key and the 'M MENU' button ignored while InMatch; button hidden in matches (backup UniverseMenu_pre205).

- 2026-10-12: Owner: ONLY G abilities knock down. New ServerScriptService.KnockdownGuard206 cancels a KnockdownUntil set on a victim when the attacker (LastAttacker/LastAttackerBot) pressed X/C/V within 3.5 s and not G since; ultimates (CinematicUntil) untouched. Hero scripts unchanged (delete the guard to revert). Ability tables in Heroes/*.md that say 'knockdown' for X/C/V are now stale. Untested live.

- 2026-10-12: FallGuard207 (ServerScriptService): in-match players more than 45 studs below their map's ArenaCenter.Y are teleported to the nearest map spawn; lobby players below Y -30 go to the lobby spawn. Checked every 0.25 s.

- 2026-10-12: Firearm M1 spam fix: SpiderClient gun loop reset its shot timer on every click (spam = fake fast shots). The timer is now shared across clicks (gunNextAt207). Added hold-RMB aim for firearm heroes: FOV x0.72, mouse sensitivity x0.7 (backup SpiderClient_pre207). RMB still also triggers the hero's RMB ability on press.

- 2026-10-12: Automatic round cycle (owner): UniverseRounds loop now always runs Waiting 15 s (players press PLAY = Queued/ready) -> Voting 10 s (any player may vote; all votes count; released maps only: Metropolis, Kahndaq) -> Loading -> Round -> Results 7 s -> repeat. Nobody ready = straight to the next 15 s countdown. Test spawning removed (TestingModeEnabled false, TestSpawn action disabled, SPAWN NOW button hidden). Menu: queue button reads PLAY / READY · CANCEL / PLAY · JOIN; phase line "NEXT ROUND IN Xs / PRESS PLAY TO JOIN". New StarterPlayerScripts.MapVote208: vote panel slides up into the centre during Voting (Figma: SmashUniverse-Hero-Cards-191 node 49:106), two cards with landmark miniatures (Daily Planet, Sphinx), live vote bars, timer. Backups UniverseRounds_pre208, UniverseMenu_pre208. Untested live.

- 2026-10-12: Kill marker: HitFeedback198 now shows a large red X (glow, punch-in scale 1.9->1 with Back easing, spreads out, fades by 0.75 s) at screen centre when the local player's RoundKOs rises (backup HitFeedback198_pre209). Untested live.

- 2026-10-12: Voice lines batch 3 live: Wolverine, Venom, Thor, Thanos, Sentry (+ Void activation line on G as Ability3), Scarlet Witch; 31 ids set as HeroVO_<Hero>_<Kind>; HeroVoice200 SLOTS + LINES.Ability3 (backup HeroVoice200_pre210).

- 2026-10-12: Roblox moderation removed Wolverine spawn audio 77772937061274 ("More kids I have to put down..."); attribute HeroVO_Wolverine_Spawn cleared, Wolverine has no spawn line until a new recording.

- 2026-10-12: New Wolverine spawn line "More rookies I have to put down." uploaded (116564554227324) and set as HeroVO_Wolverine_Spawn.

- 2026-10-12: Round cycle fix: first countdown after server start is 30 s, then 15 s; if nobody is ready when the countdown ends, no vote is shown and the countdown restarts (vote overlay was looping with nobody ready). New on-screen READY button (MapVote208, bottom centre, lobby only): READY UP / READY ✓ with countdown and status line; toggles Queued.

- 2026-10-12: Play flow rework (owner): menu PLAY page removed (navigate('Play') -> Roster, PLAY hex hidden in menu). Lobby hex-bar PLAY now readies up (Waiting) or joins the match in progress (Voting/Loading/Round count as in progress); status line above the hex bar shows NEW ROUND STARTING IN Xs / MATCH IN PROGRESS. Vote overlay only for players ready before the vote opened. MapVote208 rebuilt (v212) with the game's Figma chrome from Theme089 (WindowArt panel, gold PanelArt cards, Badge timer, Bevel buttons) after owner said the first version didn't match; the earlier Figma frame 49:106 is superseded. Backups UniverseMenu_pre211, MapVote208_pre212.

- 2026-10-12: PunchSlow213 (ServerScriptService): any M1 punch pose (Punch1-3 or <Hero>135M<n>) applies the shared slow: walk speed x0.5 for 0.45 s after each swing (SlowMultiplier/SlowedUntil, read by CityCharacterController). Delete the script to revert. Untested live.

- 2026-10-12: BUG FIX: 106 voice ids (batches 2-3 + Wolverine) were stored as numbers but the voice scripts only played string ids, so those lines never played. All HeroVO_/SpiderVO_ attributes normalised to "rbxassetid://N".

- 2026-10-12: Voice lines now heard by nearby players: ReplicatedStorage.SpiderCombat.VoiceLines214 (client module) + RemoteEvent Voice214 + ServerScriptService.VoiceRelay214 (validates the id belongs to the sender's hero, 2.5 s rate limit, 120-stud range). Others' lines play 3D on the speaker (InverseTapered 12-110 studs), one at a time with a 2.2 s gap and never over your own line. Own lines show a white subtitle "Hero: line" bottom-right (above the Dash card). Text table from transcripts (Bane spawn corrected to "El Luchador Bane is here!"). HeroVoice200/SpiderVoice197 now call VoiceLines214.Own (backups *_pre214).

- 2026-10-12: Punch slow stronger: walk speed x0.35 during each M1 swing, ending 0.06 s after the swing (PunchSlow213).

- 2026-10-12: CooldownScale214: every new Cooldown<Name> (and Dash191Ready) is stretched to 1.2x its remaining time (Green Arrow's CooldownArrow133 bow M1 excluded).

- 2026-10-12: KnockdownGuard206 v214: knockdowns only from G (attacker's last ability G within 7 s) or ultimates; M1 finisher knockdowns removed; stuns from X/C/V cancelled (G, ultimates and short <=0.6 s M1 hit-stun kept). Heroes whose G does not use CooldownAerial (e.g. Sebastian Cataclysm116) would lose their G knockdown; check in playtest. Backup KnockdownGuard206_pre214.

- 2026-10-12: Spider-Man G reworked into TORNADO SLINGSHOT (owner). Blender-authored R6 clip (Blender/SpiderG215/spider_g215.py, Anim178 rig, Bezier keys, 60 fps, previews in out/): coil -> hop + 630 deg spin -> tornado kick contact 0.42 -> land -> twin web shot 0.76 -> yank 0.95 -> twisting super punch 1.32 -> recover (1.9 s). Studio: SpiderCombat.SpiderG215Clip + SpiderG215Motion (installed at the end of RosterMotion, CombatPose "SpiderTornadoSling"); ServerScriptService.SpiderAerial rewritten (kick 14 knocks back/up, target reeled back by web, super punch 30 + knockdown + launch; whiff = kick only); StarterPlayerScripts.SpiderG215FX draws dust-ring tornado gusts, stretched WebTip web lines, WebSplat, punch shockwave rings, white hit flash, impact frame + camera shake (Spider197Assets Blender meshes). Label renamed in menu/HUD/CopyCatalog. Duel mode keeps its own G. Backups SpiderAerial_pre215, RosterMotion_pre215. Untested live.

- 2026-10-12: Overhead health bars redesigned (Presentation087): 124x34 plate in Theme089 style: Oswald display name, ink panel with gold edge, gradient fill that shifts green -> gold -> red with health, 25% ticks, cream damage chip that drains after 0.25 s. Backup Presentation087_pre216.

- 2026-10-12: Ragdoll216 (ServerScriptService): R6 characters ragdoll on death (BreakJointsOnDeath off; Motor6Ds -> limited BallSocketConstraints; body knocked away from LastAttacker). Characters with attribute NoRagdoll are skipped. Untested live.

- 2026-10-12: Owner sandbox: ServerScriptService.OwnerSandbox216 builds (on first use) workspace.OwnerSandbox216 at (0,400,24000): 420x420 flat baseplate, 20-stud grid (gold centre lines), invisible walls, "OWNER SANDBOX" sign, GUARD DUMMY (always blocking via Combat.Action Block) and OPEN DUMMY (never blocks); 1000 HP, full heal after 3 s without damage, respawn 3 s after death; no ProximityPrompts. Owner panel tab OWNER SANDBOX (StarterPlayerScripts.AdminSandboxUI216, mounted from AdminClient134): TELEPORT TO SANDBOX / BACK TO LOBBY + searchable hero list + BECOME <HERO> (server: Admin134 actions Sandbox216 / SandboxHero216 behind A.IsOwner; hero applied with the round costume via new AdminNPC155.Dress; cooldowns reset, full health). Dying in the sandbox respawns you there as the same hero. Backups Admin134_pre216, AdminNPC155_pre216, AdminClient134_pre216. Untested live.

- 2026-10-12: Health plates no longer on lobby statues/NPCs: Presentation087 shows them only for real players and combat bots (ArenaBot, AdminHeroAI155, SandboxDummy216, zombies with MatchId091), never inside UniverseLobby or on *Display083 models.

- 2026-10-12: Own overhead health plate hidden by player identity too (plr~=LocalPlayer), not just the current Character reference (Presentation087).

- 2026-10-12: Owner sandbox now uses regular game rules: entering sets TestPlaying + InMatch (lobby HUD off, combat/abilities/camera lock on, like the old TestSpawn); leaving clears them. UniverseRounds arena escape check skips OwnerSandbox216 players. Combat input is still disabled while the owner panel is open (AdminPanelOpen134).

- 2026-10-12: Statue health bars were Roblox's built-in Humanoid overhead (name + bar). StarterPlayer Name/HealthDisplayDistance 0 and new ServerScriptService.NoDefaultOverhead217 sets DisplayDistanceType None / HealthDisplayType AlwaysOff on every Humanoid. Hall of Justice lighting brighter (owner: too dark): LobbyLighting188 preset Ambient 142,136,124 / Outdoor 178,172,160 / Exposure +0.35 / Brightness 2.8 / EnvDiffuse 1 (was 88,90,100 / 125,128,138 / -0.2 / 1.7); UniverseLobby.NaturalFill217 = 12 shadowless warm PointLights (range 60, brightness 1.1) at Y 62 over the hall. Backup LobbyLighting188_pre217.

- 2026-10-12: Voice subtitles moved to bottom centre (between the health HUD and the ability cards), centred, 20 px from the bottom (VoiceLines214).

- 2026-10-12: Voice subtitles moved to bottom-right, just left of the Q dash card (anchor 1,1 at -140,-20, right-aligned).

- 2026-10-12: Spider G knockback reduced (owner: too far): punch launch 88/22 for 0.2 s -> 44/14 for 0.14 s; kick push 38/16 -> 26/13 (SpiderAerial).

- 2026-10-12: Owner: tornado kick knockback was fine (restored 38/16); super punch launch cut to 24 out / 9 up for 0.14 s, then the target's velocity is damped to 35% so it does not slide/fly far.

- 2026-10-12: Spider-Man V (Web Slam) and C (Web Tornado) reworked like the G (owner). Blender clips (Blender/SpiderVC218/spider_vc218.py): SpiderWebSlam216 1.25 s (web shot, yank, back-arch overhead lift, crunching slam 0.78) and SpiderWebTornado216 1.6 s (coil, 1440 deg spin arms out, web burst 1.30). Installed via SpiderCombat.SpiderVC218Clips + SpiderG215Motion. Server: ServerScriptService.SpiderVC218Server; SpiderCombat pull()/tornado() hand off after their own checks (backup SpiderCombat_pre218). V: target yanked in and up, lifted overhead, slammed into the ground 4.6 studs in front (30 dmg, small bounce, no knockdown). C: enemies within 13 studs dragged into a swirl and hit every 0.15 s (3 dmg x ~8), then a web burst (10 dmg) throws them out. Client FX StarterPlayerScripts.SpiderVC218FX (web line + splat, ground shockwave rings + ImpactMark, rotating radial web strands + dust-ring column, tick web flashes, burst rings, impact frame/shake). SpiderVoice197 listens for the new cues (WebSlam/WebTornado lines). Untested live.

- 2026-10-12: Overhead plates (bar + name) now only show while the local player is InMatch; in the lobby nothing shows on statues or players (Presentation087 re-evaluates on InMatch change).

- 2026-10-12: Wonder Woman equipment remade in Blender (Blender/WonderWoman219/ww219.py, previews in out/): domed silver shield with gold rim, two inlaid rings, 8 studs and raised star; God-Killer style sword (ridged fullered blade, swept gold crossguard, wrapped leather grip, pommel); rounded silver bracelets with gold bands and front star. Imported (FBX, 7 MeshParts) into ServerStorage.WW219Assets at true size (attribute Centre219 = bbox centre vs attach origin). Wardrobe133C uses them via ww219() helper (CFrame * Angles(0,pi,0) for the importer yaw), keeping the part names AmazonShield133 / AmazonSword133 / AmazonCrossguard133 / AmazonBracelet133 (+ AmazonShieldGold219, AmazonGrip219, AmazonBraceletGold219); falls back to the old blocks if the assets are missing. Checked on an edit-mode test rig. Backup Wardrobe133C_pre219.

- 2026-10-12: New UI "Inked Steel" (owner handoff zip; canvas https://claude.ai/code/artifact/56a45b98-6199-42ca-8a41-25441822f2a8, already in 11 UI and UX/SMASH UI/handoff). Phase 1 = combat HUD. Textures generated from the canvas spec (Blender/UI220/hud220.py: ability cards R/M/H/N with ink frame, cut corners, type-colour fade, halftone, hard shadow; key tabs ready/cooldown; slanted meter frames (0.21 slope = fill raster); metal/gold plates; kill-feed row; hex portrait; KO starburst), uploaded as decals UI220_* via the Creator Dashboard (owner OK), image ids resolved with InsertService and kept in CombatStyle172.IMG220. CombatStyle172 overrides (block "220: INKED STEEL", backup CombatStyle172_pre220): Ability (100x118 cards in one centred row X C V G, gold divider, Q; raised key tab with gold ring when ready; clock-sweep cooldown overlay + big seconds; no icons), Kind192 (type colour = card art), Health (bottom-left: hex portrait with live head render, name + HP, slanted green-over-red meter, hint line), Ultimate (gold slanted meter + Bangers "[T] ULTIMATE READY!" state), Controls (right-side key list removed). UltimateClient101 now places the ult bar via UltimatePlacement220 (backup UltimateClient101_pre220). New StarterPlayerScripts.InkedHUD220: round timer metal plate + YOUR KOs gold plate (top centre), kill feed rows (top right, 3 rows, 7 s), KO! starburst with victim name on your knockouts. Verified with an edit-mode preview. Next phases: hex nav medallions + panel skin, Shop, Heroes, Loading.

- 2026-10-12: Owner: HUD vitals looked nothing like the Claude Design canvas. Rebuilt to the canvas's exact CSS values: hex portrait 104x116 with the blue bevel (new decal UI220_hex_blue), name Oswald 28 / HP 22 with grey '/ max' (RichText), health = 330x30 parallelogram (fixed 16 px slant, clip-path) rendered natively row-by-row: gold rim #F5C542>#8E6A12, core #0B0C10, red trail #FF8A7E>#B81C12, green #9BFFB2>#3DD467>#1A8B3A + halftone dots on its lower half; ultimate = 150x20 gold-rimmed parallelogram with #FFF1C2>#F5C542>#C48A12 fill and Bangers '[T] ULTIMATE READY!'; all HUD text uses a 2-2.5 px ink UIStroke. Rule: build every UI element from the canvas HTML values, never approximate.

- 2026-10-12: Inked Steel phase 2a: hex nav medallions rendered pixel-exact from the canvas HTML/SVG with headless Chrome (Blender/UI220/nav: 76x84 ink hex, white>tab colour ring, steel face, stroked icon in tab colour), uploaded as UI220_med_*; Theme089.Assets swapped (Play/Roster/Inventory/Shop/Stats/Settings), HexButton label Oswald 17 with 2 px ink stroke, selected/hover = 6 px lift + gold label (backup Theme089_pre220). Countdown above the nav now sits on the canvas metal slant plate (UI220_plate_count) with "NEW ROUND IN <gold>13s</gold>" (MapVote208). Method from now on: render canvas HTML snippets to transparent PNGs with headless Chrome (exact), screens not on the canvas are designed in Figma in the Inked Steel style first (owner 2026-10-12).

- 2026-10-12: Spider-Man Web Slam (V) remade (owner): Blender clip SpiderWebSlam216 now = twin web shot from both hands (0.16), crouched yank, FRONT FLIP (360 deg) with the right leg snapping out into a kick as he comes over (contact 0.68). Server reels the target in an accelerating arc straight into the kick point (3.1 studs ahead), 30 dmg, short knock-back (no knockdown). FX: web line from each hand + splat, vertical kick shockwave, hit flash, impact frame + shake. Checked: RosterMotion samples all three new Spider clips fine in Studio (owner's 'animations gone' was likely the unpublished live game).

- 2026-10-12: Inked Steel pass 223 (owner feedback). Soft bottom-right shadows everywhere (owner rejected the hard shadow): nav medallions re-rendered with headless Chrome drop-shadow(4px 5px 5px rgba(0,0,0,.8)) (nav/medsoft_*), ability cards + key tabs (cards221.py soft()), top timer/KO plates, kill-feed row, KO burst and blue portrait hex (soft223.py); uploaded as decals UI223_* and wired in (Theme089.Assets + art box (1,16,1,-8) at x-2; CombatStyle IMG220; InkedHUD220 offsets). Health and ultimate bars get a native soft shadow (shadow223, 4 stacked ink layers). Ability cards 120x140 on a 134 px step, bar raised to 52 px off the bottom, name text 20, key 19, seconds 48. Fixed the dark box under the cards (UIStroke of the hidden READY label stayed visible). Health area x1.25 (SpiderClient healthScale, box x175; ult UIScale in UltimatePlacement220). Old top banner (UniverseMenu MatchTop) now only shows while spectating; M MENU button removed (M key still works). Spider-Man G card reads TORNADO SLINGSHOT. Backups: Theme089_pre223, CombatStyle172_pre223, InkedHUD220_pre223, SpiderClient_pre223, UniverseMenu_pre223 (disabled clones). Verified in an edit-mode preview.

- 2026-10-12: Inked Steel Shop (224) and Loading screen (225) built from the canvas with exact measured values (headless-Chrome measurement + renders of the canvas CSS, decals UI224_* / UI225_*). Shop: skin cards, Character Pack card, GET CREDITS row; purchase/equip/pack/Robux logic unchanged. Loading: key art + featured Superman + tip card + title + slanted progress bar + SKIP, all text native (no text in textures). Verified with edit-mode previews. See [Daily shop](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Daily%20shop%20and%20character%20packs.md), [Loading screen](../../11%20UI%20and%20UX/SMASH%20Production/Loading%20screen.md).

- 2026-10-13: Fix pass 226 (owner: old UI back, text oversized/overlapping, statue health bars). (1) ReplicatedStorage.SpiderCombat had 331 duplicated module names (724 children), incl. old CombatStyle172/Theme089 and an old RosterMotion without the Spider-Man clips; WaitForChild picked randomly, so live showed old UI and lost Spider anims. Kept the first (edited, newest) copy of each; extras moved to ServerStorage.SpiderCombatDupes223 (and *_staleDup223). (2) Oversized text = TextSize191 (raises text below 16/18 px after UIScale) + UniverseMenu 191 bump (+2/+3). Inked Steel canvas UIs carry attribute ExactType224 and both scripts skip them (shop root, loading gui, ability cards, health box, ult bar, InkedHUD220). Shop text boxes/coin/tag/R$ widths now measured with TextService (Oswald Bold). (3) Presentation087 plates start hidden and never show on anchored models or Statue-tagged models. Backups *_pre226.

- 2026-10-13: MapVote208: the "NEW ROUND IN Xs" countdown hides while the menu window is open (player attribute HeroMenuOpen), so it never covers the nav (owner). Backup MapVote208_pre227.

- 2026-10-13: Owner admin panel text was blown up by TextSize191 (it divides its 16/18 px minimum by the UIScale). AdminClient134 gui tagged ExactType224; TextSize191 now never raises text more than 25% over its designed size anywhere. Backup AdminClient134_pre228 (TextSize191_pre226 still holds the original).

- 2026-10-13: Loading screen: full-screen black Blackout229 frame behind the art (outside the CanvasGroup) so the game never shows around it; it fades out together with the loading screen (owner).

- 2026-10-13: Green Lantern 230 assets built in Blender (constructs with aura shells, 5 move clips); Studio push pending (Studio unresponsive at 11 GB). Shop pack idle tilt + bob written (ShopPage224.lua), push pending.

- 2026-10-13: Green Lantern 230 installed in Studio (Blender constructs + aura shells, 5 new clips) and shop pack idle tilt/bob pushed to DailyShop192. Studio MCP plugin needed its Connect button pressed after the restart; local file server 8194 restarted.

- 2026-10-13: Ability bar raised to 78 px off the bottom and moved 70 px left; card name text 23, status 15 (owner). CombatStyle220.lua 231.

- 2026-10-13: Owner sandbox: M opens the menu and picking a hero switches in place via OwnerSandbox216.SetHero (UniverseMenu M key + hero-select guard skip when OwnerSandbox216; UniverseRounds selectHero routes sandbox players to the sandbox). Backups UniverseMenu_pre232, ServerStorage.UniverseRounds_pre232.

- 2026-10-13: M1 reach about 1 stud shorter for every hero: CombatAssist088.MeleeTargets padding reach+1.8 -> reach+0.8 (owner: M1s must be slightly closer). Backup ServerStorage.CombatAssist088_pre233. Note: Config.PunchRange is unused; real reaches are the MeleeTargets(c, reach) arguments.

- 2026-10-13: Superman 234: Blender move effects (frost cone/ice, vapour cone, shock rings, clap dome, re-entry sheath, crater) + 9 new clips installed; heat vision untouched. Not yet playtested.

- 2026-10-13: Superman Freeze Breath 235 (owner): new frost cone and ground spikes removed, old breath particle VFX back; the ice crust on frozen targets stays and now grows from the soles of their feet and follows them for the 3 s slow before shattering.

- 2026-10-13: Deathstroke 236: Blender sniper rifle + shot FX (flash, ring, tracer, casing, sparks, scope glint) and 14 new clips (DS236*) installed; Guns135 pistol poses renamed. Not yet playtested.

- 2026-10-13: Flash G 237: orbit onslaught (circle + punches, uppercut, front-flip kick into the ground) with 4 new Blender clips. Not yet playtested.

- 2026-10-13: Batman 238 V (claw reel into flying knee) and G (double kick, grapple punch, vault + sticky bombs) with Blender claw/bombs/blast and 8 clips; Flash flip kick made readable (0.8 s). Not yet playtested.

- 2026-10-13: Liveliness pass (lively.py) applied to all new clips (Lantern, Superman, Deathstroke, Flash, Batman); Batman V/G slowed with animation principles; Flash flip now server-driven body spin; Flash Blender lightning code added (FBX import pending).

- 2026-10-13: Flash lightning imported: 12 MeshParts in ServerStorage.FL239Assets (Bolt1-3, Ring; Offset239); bolt239 keeps each piece's yaw-fixed rotation. Verified in an edit preview.

- 2026-10-13: PunchSlow213 TAIL .06 -> .25 s: the walk-speed slow after an M1 swing lasts a bit longer (owner).

- 2026-10-13: Batman V 241 (owner): claw flies slower (55 studs/s, visible cast) on a thicker two-tone cable that starts slack and pulls taut over .55 s; on a catch Batman crouches, then the line pulls HIM through an arc onto the pinned enemy into a double-foot dropkick (clip BM241Dropkick .8, contact .56), .08 s hit-stop, 20 dmg + launch + .6 s stun (no knockdown). Backup ServerStorage.SpiderCombat_pre241.

- 2026-10-13: Deathstroke X 242 (owner): spinning katana twirl replaces the 3-cut combo: Blender katana (curved blade, hamon edge, orange tsuba, wrapped grip; DS236Assets.Katana) welded to the right hand + Blender SlashArc crescent (DS236Assets.SlashArc) spinning with him; clip DS242Twirl 1.15 s (anticipation counter-turn, 3 accelerating spins, overhead finisher at .9); 6 x 3 dmg all round (radius 6.5, .25 s stun) + 9 forward finisher with push = 27 (same as before). Backup ServerStorage.SpiderCombat_pre242.

- 2026-10-13: Hold-RMB aim sensitivity for gun heroes 0.7x -> 0.5x (SpiderClient 243). Deathstroke scope stays 0.32x.

- 2026-10-13: Batman/Flash "not changed" reports traced to stale live servers (code verified in Studio). Owner told to Publish + Shut Down All Servers or test in Studio Play.

- 2026-10-13: Batman G 244 (owner: too slow/stiff, wants "boom boom bam flip attach bombs boom"): fast punchy beats ~2.3 s total (kick .3, roundhouse .36, knock-away .25, yank .32 + reel .22, punch .3, vault .5 with .38 travel, land .35, bombs .35) with 50-60 ms hit-stops (hs()) on each impact; clips re-cut snappier with big extremes and 2-3 frame anticipation; lively.apply now takes stiff/exaggerate (Batman: stiff 1.8, exaggerate 1.18). BusyUntil G 3.0. Backup ServerStorage.SpiderCombat_pre244.

- 2026-10-13: Deathstroke sniper 245 (owner: guns not held properly): Blender rifle, muzzle marker and scope glint now weld to the Right Arm (grip in the fist, barrel along the arm: arm*CFrame(0,-1.05,-.08)*Angles(pi/2,0,0)*CFrame(0,.2,-.45)) instead of a fixed torso spot, so the rifle follows the aim and every clip. Casings eject from the hand-held receiver. Backup ServerStorage.SpiderCombat_pre245.

- 2026-10-13: Flash G 246 (owner: dislikes single front flip kick): after the uppercut Flash does 3 rapid front-flip kicks (.3 s each, server spins the root 360 deg, clip Flash246FlipKick), a lightning bolt trail follows his right foot every frame (bolt239), each kick lands with a Blender KickBurst (Blender/Flash237/fl246.py -> ServerStorage.FL239Assets.KickBurst), a 50 ms hit-stop, and knocks the victim lower; third kick drives them into the ground slam. Damage 4+4+5+3 (was 16 slam). Backup ServerStorage.Flash_pre246.

- 2026-10-13: Aquaman VFX 247 (owner: improve Aquaman VFX with Blender): Blender kit Blender/Aquaman247/aq247.py -> ReplicatedStorage.SpiderCombat.Aquaman247Assets (31 meshes, Offset247): shark (body with teeth/gills/fins, hinged jaw, wagging tail) for C Call of the Deep; suckered tentacle segments + curled tip for G Leviathan Breach (plus the cutscene Aquaman188_Whirlpool mesh spinning in the pool); dolphins for the dive/breach; faceted hard-water shards for V shatter; curling water walls for the V raise, shark wake, breach and G slam rim; splash crowns on dive, breach, arrive, splashdown, shark in/out, lashes and slam. Cues135K helpers aq()/crown()/wall(); every effect falls back to the old primitive build if the asset folder is missing. Backup ServerStorage.Cues135K_pre247. Not playtested yet.

- 2026-10-13: Character Pack odds 248 (owner: Common missing, most pulls should be Common): Shop192.Odds Common 50 / Uncommon 25 / Rare 14 / Legendary 8 / Mythical 3 (100k-roll check matches). Common pull = duplicate refund 150 (UniverseRounds). Shop odds bar now 5 labels at 13 pt (Common light blue). Backups ServerStorage.*_pre248.

- 2026-10-14: Delivered four DC cinematic writing prompts (Flash, Superman, Green Lantern, Batman), four supplied videos and30images in a portable ZIP/text package. [Reference note](../../91%20Shared%20References/Reference%20Collections/DC%20cinematic%20prompt%20package.md). No Studio/gameplay changes or playtests.

- 2026-10-14: Cooldowns 250 (owner: all ability cooldowns +15%): CooldownScale214 SCALE 1.2 -> 1.38 (20% then +15%). Backup ServerStorage.CooldownScale214_pre250.

- 2026-10-14: Aquaman VFX 249 (owner: improve Call of the Deep + Leviathan Breach with Blender): Blender/Aquaman247/aq249.py builds AQ249 Vortex (spiral whirlpool), Collar (splash skirt), RingWave (curling ring crest), Burst (eruption dome + jets), Wake (spiral water streamer). Cues135K grow249(): C = vortex at the call, burst/ring/collar on breach and dive-back, wake behind the shark, burst on the bitten; G = Blender vortex (188 whirlpool fallback), collar + ring at each tentacle, inward ring per lash, eruption + two tsunami rings + collar on slam. Patch installed (Blender/Aquaman247/patch249.lua, backup Cues135K_pre249); FBX AQ249_All.fbx NOT yet imported (owner was using Studio) - effects stay off until imported.

- 2026-10-14: Added [VFX and cinematic research library](../../91%20Shared%20References/Reference%20Collections/VFX%20and%20cinematic%20research%20library.md): three supplied clips plus eight public YouTube videos downloaded, eleven timestamped visual studies, source/hash records, and primary Roblox documentation. TikTok collection remained blocked by unusable logged-out results; Save4k automation failed, so downloads used yt-dlp. Research only; no game edits.

- 2026-10-14: Flash ultimate v250 "Around the World" (owner picked Flash from the DC cinematic package): 30 s, damage moved to the decisive strike at 23.2. Two headless-Blender helpers authored the 900-frame body/camera data (Blender/Flash250/anim) and the sets/Earth/FX meshes (Blender/Flash250/env -> out/FL250_*.fbx). New modules FlashDirector250/Choreography250/Stage250/FX250 + Flash250Data installed; UltimateConfig101 + UltimateClient101 switched (backups *_pre250). QAUlt188 headless run: "Flash (FlashDirector250, 30s): OK". FL250 FBX imports still pending (PC was locked), so sets currently use fallback ground/the old Earth texture.

- 2026-10-14: Imported AQ249_All.fbx (Aquaman C/G VFX now live, 12 meshes) and FL250 City/Desert/Ocean/Earth/FX into SpiderCombat.Flash250Assets (64/12/7/6/20 meshes; Wake groups + RouteHead filed under FX; untextured roles coloured by role on the stored templates). Edit-mode preview (Blender/Flash250/preview250.lua) checked city, desert, ocean + echoes, Earth + route, impact and final pose; fixes: brighter blue-hour ambient, ocean water opaque blue, horizon band hidden, lightning scaled to its length, thicker route ribbon/head. QAUlt188 clean run OK.



- 2026-10-14: Expanded [VFX and animation research](../../91%20Shared%20References/Reference%20Collections/VFX%20and%20animation%20deep%20dive%20index.md): 10,984-word VFX guide and 11,397-word animation guide, twenty additional public YouTube downloads and 320 timestamped study frames, with source/version review of VFXForge. Working alternative downloader used with explicit owner approval. TikTok playback/download remained limited; no game or animation changes.



- 2026-10-14: Completed the requested extended [VFX reference hunt](../../91%20Shared%20References/Reference%20Collections/VFX%20visual%20reference%20hunt.md): 21 minutes 7 seconds active discovery/review, three parallel research lanes, 28 additional MP4s, 448 reviewed sample frames and nine creator GIF studies. Creator provenance, technical limitations, five unavailable downloads and unreviewed TikTok leads retained. No live game or animation changes.



## Quality research expansion — 2026-10-15 UTC



- Completed [Quality Expansion](../../90%20Research%20Archive/Campaigns/Quality%20Expansion/INDEX.md): 100 visual studies (103,200 substantive words; minimum 925), 141 roster dossiers, 7 curricula/retrieval guides, and 558 unique cited external URLs. Four research lanes were used, including root. Media audit checked 609 files and 483 recorded hashes without failures. Local indexes, source catalog and validation records were added; previous notes were backed up before integration. Research only: no live gameplay/animation changes or plugin installations.

## Arena fighter research archive — 2026-10-14

- Expanded [Deep Archive](../../90%20Research%20Archive/Campaigns/Deep%20Archive/INDEX.md) with animation, VFX, modeling, map-building, UI and battlegrounds research plus tutorial/reference downloads. Three parallel research helpers supported root curation and visual review. Final counts and validation are recorded in the archive index.
- Owner clarified that SMASH is an arena/battlegrounds fighter with movesets, comparable in genre to Jujutsu Shenanigans, and selected written research plus tutorial/reference videos. A mistaken 13.625 GB raw asset collection and its records were moved outside the vault without deletion; they are not counted toward the roughly 30 GB target.
- Seven official plugin release files downloaded and one existing Moon Animator cache package archived; Rigify inventoried. No plugin executed/installed, no purchase, no live game or animation edits. Archimedes/current F3X downloads still require authenticated Store access; legacy F3X files are explicitly labeled.


## 2026-10-14 — Authenticated TikTok research

Login resolved search access. Cataloged 48 discovery links; saved four verified reference MP4s with TikTok’s native Download video menu. Inspected six frames per local clip and sampled two other clips in the browser. Two download attempts returned empty files and are excluded. Standalone playback remains inconsistent; search-overlay playback worked. Added [field notes](../../90%20Research%20Archive/Campaigns/Deep%20Archive/Studies/TikTok%20VFX%20and%20combat%20animation%20field%20notes.md). No game changes.


## 2026-10-15 — Four-hour research expansion underway

First active session: 42.62 minutes. Added 21 downloaded references/tutorials, 10 sampled visual studies, 8034 words across five substantive studies/prompts, and candidate video coverage for all 141 existing roster names. Refined 26 weak or identity-sensitive searches. Finished showcases and strong previews are a priority. The four-hour task is still in progress with a thread heartbeat; no live game changes. [Research and progress](../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/INDEX.md).


## 2026-10-15 — Intensive research session 2

Added 5 reference videos, 8 newly sampled references plus 2 deeper follow-ups, 164 distinct frame timestamps and 8,103 words across five new studies/prompts. Four character-presence checks and an official Stormtrooper source lead were added. New media decoded cleanly; 408 research links validated. Session: 35.05 active minutes; cumulative 77.67 of 240. No live game changes. [Research and progress](../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/INDEX.md).


## 2026-10-15 — Intensive research session 3

Added 7 videos (6 YouTube, 1 native TikTok), studied 176 timestamp samples across 8 references including one reused archive video, and wrote 8,023 words across six notes/prompts. Topics: arena gameplay/UI, cinematic promotion, energy effects, Thor identity, map modeling and approved UI polish. Seven new media decoded cleanly; 464 local research links passed. Active session 27.57 minutes; cumulative 105.24/240. No live game changes. [Research and progress](../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/INDEX.md).


## 2026-10-15 — Intensive research session 4

Added five videos and reused two owner-provided clips; inspected 208 timestamped stills. Wrote 8,805 words in six studies/prompts on Maul weapon performance, Sentry/Void, Cyborg machinery, Sebastian whale/water, Thragg/identity discipline, Flash/Lantern camera/constructs, and constrained animation. Seven files passed integrity/full video decode; 530 expansion links and eight hero links passed. Active session 27.55 minutes; cumulative 132.79/240. No live game changes. [Research and progress](../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/INDEX.md).


## 2026-10-15 — Intensive research session 5

Added five finished/practice showcase videos and inspected 144 timestamped stills. Wrote 9,013 words across five reference studies and a non-mesh VFX production prompt: portal structure, compact sword arcs, weapon weight/twelve principles, explosion contraction/release and directional slash hierarchy. Five files passed SHA256/size/full video decode; 577 expansion links and 153 new evidence paths passed. Active session 29.75 minutes; cumulative 162.54/240. No live game changes. [Research and progress](../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/INDEX.md).


## 2026-10-15 — Intensive research session 6

Added six videos and inspected 192 timestamped stills. Wrote 9,871 words across six reference studies and one production prompt: inventory feedback, spatial UI, model callouts, night-city readability, CHARGE mechanical contact, and Optimus protective acting. Six new files passed SHA256/size/full video decode; 643 local links and 204 evidence paths passed. Active session 28.16 minutes; cumulative 190.70/240. Research only, no live game changes. [Research and progress](../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/INDEX.md).


## 2026-10-15 — Intensive research session 7

Added five videos and inspected 240 images at 239 distinct timestamps across six sources, including first review of the existing Naruto clip. Wrote 9,895 words across six reference studies and one production prompt covering battleground gameplay, domain transitions, Magneto, Storm, Stormtrooper, Naruto, animation cues and cleanup. Five new files passed SHA256/size/full video decode; 704 local links and 255 evidence paths passed. Active session 32.48 minutes; cumulative 223.18/240. Research only; no live changes. [Research and progress](../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/INDEX.md).


## 2026-10-15 — Four-hour research pass completed

Completed 240.28 active minutes across eight non-overlapping recorded sessions. Expansion contains 54 videos, 49 sampled expansion videos plus 3 reused references, 1,229+80 timestamp samples, 35 studies and 9 prompts totaling 64,351 words. Final block added 96 samples and 2,607 words. Corrected 13 stale roster statuses and reconciled existing scene evidence. No live game changes, raw asset packs, continuous/audio viewing or runtime tests. [Completion report](../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/FINAL%20REPORT.md).

<!-- knowledge:graph-expansion -->
## 2026-10-15 — Connected knowledge expansion

Added 12 topic hubs and 26 focused production concepts, a paired 141-character navigator, evidence/experiment formats and an editable Canvas. Connected the existing 100 reference studies to relevant disciplines and added missing hero-to-dossier routes. Saved 13 graph color groups and preserved the owner’s two screenshots. Existing files/settings were backed up outside the vault. No new footage viewing, media downloads or live game edits in this organizational pass. [Validation and totals](../../14%20Studio%20Production/Knowledge/Expansion%20audit.md).
<!-- /knowledge:graph-expansion -->

<!-- knowledge:graph-relationships -->
## 2026-10-15 — Specific research relationships

Owner observed that the expanded graph still looked similar. Replaced the previous generic connection blocks on 100 reference cards with specific concept links, added eight written comparison studies plus their index, and connected source studies directly to peers and concepts. Original source observations remain unchanged; no additional footage review or live game changes. The owner’s screenshot verifies the rendered colored graph after Obsidian was restarted normally. [Comparative research](../../14%20Studio%20Production/Knowledge/Comparisons/INDEX.md).
<!-- /knowledge:graph-relationships -->
- 2026-10-16: Dash 252 (owner: all dashes the same distance as Green Lantern's): ServerScriptService.SpiderCombat Combat.Action wrapper caps the horizontal travel of every non-grapple "move" special at Dash191.Distance (16 studs) during the move window; moves keep their own animation/VFX. Speedsters and grapple heroes unchanged. Backup ServerStorage.SpiderCombat_pre252.
- 2026-10-16: Flash v250 pending changes installed: echo clones disabled, run uses Flash's in-game sprint (BlenderClips178), continents re-cut desert/jungle/snow/ocean (FlashStage250 jungle/snow sets fall back to plain ground until FL250_Jungle/Snow FBX are imported). Backups *_pre252.
- 2026-10-16: New Green Lantern ultimate v251 "Will of the Corps" started from the DC package brief (owner: original, not built off Flash v250): Blender/Lantern251 CONTRACT + animation/camera helper + platform/battery/Mogo/constructs helper; game modules LanternChoreography251/LanternStage251 drafted.
- 2026-10-16: Green Lantern v251 "Will of the Corps" installed and live (UltimateConfig101.Heroes.GreenLantern, client → LanternDirector251). The edit-mode preview pass fixed the platform lighting, Mogo size/placement (2048 MeshPart cap) and camera clipping through the cannon. QAUlt188 OK. [Green Lantern](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Green%20Lantern.md).
- 2026-10-16: Imported for GL v253 / Flash v254: L253_Constructs (133 meshes, 12 construct groups) + L253_FX (11) into SpiderCombat.Lantern253Assets; FL254_Sky (35, cloud texture rbxassetid://93835050594754) + FL254_FX (21) into Flash250Assets.Sky/FX254; FL250_Jungle (20) + FL250_Snow (9) into Flash250Assets (v250 jungle/snow sets now real). Game modules drafted in Blender/Lantern253/game; animation data still being authored.

<!-- development:full-library-completed -->
## 2026-10-15 — Full development library and specialist team

Completed 364 production studies across 20 disciplines (78,400 substantive prose words), 20 reviewed and revised specialist profiles plus two oversight roles, and three new visual studies (3,863 body words). Saved seven official still images and one official trailer; inspected 19 distinct timestamps, with continuous/audio review unperformed. Recovered work after the reported PC shutdown. Added 420 notes in this pass and connected them to the existing vault. Prepared 22 Claude Code definition files; runtime invocation unverified. No live game changes. [Completion report](../../14%20Studio%20Production/Knowledge/Development/Expansion%20report.md).
<!-- /development:full-library-completed -->
- 2026-10-16: Green Lantern v253 installed and live (owner review of v251: more constructs, Mogo attacks, battery finale, giant titan). Preview pass fixes: arena camera hides small map props between lens and fighters (lamp posts), titan switched from ForceField to translucent Neon + edge lines (ForceField vanished at x12), thinner beam halos. QAUlt188 "GreenLantern (LanternDirector253, 34s): OK". [Green Lantern](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Green%20Lantern.md).
- 2026-10-16: Flash v254 modules (FlashChoreography254/Stage254/FX254/Director254 + Flash254Data) installed in SpiderCombat for preview, NOT yet switched live (waiting on the animator's body-clipping fix). Preview verified: barrage 1, Earth zoom -> cloud dive -> city run match, barrage 2, full-speed final punch, final pose; city lighting brightened. GL v253 revision B in progress (dragon replaces titan, Corps ending smoothed, new VFX layer L253_VFX). Spider-Man v255 and Superman v256 helpers running (contracts Blender/Spider255, Blender/Superman256).
- 2026-10-16: Flash v254 switched LIVE after the animator's separation pass (significant body overlaps 86 -> 1). QAUlt188 "Flash (FlashDirector254, 32s): OK". [The Flash](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/The%20Flash.md).
- 2026-10-16: Spider-Man v255 set helper: built Blender/Spider255/out/SP255_City.fbx + manifest (golden-hour Manhattan canyon, 89 objects, 159.5k tris, contract hero pieces: SP255_GlassFace x=18 z -40..10 y 0..200, rooftop deck y=90 with SP255_WaterTank at (-52,90,70), billboard panel (40,110,60), spire tips (+-24,170,-120)). Headless only; not imported into Studio. [Spider-Man](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Spider-Man.md).
- 2026-10-16: GL v253 revision B live: construct dragon replaces the titan (L253_Dragon imported, 48 meshes; scaled x2 after preview), Corps ending re-animated with smooth flights (teleport scan clean), VFX pack L253_VFX (40 meshes) wired in (owner "improve vfx"). QAUlt188 OK.
- 2026-10-16: Spider-Man v255 meshes imported: SP255_City (89 meshes, 10 textures) + SP255_FX (31) into SpiderCombat.Spider255Assets. Batman v257 started (contract Blender/Batman257, 40 s, Batmobile finisher at 30.5).
- 2026-10-16: Batman v257 meshes built (BM257_Gotham 176 objects/249k tris, BM257_Batmobile 13, BM257_FX 22); Studio import pending (user was typing). Spider-Man v255 game modules drafted (Blender/Spider255/game).
- 2026-10-16: Spider-Man v255 (40 s rework) installed and switched live; QAUlt188 "SpiderMan (SpiderDirector255, 40s): OK". Visual preview NOT done (Studio screen capture timing out / Windows text-input panel in front). Superman v256 + Batman v257 animation data delivered; Superman sets built; imports pending Studio focus.
- 2026-10-16: Superman v256 + Batman v257 game modules and data installed in SpiderCombat (not live; configs unchanged). QAUlt188 runs OK for both on fallback sets. Batman animator cleanup pass done (slides fixed, most snaps smoothed). Blocked: Studio imports of SM256_Metro/Sky/Orbit/FX and BM257_Gotham/Batmobile/FX (Windows text-input panel in front of Studio).
- 2026-10-16: Imported SM256_Metro/Sky/Orbit/FX and BM257_Gotham/Batmobile/FX. Previewed Spider-Man v255, Superman v256, Batman v257 shot by shot (fixes: Superman orbit uses the Flash Earth globe, orbit/Metropolis/Gotham lighting, Batman cape colour). Found the client V132 priority table overriding directors: now V132.SpiderMan=SpiderDirector255, V132.Batman=BatmanDirector257, V132.Superman=SupermanDirector256. Config retime override block for SpiderMan 40/33.4, Superman 40/32.4, Batman 40/30.5. All five new cutscenes live; QAUlt188 OK for GL 34 s, Flash 32 s, Spider/Superman/Batman 40 s.
- 2026-10-16: Started Ant-Man v258 (contract Blender/AntMan258: per-frame scale on the caster, arena -> micro -> atomic -> quantum dive, rapid size combos, 20x giant finale, damage 31.0) and Deathstroke v259 (contract Blender/Deathstroke259: harbor, sniper -> rappel -> twin katanas -> gun-kata -> staff -> grenades -> execution, damage 33.0). Ant-Man game modules drafted (AntDirector258 rescales the double every frame).
- 2026-10-16: Imported Ant-Man v258 meshes (AM258_Micro 29, Atomic 43, Quantum 37, FX 32 -> SpiderCombat.AntMan258Assets) and Deathstroke v259 meshes (DS259_Harbor 298, Props 33, FX 23 -> SpiderCombat.Deathstroke259Assets). Waiting on both animation helpers.
- 2026-10-16: Deathstroke v259 installed and switched live (V132.Deathstroke -> DeathDirector259, retime 40/33). QAUlt188 OK. Visual preview pending.
- 2026-10-16: Bane v260 started (contract Blender/Bane260: Gotham stadium at night, brawl, Venom surge to 1.6x, rampage, Backbreaker contact 32.0). Bane has no cinematic ultimate yet, so integration needs a new Config.Heroes.Bane profile + client V132 entry + the activation gate.
- 2026-10-16: Bane v260 animation delivered; modules + data installed (BaneChoreography260/Stage260/FX260/Director260 + Bane260Data), QAUlt188 OK on the fallback set. Not live yet: needs BN260_Stadium/FX import, then go-live = add the Bane profile line in UltimateConfig101 (placeholder comment "(Bane v260 profile is enabled at go-live...)": clone Deathstroke profile, Hero="Bane", Name="THE BREAKING", Staging=nil; retime 40/32 already present) + V132 Bane=need("BaneDirector260") in UltimateClient101 (the activation gate accepts any V132 hero).
- 2026-10-16: Joker v261 started (contract Blender/Joker261: abandoned carnival at night, crowbar, Royal Flush cards, laughing gas, hall-of-mirrors decoys, chattering jaws + coaster/spring-glove finale contact 32.0; no gore, no text). Joker has no cinematic ultimate yet (same go-live steps as Bane).
- 2026-10-16: Ant-Man v258 switched live (V132.AntMan -> AntDirector258, retime 40/31), QAUlt188 OK; visual preview pending (Studio screen capture timing out). Helper found the PC (i9-14900KF, BIOS April 2024) predates Intel's 13th/14th-gen microcode fix: Blender's Python crashed on P-cores, fine on E-cores.
- 2026-10-16: Joker v261 set + props/FX meshes built headless (Blender/Joker261/env): out/JK261_Funhouse.fbx (434 objects, ~251k tris: midway with 12 game booths, 7 striped tents + big top, broken carousel at (-30,0,30) with 16 sculpted horses, coaster circuit with lattice portals and the parked clown-face car at the lift crest (0,46,-80), giant clown-face entrance with grin doorway at z~62, hall of mirrors (0,0,95), ~910 string-light bulbs (Lamp roles), ferris wheel, gate arch, fog sheets, full moon, hills + far skyline) and out/JK261_FX.fbx (82 objects, ~75k tris: crowbar, cane, joy buzzer, gas canister, jack-in-the-box parts, 4 playing cards with geometry pips, chattering jaws with separate top jaw, gas cloud, confetti, firework, spring glove, spark arc, smoke puff, impact star). No text anywhere. verify.py OK; previews in out/previews. Not imported into Studio.
- 2026-10-16: Joker v261 animation + camera delivered: Blender/Joker261/out/JokerCine261.lua (fps 30, 1200 frames; caster/target/camera/camFocus/props/jaws/cards/decoys + extra coaster and glove tracks; contact 32.00 by the spring glove from the clown mouth, hit-stop frames 961-962). Built against the AS-BUILT JK261_Funhouse (collision from the FBX itself) and the JK261_FX prop pivots. Not imported into Studio.
- 2026-10-16: Joker v261 animation delivered; modules + data installed (JokerChoreography261/Stage261/FX261/Director261 + Joker261Data; data meta.shots stripped - nested quotes broke Lua). QA OK on fallback. Not live: needs JK261_Funhouse/FX import + Joker profile (clone Deathstroke, Name THE LAST LAUGH, retime 40/32) + V132 Joker=need("JokerDirector261").
- 2026-10-16: Green Arrow v262 set/FX built (GA262_StarCity 417 objects, GA262_FX 72); animation in progress. Goku v263 started (contract Blender/Goku263: wasteland + sky, rush, Dragon Rush, aerial, Super Saiyan, Solar Flare, Kamehameha contact 32.0). Imports pending for Bane, Joker, Green Arrow (Windows text-input panel blocks Studio clicks; owner declined access to it).
- 2026-10-16: After the PC restart: imported BN260_Stadium (211) + BN260_FX (51) and JK261_Funhouse (434) + JK261_FX (82); Bane v260 and Joker v261 switched live (profiles + V132 entries), QAUlt188 OK, previews checked. Goku sets built (GK263_Wasteland 160, Sky 104, FX 74).
- 2026-10-16: Imported GA262_StarCity (417) + GA262_FX (72) and GK263_Wasteland (160) + Sky (104) + FX (74). Previewed Ant-Man v258 (atom lattice, quantum realm, giant over Metropolis) and Deathstroke v259 (katana fight, execution); fixes: brighter atomic/quantum lighting for Ant-Man, brighter harbour + sheaths disabled for Deathstroke. Darth Vader v264 started.
- 2026-10-16: Goku v263 installed and switched live (profile + V132), QAUlt188 OK, previewed (wasteland, Super Saiyan aura, Kamehameha). [Goku](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Goku.md).
- 2026-10-16: Started the vault-driven polish pass on the 10 live new cutscenes (4 category reviewers: VFX, cinematography+lighting, animation data, audio/voice/UI). Green Arrow + Vader get the same pass when delivered.
- 2026-10-16: VFX polish pass (files only, not yet installed in Studio) on the 10 cutscene FX modules (LanternFX253, FlashFX254, SpiderFX255, SupermanFX256, BatmanFX257, AntFX258, DeathFX259, BaneFX260, JokerFX261, GokuFX263): impact lights capped at 3 and tinted to the hero colour (no white spikes), staggered wide ground pressure rings and spark layers on the finishers, light pulses on big hits that had none, Batman's bat-signal silhouette now projected on the clouds, Bane/Goku slam craters and Goku's spire chunks now fade instead of lingering. API unchanged; parse-checked with stylua/selene.
- 2026-10-16: Vault polish pass installed in Studio for all 10 new cutscenes (GL253, Flash254, Spider255, Superman256, Batman257, AntMan258, Death259, Bane260, Joker261, Goku263). Directors: background-only DOF, 3.5% FOV punch at contact, softer bloom/wash, impact grade lift, Goku sustained trauma lowered. FX: lights capped at 3 and hero-tinted, craters/chunks clear within ~2 s, extra ring/spark layers on finishers, Batman cloud bat placed. Backups ServerStorage *_pre266. QA all OK.
- 2026-10-16: Cutscene audio layer written (files only, not installed): Blender/Common/game/CinemaAudio264.lua (Attach(director, choreography, cues): crossed-only one-shots, owned looping beds with a dry beat before the finale, gameplay VO from SpiderCombat HeroVO_* attributes with matching subtitles, own SoundGroups only) + CinemaCues264.lua (cue tables for GL253..Goku263; all 87 ids from the Sound135 bank, gaps left nil). [Hero voice lines](../../12%20Audio%20and%20Voice/SMASH%20Production/Hero%20voice%20lines.md).
- 2026-10-16: Cutscene audio installed: CinemaAudio264 + CinemaCues264 (ReplicatedStorage.SpiderCombat), wired via one pcall Attach line in all 10 directors (participants only, Sound135 bank IDs, hero VO from HeroVO_ attributes). Also subtitle outline 0.55->0.3 and the end fade is pure black (was green-tinged). QA all OK; not yet listened to in a live playtest.
- 2026-10-16: Green Arrow v262 "Arrow Storm" cutscene live (40 s, contact 32.00), QA OK, previewed. Animation polish data (glitch/snap/hold cleanup) installed for Flash, Spider-Man, Batman, Ant-Man, Deathstroke, Bane, Joker, Goku (caster/target modules; backups *_pre266). QA all OK.
- 2026-10-16: Wonder Woman v266 set + FX meshes built (files only, not in Studio): Blender/WonderWoman266/out/WW266_Battlefield.fbx (164 objects, 211k tris: golden-hour marble courtyard flat/clear +-25, 8 steps z -46..-62 to the Doric temple stylobate y 6 centred (0,6,-80), pre-fractured lasso-slam column at (30,0,-6), cliff to the sea on +X, shields/spears, cypress/olive, mist, horizon) and WW266_FX.fbx (65 objects, 77k tris: Sword, Shield, LassoSegment, BracerSpark, ConcussionWave, GoldenLightning 1-3, LightningDome, MarkCircle, ShockwaveRing, ImpactStar, ColumnChunks, Debris1-4, Dust) + manifests; verify.py OK.
- 2026-10-16: Wonder Woman v266 set + FX meshes built (files only, not in Studio): Blender/WonderWoman266/out/WW266_Battlefield.fbx (golden-hour ruined Doric temple on a cliff over the sea, marble courtyard origin with x,z +-25 flat and clear, steps z -46..-62 up to the stylobate at y 6, pre-fractured slam column at (30,0,-6), 164 objects / 211k tris) and WW266_FX.fbx (sword, shield, lasso segment, bracer spark, concussion wave, 3 golden lightning bolts, lightning dome, mark circle, shockwave, impact star, column chunks, debris, dust; 65 objects / 77k tris). Re-import verify OK.
- 2026-10-16: Iron Man v265 set + FX meshes built (files only, not in Studio): Blender/IronMan265/out/IM265_City.fbx (902 objects, 218k tris: night granite plaza at the origin flat/clear +-25, impact wall z 45.0 on +Z, rooftops, freeway overpass deck y 26 at z -132..-108, Avengers-like tower at (0,0,-260) with landing pad top y 120 centre (0,120,-218) r 14, spire tip y 300, far city + skyline to 2000), IM265_Sky.fbx (442 objects, 82k tris: city light grid y -600, river, downtown blocks, 34 wisps, 1250 stars, moon, haze ring; centre column r 120 clear) and IM265_FX.fbx (90 objects, 67k tris: repulsor blast/ring, thrusters, micro-missile + trail, explosion, arc reactor + charge rings, Unibeam core/halo, nano blade/shield/cannon in formation order, shockwave, impact flash, debris 1-4, helmet faceplate closed/open) + manifests; verify.py OK.
- 2026-10-16: Thor v267 "God of Thunder" animation + camera delivered (files only, not in Studio): Blender/Thor267/out/ThorCine267.lua (caster/target/camera/hammer/cape/storm tracks, 41 shots, contact 32.00 with 2-frame hit-stop), authored on the as-built Bifrost/Sky sets; all 13 contacts within 0.03 studs, 0 camera hazards, previs sheets in Blender/Thor267/anim/previs.
- 2026-10-16: PC crashed mid-batch; Studio work had been saved (only the last Green Arrow FX light tweak was re-applied). Builders resumed. Imported and filed into SpiderCombat: Vader264Assets (Reactor 122, FX 73), WonderWoman266Assets (Battlefield 164, FX 65), Hulk268Assets (Canyon 134, FX 72); IronMan265 City importing. Thor267 sets (Bifrost/Sky/FX) and Iron Man animation delivered.
- 2026-10-16: Hulk v268 "Hulk Smash" animation + camera delivered (files only, not in Studio): Blender/Hulk268/out/HulkCine268.lua (caster/target/camera + scale 1.0->1.35->1.0, rage glow and hero-tank tracks, 44 shots, Meteor Crash contact 32.00 with 2-frame hit-stop), authored on the as-built HK268 canyon (tank at (40,0,6), east-wall shelf top 48, mesa top 92); all 8 contacts within 0.13 studs at the scaled size, 0 camera hazards, previs sheets in Blender/Hulk268/anim/previs.
- 2026-10-16: Iron Man v265 "Unibeam" and Darth Vader v264 "Dark Lord" cutscenes live (40 s, contact 32.00), QA OK, previewed; fixes on install (Iron Man reactor size + floating visor, Vader reactor lighting). Thor 267 game modules installed (assets still to import). Wonder Woman 266 + Hulk 268 game modules being written.
- 2026-10-16: Thor v267, Wonder Woman v266 and Hulk v268 cutscenes live (40 s, contact 32.00), QA OK, previewed with fixes (Thor dome, Hulk aura). All 6 new heroes this batch (Green Arrow, Vader, Iron Man, Thor, Wonder Woman, Hulk) pass QA.
- 2026-10-16: CinemaCues264 extended (files only) with GreenArrow262, Vader264, IronMan265, WonderWoman266, Thor267, Hulk268 cue tables; 13 more Sound135 ids (bow/arrow, lightning/thunder, roar/growl, rocket, whip); VO: GA Kill+Ability1, Iron Man Ability2+Ability1, WW Ability2+Ability1, Thor Ability1, Hulk Hit; Vader has none.
- 2026-10-16: Studio closed on its own (Roblox update); reopened via roblox-studio:1+launchmode:edit+task:EditPlace+placeId:123183928199368+universeId:10766419677 - all work was saved. Installed CinemaCues264 cue tables for Green Arrow (alias Arrow262), Vader, Iron Man, Wonder Woman, Thor, Hulk; QA all OK. Missing bank sounds: lightsaber, Vader breathing, repulsor, Bifrost, crushed metal.
- 2026-10-16: Captain America 269 set (CA269_Bridge 376 obj, FX 55) and Wolverine 270 set (WV270_Forest 141 obj, FX 40) built on disk; Studio import pending (Windows text-input panel blocking clicks). Filers: Blender/CaptainAmerica269/game/filer269.lua, Blender/Wolverine270/game/filer270.lua.
- 2026-10-16: imported + filed CaptainAmerica269Assets (Bridge 376, FX 55) and Wolverine270Assets (Forest 141, FX 40). Captain America animation delivered (CapCine269.lua); game modules being written. Wolverine animation in progress.
- 2026-10-16: Captain America v269 "Liberty Breaker" live (40 s, contact 32.00), QA OK, previewed. Wolverine 270 animation delivered; game modules being written.
- 2026-10-16: owner reported twitchy movement, bad footwork, too-fast beats. Fix 1 (live): all 17 cutscene choreography samplers now slerp joint/root rotations (CFrame:Lerp) instead of per-Euler-component lerp, which caused in-between twitches; QA all OK; backups ServerStorage *_preslerp. Fix 2 (in progress): per-hero fluidity re-author (foot locks, joint-step limits, readable pacing) batch 1 = Spider-Man, Ant-Man, Flash, Joker; brief updated with hard requirements. New heroes (Black Panther 271, Doctor Strange 272 contracts written) paused until the pass is done.
- 2026-10-16: Wolverine v270 "Weapon X" live (40 s, contact 32.00), QA OK, previewed. Audio cues for Captain America + Wolverine requested.
- 2026-10-16: CinemaCues264 + CaptainAmerica269 and Wolverine270 tables (Wolverine claw hits use only metallic shing/swordHit/knifeShing, no gore); every voice/one-off time in the older tables now keys off an event name + offset so re-timed cutscenes (Spider255, AntMan258, Flash254, Joker261) stay in sync; CinemaAudio264 accepts an event as a number or a one-item list (Wolverine rake).
- 2026-10-16: installed CinemaCues264 (adds CaptainAmerica269 + Wolverine270; all older cue times converted to event-name + offset so they follow animator re-timing) and CinemaAudio264 (events may be a number or one-item list). All 18 cutscenes QA OK.

<!-- r6-instructions-research-20261017 -->
- 2026-10-17 UTC (October 16 local): Added 22 focused R6/animation/non-mesh notes (16,805 body words), three showcase videos and four sampled reference studies (128 requested timestamps). Updated Claude startup/project instructions, five native specialists, shared cutscene brief and canonical workflow to require actual relevant reference inspection and visual acceptance evidence. Corrected the stale geometry-only effect restriction and review findings. Research/instructions only; no live animation repair or Claude runtime reload verified. [Completion report](../../90%20Research%20Archive/Campaigns/R6%20Animation%20and%20Non-mesh%20VFX%202026-10-17/Completion%20and%20validation.md).
- 2026-10-16: Joker v261 fluidity pass installed (twitch steps -62%, sliding feet -67%, gags slowed to read); QA OK.
- 2026-10-16: Flash v254 fluidity pass + FX accent fix installed; QA OK.
- 2026-10-16: Batman v257 fluidity pass installed; QA OK.
- 2026-10-16: Superman v256 fluidity pass installed (0 joint pops, 0 foot slides on the checker); QA OK.
- 2026-10-16: Spider-Man v255 fluidity pass installed; QA OK.
- 2026-10-16: Bane v260 fluidity pass + FX escalation installed; QA OK.
- 2026-10-16: Deathstroke v259 fluidity pass installed; QA OK. GL253 revision C (Mogo blast ending, 40 s) re-author started.

<!-- nonmesh-production-20261016 -->
- 2026-10-16 local (October 17 UTC): Added focused non-mesh VFX production research and persisted Claude VFX retrieval instructions. Six recipes, seven engine studies, five sampled references, a bounded offline lifecycle experiment and a production brief. No live-game edits, continuous/audio review or installed Forge verification. [Completion audit](../../03%20VFX/Non-mesh%20Production/Completion%20and%20validation.md).
<!-- /nonmesh-production-20261016 -->
- 2026-10-16: Ant-Man v258 fluidity pass installed; QA OK.
- 2026-10-16: Goku v263 fluidity pass installed. All cutscene directors: runtime camera shake frequency 18 Hz -> 6 Hz (Flash 20 -> 8) so hits give a smooth push instead of buzz; backups Blender/_backups/shake266. QA all 18 OK.
- 2026-10-16: Green Arrow v262 fluidity pass installed; QA OK.

<!-- nonmesh-expansion-02 -->
- 2026-10-16 local (October 17 UTC): Expanded the focused non-mesh VFX atlas with twenty more substantive notes, three more saved videos, seven inspected sample sheets and eight additional offline checks. [Cumulative evidence audit](../../03%20VFX/Non-mesh%20Production/Expansion%2002/Completion%20and%20validation.md). No live-game edits or runtime acceptance claims.
<!-- /nonmesh-expansion-02 -->
- 2026-10-16: Green Lantern revision C animation done (40 s; battery 11.9-17.6, dragon 17.6-25 with breath as a hit, prison, Mogo charge 25-31.2 with wide establishing shot, Mogo beam fires 31.2 / contact 32.00 / sustains to 35.0 / gone 35.8, four angled beam shots, aftermath + "Sector secure." 36.6-38.4); fluidity: GL joint pops 38 -> 4. Mogo sits near the horizon so the beam arrives ~5 deg above flat; battery retires before the beam. Game modules (giant layered beam) being written.
- 2026-10-17: Wonder Woman v266 fluidity pass installed; QA OK.
- 2026-10-17: Darth Vader v264 fluidity pass installed; QA OK.
- 2026-10-17: Green Lantern revC installed (40 s, damage 32.00; config retime GreenLantern 40/32; backups *_preRevC, UltimateConfig101_preGLrevC). Preview: V1 and V2 beam shots read; V3 impact shot unreadable (camera too close), near-horizontal beam floods the deck. Fixes in progress: animator raising Mogo to (420,1100,-1500) so the beam descends ~35 deg and re-shooting V3 at ~200 studs; beam core tinted saturated green, ground rings lighter.
- 2026-10-17: Iron Man v265 fluidity pass installed; per-hit camera kicks removed from IronChoreography265; QA OK.
- 2026-10-17: Green Lantern revC final: Mogo raised so the beam descends ~35 deg, V3 impact re-shot from ~186 studs, beam core saturated green; previewed all beam shots; QA OK.
- 2026-10-17: Thor v267 fluidity pass installed. Per-hit camera kicks removed from the choreography of Thor, Iron Man, Ant-Man, Green Arrow, Bane, Captain America, Deathstroke, Goku, Joker (big impacts keep one push); backups Blender/_backups/hitkick267 + ServerStorage *_prehitkick. QA OK.
- 2026-10-17: Captain America v269 fluidity pass installed; QA OK.
- 2026-10-17: Hulk v268 fluidity pass installed (0 joint snaps); camera shake trimmed to big beats + slams; QA OK.
- 2026-10-17: Wolverine v270 fluidity pass installed. Fluidity re-author pass COMPLETE for all 18 new cutscenes; QA all 18 OK. Next: owner playtest, then resume new heroes (Black Panther 271, Doctor Strange 272 contracts ready) following the brief hard requirements.
- 2026-10-17: Black Panther 271 set (BP271_Jungle 173 obj, FX 57) and Doctor Strange 272 set (DS272_Mirror 329 obj, FX 79) built on disk; Studio import blocked (another app window overlaps the importer file-name box). Filers ready: Blender/BlackPanther271/game/filer271.lua, Blender/DoctorStrange272/game/filer272.lua. Animations in progress.
- 2026-10-17: Doctor Strange 272 animation delivered (40 s, contact 32.00; Strange 0 joint pops / 0 foot slides; time freeze 27.4-31.4 holds the foe exactly; mirror data rotated 80.45 deg to match the as-built set; wall-bounce point moved off the lamp). Game modules being written.
- 2026-10-17: Doctor Strange 272 game modules installed in Studio (StrangeChoreography/Stage/FX/Director272 + DoctorStrange272Data); NOT live yet (config/V132 waits for the set import). Set import still blocked by an overlapping app window.
- 2026-10-17: Black Panther 271 animation delivered (40 s, contact 32.00; 0 joint pops for both; as-built jungle; drop strike is a backflip off the trunk; hunt pounces from trees T1/T2/T3). Game modules being written. Brief updated with two animation lessons (aim strikes at the nearest surface point; no generic body-separation pass).
- 2026-10-17: Black Panther v271 and Doctor Strange v272 cutscenes live (40 s, contact 32.00), sets imported and filed, QA OK, previewed; Strange FX lookup bug + sky fixed. Audio cues requested. 20 new cutscenes live in total.
- 2026-10-17: started Venom 273 ("We Are Venom", rainy rooftops, tendril storm finale; no gore - Feast is a jaw-roar, spikes knock back) and Scarlet Witch 274 ("Reality Rupture", glitching Westview street, rift crushed shut finale); contracts in Blender/Venom273 and Blender/ScarletWitch274.
- 2026-10-17: CinemaCues264 + BlackPanther271 (metallic claw hits, deep kinetic thrum, big release whoosh/boom, waterfall approximated with waveRoll) and DoctorStrange272 (portal sparks, bolts, shield hum, band whips, folding-city rumble, mystical drone cut to a low drone from freezeStart to snap, then everything at contact); 3 more Sound135 ids (whip, avalanche, neonZap).
- 2026-10-17: installed CinemaCues264 with Black Panther 271 + Doctor Strange 272 cue tables (metal claws, kinetic thrum, release boom, waterfall stand-in; portal sparks, bolts, shield hum, bands whip, folding-city rumble, near-silent time freeze, everything hits at contact); QA OK.
- 2026-10-17: Scarlet Witch 274 Westview set built (SW274_Westview 403 obj / FX 127; bendable lamp; hex dome sky r225). Studio import pending (Windows text-input panel in front). Filers: Blender/ScarletWitch274/game/filer274.lua, Blender/Venom273/game/filer273.lua.
- 2026-10-17: Scarlet Witch 274 animation delivered (40 s, contact 32.00; 0 joint pops, 0 slides, no crowded beats; floats throughout, one landing at 35.2). Game modules being written.
- 2026-10-17: Venom 273 rooftop set built (VN273_Rooftops 788 obj / FX 59; AC dent target, spire base, web-swing anchors). Import pending with Scarlet Witch (text-input panel in front).
- 2026-10-17: Scarlet Witch 274 game modules installed (WandaChoreography/Stage/FX/Director274 + ScarletWitch274Data); not live until SW274 + VN273 sets are imported (text-input panel blocking).
- 2026-10-17: Venom 273 animation delivered (40 s, contact 32.00; Venom 3 small joint steps, foe 0; tendril tips land exactly on surfaces; no bite on a body; brawl on R0, swings to R1, Feast + AC hurl, We Are Venom on R0 with the spire behind). Game modules being written.
- 2026-10-17: Studio closed again (only the Roblox Player was running); reopened via the roblox-studio link - all work was saved. Venom 273 game modules installed (data split into tendrils_1..8 to stay under the module size limit). Scarlet Witch + Venom wait only for the set imports (4 FBX), blocked by the Windows text-input panel.
- 2026-10-17: Scarlet Witch v274 live (40 s, contact 32.00), set imported, QA OK, previewed. Venom 273 rooftops importing; Venom config/V132 added (needs the set before it plays right).
- 2026-10-17: Venom v273 live (40 s, contact 32.00), set imported (788 + 59), QA OK, previewed; tendril look fixed (black with thin rim). Audio cues for Venom + Scarlet Witch requested. 22 new cutscenes live.
- 2026-10-17: CinemaCues264 + Venom273 (symbiote goo/squish/whips, metallic rakes, web zips, spike burst, roar, AC metal crunch, 4 lash whips, slam; no gore) and ScarletWitch274 (weave hum, bolt zaps, telekinetic drone, hex hum then blast, glitch stutter, rift tear, implosion at crush, explosion at contact); 5 more Sound135 ids (squish, gooSmall, blip, magicSwoosh, rip).
- 2026-10-17: installed CinemaCues264 with Venom 273 + Scarlet Witch 274 cue tables; QA OK. Started Doctor Octopus 275 ("Octavius Overdrive", fusion lab, 4 IK arm chains) and Ghost Rider 276 ("Penance Stare", desert highway, Hellcycle; stare shown as light streams - no gore); contracts in Blender/DoctorOctopus275 and Blender/GhostRider276.
- 2026-10-17: imported + filed DoctorOctopus275Assets (Lab 276, FX 69) and GhostRider276Assets (Highway 269, FX 81). Both animations still in progress.
- 2026-10-17: Doctor Octopus 275 animation delivered (40 s, contact 32.00; 4 arms as fixed-length IK chains, claws land exactly, Ock 0 joint pops/slides; plates flip on the slam). Game modules being written.
- 2026-10-17: Ghost Rider 276 animation delivered (40 s, contact 32.00; Rider 0 joint pops; simulated chain, Hellcycle ride + U-turn with matched wheel spin, 3 s stare hold; rows rotated into the as-built road frame). Game modules being written.
- 2026-10-17: Doctor Octopus v275 live (40 s, contact 32.00), QA OK, previewed (barrage + slam). 23 new cutscenes live.
- 2026-10-17: Ghost Rider v276 live (40 s, contact 32.00), QA OK, previewed (Hellcycle + stare). Audio for Doc Ock + Ghost Rider requested. 24 new cutscenes live.
- 2026-10-17: CinemaCues264 + DoctorOctopus275 (servo/clank arms, pincer clacks, metal barrage/overdrive hits, Wall of Arms spin, floor slams, reactor hum, four-arm slam + plate clatter) and GhostRider276 (skull fire loop, chain rattle/drag, whip lashes, Hellcycle engine stand-in = chainsaw motor, flame wall, desert wind, stare rumble, fire burst; no gore); 10 more Sound135 ids.
- 2026-10-17: started Cyborg 277 ("BOOYAH!", tech-tower rooftop, unfolding sonic cannon, missiles, piston rush) and Magneto 278 ("Magnetic Cataclysm", dusk shipyard, 24 metal slots, storm collapsing into a spike beside the foe - no gore); contracts in Blender/Cyborg277 and Blender/Magneto278.
- 2026-10-17: installed CinemaCues264 with Doctor Octopus 275 + Ghost Rider 276 cue tables (servo/clank arms, pincer clacks, reactor hum; fire roar, chain rattle, chainsaw stand-in for the bike engine, stare rumble); QA OK.
- 2026-10-17: Cyborg 277 tower set built (CB277_Tower 285 obj / FX 126; unfolding cannon pieces with Order + stowed poses). Import pending (text-input panel in front). Filers: Blender/Cyborg277/game/filer277.lua, Blender/Magneto278/game/filer278.lua.
- 2026-10-17: Magneto 278 shipyard set built (MG278_Shipyard 289 obj / FX 122; ContainerDent target at (0,0,31); MetalSpike 32 pieces). Import of CB277 + MG278 pending (text-input panel in front).
- 2026-10-17: Cyborg v277 live (40 s, contact 32.00), QA OK, previewed. Magneto 278 shipyard imported + filed (Shipyard 289 / FX 122); Magneto animation in progress. 25 new cutscenes live.
- 2026-10-17: Magneto 278 animation delivered (40 s, contact 32.00; all checks clean; 24 metal slots with mass/momentum; 4.2 s storm spiral; spike flank launches the foe - no gore). Game modules + audio for Cyborg/Magneto requested.
- 2026-10-17: CinemaCues264 + Cyborg277 (servo unfolds, sonic hum/pulse, metal punches, jet thrusters, 4 missiles + staggered explosions, pod open/close, charge whine, sonic boom at contact, tower wind) and Magneto278 (magnetic hold hum, rip+scrape metal tearing, shard clangs, plate clamp, container dent, shield whirl + burst, storm roar with metal grinding, collapse rumble, spike eruption + boom, metal crashing down, shipyard wind). No new bank ids.
- 2026-10-17: Cyborg277 + Magneto278 sound cues installed in Studio (CinemaCues264; backup ServerStorage.CinemaCues264_pre278); Cyborg QA OK. Invincible279 + Sonic280 animation and set builds started.
- 2026-10-17: Magneto v278 LIVE (40 s, contact 32.00, MAGNETIC CATACLYSM). Modules installed, config/retime/client wired (backups ServerStorage.*_pre278), Shop192 has Magneto, QA OK. Fixed invalid Enum.Material.CorrugatedSteel -> DiamondPlate in MagnetoStage278. Stills checked at 8.5 (shard orbit), 28 (storm), 32.1 (spike beside the foe, no gore). 26 new cutscenes live.
- 2026-10-17: Sonic280 green-hill set + FX imported and filed (Hills 288 / FX 94; loop centre (0,16.06,-60) r16) and Invincible279 downtown + FX imported and filed (Downtown 165 / FX 50) into *Assets folders. Textures not uploaded (fallback colours). Waiting on both animations.
- 2026-10-17: Sonic280 animation delivered (40 s, contact 32.00; fluid checks 0 twitches/pops/flips, max foot slide 0.055; loop authored as one arc; blur-legs at top speed). Loop band crossed the lane -> set helper rebuilding the loop as a corkscrew (animator to follow); Sonic game modules started.
- 2026-10-17: Sonic280 loop rebuilt as a corkscrew (z -66 -> -54 over one turn, 4.9-stud clearance both lanes, mound flattened); new hills re-imported + filed in Studio. Animator retargeting the loop run.
- 2026-10-17: Sonic280 game modules written on disk (Choreography/Stage/FX/Director + data split; lint clean, not run). Install waits for the corkscrew-retargeted animation.
- 2026-10-17: Sonic v280 LIVE (40 s, contact 32.00, SUPER SONIC): animation retargeted to the corkscrew loop (0 slide frames), modules installed, config/retime/client wired (backups *_pre280), QA OK. FX fix: body now lerps to gold (Highlight alone invisible), aura warmer + more transparent. Stills checked at 4.0 (corkscrew loop), 24.2 (Super transform), 32.15 (contact). 27 new cutscenes live. Sonic sound cues requested.
- 2026-10-17: CinemaCues264 + Sonic280 (boost sonic booms, loop speed whoosh, skid scrape, 3 homing revs/hits/bounces, spin-dash charge + release, Sonic Wind laps + tornado roar, emerald shimmer, super transform + aura hum, 6 passes, dive boom at contact, golden burst; light wind ambience). No Sonic voice exists; no new bank ids.
- 2026-10-17: Sonic280 sound cues installed in Studio (CinemaCues264); QA OK. Sonic has no recorded VO, captions only.
- 2026-10-17: Invincible279 animation delivered (40 s, contact 32.00; 0 jitters/flips/pops, 3 limb steps >30 deg (<45), max foot slide 0.13; meteor apex y 381, dive accelerates to 162 studs/s into the crater; car hit matched to the set's CarDent). Game modules started.
- 2026-10-17: CinemaCues264 + Invincible279 (sonic boom on all 10 events.booms, four distinct relentless punches, car crunch with metal+glass, air-brake wind/dust, catch impact, sky-combo hits, street crash, rising jet wind on the climb, apex hush, screaming dive loop, huge contact + settling rubble; wind ambience). No Invincible voice exists; no new bank ids.
- 2026-10-17: Contracts written + animation/set agents started for BattleBeast281 "Worthy Adversary" (alien colosseum ruin at sunset, mace, no gore) and BlueBeetle282 "Khaji Da" (neon rooftop at night, unfolding scarab weapons). Invincible279 cue table written (no VO; captions only).
- 2026-10-17: Invincible v279 LIVE (40 s, contact 32.00, METEOR JUSTICE): modules + cues installed, config/retime/client wired (backups *_pre279), QA OK. Preview fixes: contact camera sat at the crater rim (lip + a lifted slab hid the impact) -> for the first 0.5 s with the camera within 16 studs the road patch stays and the rim/near-side slabs hide; far-ground backstop lowered from y -0.1 to -6 (it cut through the crater bowl); crater rim tinted soil/asphalt in Invincible279Assets. Stills checked: 8.75 car hit, 29.5 dive, 31.9 pre-contact, 32.15 impact, 36 crater ending. 28 new cutscenes live.
- 2026-10-17: BattleBeast281 colosseum ruins + FX built (Ruins 107 obj / 131k tris; FX 61 obj; pillar at (0,0,31); mace 9.3 long) and imported + filed in Studio (BattleBeast281Assets).
- 2026-10-17: BlueBeetle282 neon rooftop city + FX built (City 311 obj / 142k tris; FX 131 obj with unfold Order) and imported + filed in Studio (BlueBeetle282Assets).
- 2026-10-17: BlueBeetle282 animation delivered (40 s, contact 32.00; Beetle 0 twitches/slides; foe 3 steps >30 deg (max 33.9) + small run drifts; beam/missiles aligned to the FX mounts; 1.8 s back-unit assembly). Game modules + sound cues started. Incident: the Beetle animator ran taskkill /IM blender.exe; no Blender is running now - owner's live Blender (if it was open) may have been closed.
- 2026-10-17: CinemaCues264 + BlueBeetle282 (servo plates/morph, plasma charge-shot-explosion, wing snaps, glide, blade hum, two energy slashes, Plasma Cannon charge loop + shot, Sonic Pulse shriek + boom + stun wobble, Khaji Da alien power-up, staged unfold, lock-on beeps, beam hum, 6 missiles, final blast, contact; VO Ability1 'Sonic pulse!' at pulse-1.2 and Ability2 'You will cease to exist.' at takeover+0.1). New Sound135 id: synthRoar.
- 2026-10-17: Blue Beetle v282 LIVE (40 s, contact 32.00, KHAJI DA): modules + cues installed, config/retime/client wired (backups *_pre282), QA OK. Preview fix: beam halo/haze scaled to ~1.3x the data width (final blast was ~7 studs wide and hid the foe). Stills checked: 8.4 khopesh slash, 27.6 back-cannon beam + lock-on ring, 32.1 final blast hitting the foe. 29 new cutscenes live.
- 2026-10-17: Contracts written + animation/set agents started for Cyclops283 "Full Aperture" (night training hangar, ricochet/sweep/visor-off beam) and Doomsday284 "Doomsday Leap" (dusk wasteland, charge/bone eruption/stomp/meteor leap, no gore).
- 2026-10-17: Cyclops283 night hangar + FX built (Hangar 157 obj / FX 101 obj; ricochet path on real surfaces, buckle wall at z 34, trench patches) and imported + filed in Studio. BattleBeast281 animation candidate delivered (contacts all land; mace scale 0.667 for standard R6) - sent back for a fix pass (mace clipping through his body/foe, 5 steps >45 deg, jitters, foot slide 0.2); game modules + sound cues started in parallel.
- 2026-10-17: CinemaCues264 + BattleBeast281 (dragon-step footsteps + mace drag loop, Skullsplitter slam + crater, haft clang, layered lion roar roarBig+roar+tiger+synthRoar with sand-wind blast, pillar crack, rage surge, swing hits, three distinct Worthy Adversary blows, colossal shatter + settling rubble; desert wind; no Battle Beast VO). CinemaAudio264: a cue can target one element of a list event ({"blows", 0, 2}). New Sound135 ids: dragonStep, tiger, magicGrowl, inhale.
- 2026-10-17: CinemaAudio264 (list-element cue targeting, backward compatible) + CinemaCues264 with BattleBeast281 table installed in Studio (backups *_pre281); QA OK on Cyborg, Sonic, BlueBeetle, GreenArrow. Battle Beast has no VO.
- 2026-10-17: Doomsday284 dusk wasteland + FX built (Wasteland 199 obj / 209k tris; FX 96 obj; crater patch at (10,0,7.5), spike line at the animator's punch point). Import waiting: Windows text-input panel blocking clicks.
- 2026-10-17: Owner said stop. All helper agents stopped (BattleBeast281 fix pass + game modules, Cyclops283 + Doomsday284 animations); no Blender processes left running. State: 29 new cutscenes live. Partial: BattleBeast281 (set/FX/cues in Studio, animation candidate needs fix pass, modules unfinished), Cyclops283 (set/FX in Studio, animation unfinished), Doomsday284 (set/FX built, not imported, animation unfinished).
- 2026-10-17: Owner: VFX + animation quality still lacking (Flash, Superman, Bane, others); must follow every VFX and animation note in the vault. Started the compliance pass: distil every note into one checklist, then audit + fix Flash254, Superman256, Bane260 first.
- 2026-10-17: Green Lantern: green Highlight outline removed (RosterWardrobe); replaced with a non-mesh green aura (body-hugging wisps + rising motes + soft light); corps skins recolour it (LanternCorpsSuit115). Backups *_preAura. Owner rules saved: non-mesh VFX for everything except GL constructs; R6 crouch (tuck leg into torso, no splits) + whole-body kicks with anticipation (new note 02 R6 Animation/Development Studies/Animation and rigging/R6 crouches and kicks owner standard.md + reference image).
- 2026-10-17: Compliance checklist written (14 Studio Production/Workflows/VFX and animation compliance checklist.md: 190 merged rules from every VFX/animation note, 43 data-checkable; sources in 14 Studio Production/Workflows/Compliance/). Started: automated checker + audits of Flash254/Superman256/Bane260, and non-mesh VFX rewrites of FlashFX254/SupermanFX256/BaneFX260 (disk only; Studio install + play-mode check later).
- 2026-10-17: FlashFX254 rewritten non-mesh on disk (Beams/Trails/particles; seeded thin bolts, gold body ribbon + limb strands, contact stars/rings sized by camera, lap ribbon + head Beams on Earth, dust per continent, ocean wake trail; Stage no longer places the SkyBolt mesh; final flash gold <=0.1 s; no task.delay/Debris callbacks; run lightning only inside dash windows). Backups *.pre_nonmesh. Not installed in Studio yet.
- 2026-10-17: SupermanFX256 rewritten non-mesh on disk (heat vision core+halo Beams eye->surface, eye glow particles, sheath = leading flare + fire/smoke wake + plasma trail, pressure rings as particles, staggered impact stacks, world-space wind streaks/contrail in air only, final dust front + grit + sparks; old mesh rings peaked at 25-116 studs vs 6.6-15.9-stud frames, now camera-sized). Director: impact wash blue-tinted <=0.1 s, camera restored to the normal Roblox camera. Cape/crater rim/slabs stay mesh. Backups *.pre_nonmesh. Not installed.
- 2026-10-17: BaneFX260 rewritten non-mesh on disk (tube energy + veins as Beams, venom light at the tank, contact stars/sparks at real contact points, flat staggered ground rings, outward dust + dirt clods, roar rings leaving the mouth, green crack glow, debris arcs; craters now 0.85x ring width and removed at the end of their aftermath shot; stadium smoke/sparks meshes -> emitters; Director wash venom-green <=0.1 s). Backups *.pre_nonmesh. Not installed.

<!-- encyclopedia-motion-milestone -->
2026-10-17: Knowledge-only expansion exceeded prior whole-vault doubling metrics; new tripling research continues with real motion, manga/anime/cartoon craft and character combat profiles. [Evidence, scope and limitations](2026-10-17%20-%20Encyclopedia%20and%20motion%20research%20expansion.md)
<!-- /encyclopedia-motion-milestone -->
- 2026-10-17: Automated cutscene compliance checker built (`Blender/_audit/compliance_check.py`, all 43 [AUTO] rules, checks JSONs in `Blender/_audit/checks/`) and run on Flash254 (17 PASS / 23 FAIL / 3 NOT RUN), Superman256 (20 / 20 / 3) and Bane260 (18 / 23 / 2): [reports](../../14%20Studio%20Production/Workflows/Compliance/INDEX.md). Validated on Bane's known defects (foe kick wind-up 48.6 deg/frame, 25 pinned slide frames). Read-only: no cutscene data, Studio or live Blender changed.
- 2026-10-17: Non-mesh FX installed in Studio for Flash254 (FX/Stage/Director), Superman256 (FX/Director), Bane260 (FX/Stage/Director); backups ServerStorage.*_preNM; QA OK all three. First play-mode check attempt: player camera + sandbox post effects interfere (needs a harness). Compliance checker built (Blender/_audit/compliance_check.py); audits: Flash 23 fails, Superman 20, Bane 23 (reports in 14 Studio Production/Workflows/Compliance/reports). Animation compliance fixes started for all three. Owner: no Flash afterimages.
- 2026-10-17: Superman/Naruto split-face icon redrawn as hand-drawn vector art in Figma (owner rejected the AI look and a render-composite version). See [Thumbnail and icon references](../../91%20Shared%20References/Reference%20Collections/Thumbnail%20and%20icon%20references.md).

<!-- studio-capability-history -->
2026-10-17: Completed the [studio operating and graph expansion](2026-10-17%20-%20Studio%20capability%20and%20graph%20expansion.md): 25,745 notes (3.30× baseline), 154,652 unique connections, 16,440 API cards, 14 production guides, 23 prepared Claude profiles and 15 passing utility tests. No live-game changes or measured model-usage savings.
<!-- /studio-capability-history -->
- 2026-10-17: Superman256 animation compliance pass installed in Studio (data backup ServerStorage.Superman256Data_preCompliance): checker 39/40 PASS (was 20 fails); spin-direction bug fixed at source (smoother read 25 deg past 180 as 335 and reversed spins), knee rebuilt with chamber/strike/hold, grips locked, camera rules met, no event retime (damage 32.40). Studio still at 11.30-11.40 showed Superman's head buried in the foe during the clinch knee -> sent back for head clearance + whole-scene visible-head check.
- 2026-10-17: Superman256 head-visibility fix installed: the knee 'buried head' was the low C4 camera hiding his head behind his own torso (heads were >=1.07 apart); camera raised (heads 72-94% visible), clinch gap >=0.46, whole-scene visible-head overlaps 0 (>0.05), flurry fists widened. Checker 39/40 (only ANIM-13 airborne knee recovery, awaiting owner). QA OK.
- 2026-10-17: Flash254 animation compliance pass (disk): checker 34/40 (was 18 pass/22 fail); remaining: sprint-window joint steps (approved clip pace), Earth-zoom camera (approved), and ANIM-17 clipping regressed (33 frames) -> sent back to fix clipping + head check + final-punch arm visibility before install. Event shifts: uppercut 3.467, spike 4.967, circle 5.467-6.2 (contact 25.20 unchanged).
- 2026-10-17: Gameplay polish pass started: full script snapshot exported from Studio to Blender/_audit/src (read-only, for analysis); helpers auditing M1/hit feel, 60-hero balance and the M1 animation. Changes will be applied in Studio with backups after review.

<!-- eclipse-forge-20261017 -->
2026-10-17: Added [Eclipse Animator and VFX Forge training](2026-10-17%20-%20Eclipse%20and%20Forge%20training.md), updated canonical tool requirements and specialist retrieval, sampled 18 tutorial frames, and identified the live Forge Finished-without-Clear contract. No live-game mutation or plugin operation.
<!-- /eclipse-forge-20261017 -->
- 2026-10-17: Bane260 animation compliance pass (disk): checker 38 pass / 3 fail (was 18/23): joint steps, jitters, pops, hover, crouch splits, contacts, grips, reactions, final hold, beat spacing, anticipation and all camera rules fixed (root cause: smoothing rewrote landing legs). Event shifts: dial 13.95, roar 15.052, roarShock 15.257, lift 28.514 (damage 32.00 unchanged). Sent back to clear 9 small slides + 11 clipping frames + head check before install.
- 2026-10-17: Balance audit done (61 heroes checked in code): outliers Kratos AoE punch, shared Spider/Flash/GL punch, GL burst, Vader saber punch, Luffy, big Gs (Superman/Zeus/Rick), Batman V; weak Deathstroke, Hulk, Naruto, Martian, Wolverine. 16 numeric patches proposed (not applied yet).

<!-- ecosystem-20261017 -->
- 2026-10-17: Added [cross-platform Eclipse/Forge and battleground research](../../90%20Research%20Archive/Campaigns/Plugin%20Ecosystem%20and%20Game%20Studies%202026-10-17/INDEX.md), including creator/community distinctions, 121 distinct sampled video timestamps, eight archive references and TikTok browser inspection. No live changes or hands-on proficiency claim.
- 2026-10-17: M1 audit done (Blender/_audit/gameplay/m1_audit.md): finisher fires on the 5th hit (first jab of the next string) on 4-hit kits, Q no-damage loophole via M1 mashing, 0.43 s M1 hitstun + 0.55 s parry stun, alternating attackers can lock forever, M1 can knock down for 7 s after G, inconsistent stun rule by pose name, Neon-part hit sparks. Owner decided: pulls capped 0.35 s, M1 hitstun 0.3 s, parry 0.35 s, finisher on 4th hit, no gang lock. Consolidated patchset being built (applied in Studio later with *_preGP backups). Studio restarted (new session id); all work had been saved.- 2026-10-17: M1 animation redesign candidate (Blender/_audit/gameplay/m1anim): jab -> cross -> low body hook -> roundhouse finisher for rigid R6, planted feet solved (slide <=0.002), torso turns 40-60 deg per hit, per-hero idle-based variants, no server timing change; current clips slide 0.5-3.1 studs/frame and flip up to 168 deg. Sent back to fix kick lift-off flick, set-down and fast joint frames before a pilot on Aang + Batman.
- 2026-10-17: Owner paused everything. All helpers stopped mid-task; their files are on disk. Nothing unapplied was installed in Studio.


## 2026-10-18 (America/Los_Angeles) - Hero ricochet build brief

- Prepared a revised Claude prompt adapting the user's Ball vs Ball reference into a proposed SMASH Universe hero-orb spinoff. Read roster index, Dexter Morgan/Walter White/Superman notes, focused identity/move sections for fifteen other heroes, and Inked Steel direction. Mandatory trio retained; other roster choices and arena kits are proposals. Reference video was reviewed through sampled frames in this chat, not continuous playback. No Studio implementation, balance testing or live game changes performed. Owner request recorded in [Owner preferences](../Rules/Owner%20preferences.md).

- Owner clarified during the brief: hero ricochet characters each have exactly one mechanic/ability. Revised the proposed prompt around one automatic signature mechanic per hero; no multi-ability kits. Still prompt-only, with no Studio changes.

- Expanded the proposed hero ricochet roster from 16 to 40 after owner requested more characters. Consulted move headings for the 24 additional heroes. Single-mechanic arena adaptations remain proposals; no gameplay implementation or balance tests.


## 2026-10-18 (America/Los_Angeles) - SMASH Backstretch racing brief

- Prepared a standalone Claude racing prompt from the local Backstretch Battles clip and the already-read SMASH roster/UI context. Local reference: C:/Users/hayks/Downloads/I had the BEST RACE in BACKSTRETCH BATTLES🤪🏎️ [Best (1080p) 60fps].mp4; duration 24.009 s, 1080x1920. Review mode: sampled still frames at 0-1 s (start/grid/lights), 3-19 s (wide straight, close packs, contact, airborne crash, trails), 21-23 s (finish order/runoff). No continuous-playback or audio-review claim. Adapt the straight sprint, chase view and pack racing; creator reaction overlays are video edits, not game UI. New abilities, drafting model and tuning are proposals. No game implementation or runtime tests performed.

- Racing brief revised after owner feedback: Iron Man gets bilateral side-firing repulsors. Replace several boost/forward-teleport concepts with positioning, lane-control and timing mechanics while retaining one ability per hero. Prompt-only; no live implementation or testing.


## 2026-10-18 (America/Los_Angeles) - SMASH: Ricochet built in Studio

- Built [SMASH Ricochet](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/SMASH%20Ricochet.md) (Ricochet300) inside the Smash Universe place, isolated from the main game: server sim + match/queue service, client stage/renderer/UI, DataStore `SmashRicochet_v1`, HoJ-rotunda lobby copy at Z+2000 with stations and 2x statues. Reference: `Downloads/YOU Used EVERY BALL in Ball vs Ball Roblox! [1080p 60fps].mp4` (15:47), reviewed as sampled frames (every 20 s contact sheets, 0.5 s sequence at 95-101 s, 2 s sequence at 20-60 s); no continuous playback/audio review.
- Owner feedback during the build: balls bigger (twice, now radius 3.6), capes fit the ball, cooldown meters shown, Vader Force choke + lightsaber, Captain America ricochet shield (real costume shield model), Dexter Dark Passenger lunge, Superman laser vision (aimed, dodgeable) + frost breath, Wolverine claws + pounce, Green Lantern construct hammer/wall/fist, aimed beams that can miss, 8 more heroes (25 total).
- Verified: compile checks, headless balance sweeps (all pairings), full 3-heart practice matches in play mode, multiplayer flow via a server-side fake-player harness (station match, rematch, disconnect forfeit, idle auto-pick/aim, 3 concurrent isolated matches, queue cancel). Not verified: a real two-client network test; visual review of every new hero's effects (Studio repeatedly ran out of memory/crashed on playtest start).

## 2026-10-18 (America/Los_Angeles) - SMASH: Backstretch racing built in Studio

- Built [SMASH Backstretch](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/SMASH%20Backstretch.md) (Racing301) inside the Smash Universe place, isolated from the main game: server-authoritative 60 Hz race sim with 20 Hz snapshots and client prediction, 40 hero cars with one activated ability each (owner's ABILITY REVISION applied), bots, public races + practice, garage (paints, purchases), HUD, results, DataStore `SmashBackstretch_v1`. 8,400-stud Metropolis straight at Z+6000, garage at Z+5560. Car body: third-party Creator Store stock-car model 17482985182, branding decals removed, SMASH liveries added.
- Owner asked for pitting "exactly like Backstretch Battles". Claude can't access another game's files or play it, so the rules come from the Backstretch Battles Remastered fan wiki (Racing Strategy / Blowover / Draft). Implemented heavy pit, light pit, lift-to-recover, blowovers when turned backwards at speed, wall-hug rebound and stacking draft trains. Then the owner said blowovers were weak, so pitted cars now whip around hard, and blowovers launch high, tumble, land on the roof and slide with sparks.
- Verified: compile checks; headless bot races (all finish, no NaN, 0 stuck recoveries); scripted pit scenarios (held throttle = blowover, lifted = saved, steer-with = saved, front hit = minor, wall-hugger = attacker bounces); draft and draft-train measurements; edit-mode visual previews with the real renderer (liveried cars, trails, mid-air blowover, roof slide, garage). Not verified: a real play-mode or multi-client session (Studio ~29 GB memory crashes on playtest start).
- Owner playtest feedback (same day): reversed steering, driving through cars, wants physics + no delay, pitting/position speed like Backstretch Battles, more pushing and side-pushing, draft lines, wall slowdown, free steering, RMB camera, easier traction loss, and air/gravity blowovers instead of scripted ones. Rebuilt the cars as driver-owned Roblox physics (see [SMASH Backstretch](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/SMASH%20Backstretch.md)). Verified in play mode: 12-bot races finish (top places within ~0.1-0.2 s), player car driven from the client (W/A/D), steering direction correct, catch-up working, trails and draft lines visible. Server Authority (`AuthorityMode`) was rejected because it is place-wide and would affect the arena.
- 2026-10-18: Fixed SMASH Ricochet balls and hero statues being invisible in real play. `ReplicatedStorage.Ricochet.Client.Render` called `RunService:IsEdit()`, which needs Plugin capability, so every match-phase handler errored. It now uses `RunService:IsRunning()`. Verified in a Studio practice match (aim and combat phases).

<!-- directed-production-20261019 -->
## 2026-10-19 — Directed production research

Added [directed production](../../90%20Research%20Archive/Campaigns/Directed%20Production%20Expansion%202026-10-19/INDEX.md): 49 notes including navigation/ledgers, about 35,700 prose words, 10 videos (307,314,128 bytes), character/shot/modeling/VFX studies, Eclipse/Blender guidance and Claude routing. Review modes and limitations are recorded. Isolated Blender 4.4.3 experiments passed 22/24 transform checks and 25/26 synthetic action-writing checks; exact FOV endpoints and independently animated camera-parent parity failed. Added the dated Bane failure study without claiming its historical failures remain live. No live game, installation or publishing changes. Literal tripling of the 25,773-note baseline remains incomplete.
<!-- /directed-production-20261019 -->

- 2026-10-19: Created a [text-only SMASH UNIVERSE logo concept](../../11%20UI%20and%20UX/SMASH%20UI/SMASH%20Universe%20wordmark%20concept.md), gold/silver beveled lettering, transparent 2103×748 PNG. Image visually inspected and alpha verified. No live UI changes.

- 2026-10-19: Revised the [SMASH logo concept](../../11%20UI%20and%20UX/SMASH%20UI/SMASH%20Universe%20wordmark%20concept.md) with the owner-requested Green Lantern ring, Mjolnir and unlit lightsaber hilt. Saved transparent v2 alongside v1; no live UI change.

- 2026-10-19: Created [SMASH logo v3](../../11%20UI%20and%20UX/SMASH%20UI/SMASH%20Universe%20wordmark%20concept.md) with the owner-requested less realistic illustrated finish. Retained all three props and transparent background; earlier versions preserved.

- 2026-10-19: Owner approved the stylized logo look. Created [v4 with batarang](../../11%20UI%20and%20UX/SMASH%20UI/SMASH%20Universe%20wordmark%20concept.md) slightly overlapping the final E at bottom right; retained previous versions and transparent PNG output. No live UI changes.

- 2026-10-19: Updated [SMASH logo batarang variant](../../11%20UI%20and%20UX/SMASH%20UI/SMASH%20Universe%20wordmark%20concept.md) to the owner-requested larger upward tilt, saved as v6 transparent PNG. No live UI changes.

## 2026-10-20 — Sukuna 312 ability overhaul

- Sukuna's X Dismantle, C Cleave, V Fuga and G Malevolent Shrine were rebuilt from viewed references. The new VFX are non-mesh and live in `SukunaFX312`, installed through Cues135D. Motion135D's ability tracks were re-authored with planted feet. VFX181 and VFXClient181 skip the generic layer on his abilities, DashFX191 gives his dash a cut wake, and his M1 4th hit gets a cut accent. Damage, cooldowns and server timing are unchanged. Details and receipts: [Sukuna](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Sukuna.md). Backups: `*_pre312`.

## 2026-10-20 — MVP cutscene 314 (non-mesh VFX and cinematic overhaul)

- The end-of-round [MVP cutscene](../../01%20Cutscenes/SMASH%20Production/MVP%20cutscene.md) was rebuilt from viewed references: Marvel Rivals reveals, Injustice 2, and the saved Pack 3 / Chromatic / Sukuna frames. Every effect is now non-mesh: Beams, Trails, flipbook ParticleEmitters, Attachments, lights, a Highlight and floor surface graphics. It uses 14 new PIL textures with no text. The 310 Neon-part lightning, pillar, Decal rings and part confetti are gone.
- New structure: anticipation (charge point, converging streaks) → arrival (Flier lightning / Heavy meteor / Agile flip, a 2-frame hero-tint flash and a 2-frame impact frame, column, rings, dust, sparks, cracks, a hit-stop) → the look → coil → release (rim pop, burst, halo, aura) with the banner on the beat → confetti hold. There are three cuts, all on one side, and no slow motion. It ends at 5.6 s.
- `MVPClips310` was re-authored with a pinned-sole R6 solver. The 310 landings had sunk the lead leg 0.6-1.3 studs into the podium. Now no limb goes below the floor by more than 0.05 studs, sole drift is <= 0.06 studs, and joint change is <= 30 degrees per frame.
- Plugins: authored directly in Forge/Eclipse output formats. No plugin was operated and there was no round trip.
- Backups: `ServerStorage.UltimateBackups.{MVPStage310,MVPClips310,MatchScoreClient310}_pre314`. Edit-mode stills: [Media/MVP 314](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Media/MVP%20314). Play mode is untested.

## 2026-10-20 — Sukuna 314: T ultimate "Malevolent Shrine → Open"

- [Sukuna](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Sukuna.md) now has a T ultimate, MALEVOLENT SHRINE: 30 s, one 100-damage event at Fuga contact (24.0 s), server-timed through UltimateService101 and HOLD310. It follows the [director prompt](../../01%20Cutscenes/Production%20Guides/Sukuna%20ultimate%20-%20director%20prompt.md): cold-open slit, Enmaten, title cards, a barrierless domain splash with the shrine erupting, the victim's cheek cut, the sure-hit flurry with manga panels and diced props, the "Open." hold, release, detonation, aftermath.
- New: `SukunaData314` (Blender anim178/bm_core bake, 900 frames), `SukunaChoreography314`, `SukunaStage314`, `SukunaFX314`, `SukunaDirector314`, `ServerStorage.SukunaPreview314`, `OnDemand310.Sukuna314Assets`. Edited: `UltimateConfig101`, `UltimateClient101`, `AssetStreaming310`, `CinemaCues264` (backups `*_pre314`). X/C/V/G are untouched.
- Meshes are reused game meshes plus a part-built shrine. The Blender set (`Blender/Sukuna314/out/SK314_FX.fbx`, shrine 7,790 tris) is waiting on an owner import. Receipts, metrics and side-by-sides: [Sukuna](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Sukuna.md). Edit-mode stills: [Media/Sukuna 314](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Media/Sukuna%20314). Play mode is untested.

## 2026-10-20 — Gojo 315 kit makeover (Part A)

- [Satoru Gojo](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Satoru%20Gojo.md)'s idle, M1 x4, X Red, C Blue, V Infinity, G Hollow Purple and Q step were rebuilt from the [director prompt](../../01%20Cutscenes/Production%20Guides/Gojo%20makeover%20-%20director%20prompt.md). The new pieces are client VFX in `GojoFX315` (GJ.* cues, installed by Cues135D) and Blender-baked R6 clips in `GojoMotion315`/`GojoClips315`. The meshes are reused (rocks and helix shells, `OnDemand310.Gojo315Assets`). Damage, cooldowns and server timing are unchanged. Backups: `*_pre315`. Stills: [Media/Gojo 315](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Media/Gojo%20315). Play mode is untested.

## 2026-10-20 — Gojo 315: T ultimate "Domain Expansion: Unlimited Void" (Part B)
- New: `GojoData315` (Blender anim178/bm_core bake, 720 frames), `GojoChoreography315`, `GojoStage315`, `GojoFX315U`, `GojoDirector315`, `ServerStorage.GojoUltPreview315`. Edited: `UltimateConfig101` (Gojo is now UNLIMITED VOID, 24 s, ImpactAt = DamageAt = 18.2; was 54.6 s), `UltimateClient101` (routes to GojoDirector315; 132 kept as the fallback), `CinemaCues264` (`Q.Gojo315`). Backups are `*_pre315`. No mesh import is needed. Receipts, shot table and checks: [Satoru Gojo](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Satoru%20Gojo.md#gojo-315-t-ultimate-domain-expansion-unlimited-void). Edit-mode stills: [Media/Gojo 315/ult](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Media/Gojo%20315/ult). Play mode is untested.
- 2026-10-20 (316): after the owner's Play review, Gojo's idle stands upright (it no longer leans back), and the M1 chain was rebuilt: palm strike, cross into a kick load, a right roundhouse to the owner kick standard, and a flick launcher. Clips are rebaked in `GojoClips315` with the same names (backup `GojoClips315_pre316`). Receipts and v2 stills: [Satoru Gojo](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Satoru%20Gojo.md). Play mode is untested.

## 2026-10-20 — Gojo 316: T ultimate long cut (38 s, non-mesh energy)
- Owner feedback after the 315 Play test: a 38 s remake with every energy layer non-mesh. The Void is now a painted nebula sky swap plus star, nebula and stream particles and beams; Purple is a saturated violet sprite mass; the fracture uses crack beams; the shatter uses particle shards. Finger models are removed, per the owner. `UltimateConfig101.Heroes.Gojo` = 38 s, ImpactAt = DamageAt = 30.2. Backups: `*_pre316`. Details: [Satoru Gojo](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Satoru%20Gojo.md). Edit-mode stills are pending (the Studio viewport was not rendering), and Play is untested.
- 2026-10-20 - 317: Gojo cutscene shows one head (skin Head piece hidden on doubles; CinematicActors104 doubles keep the live look).
- 2026-10-20 - Spider-Man 316, Part A (kit): elastic web system `SpiderWebs316` (fire / stick / tension / snap / net / cocoon, shared with the coming 316 ultimate), kit VFX `SpiderFX316` (installed from Cues135D, same server cues), new clips `SpiderMotion316` + `SpiderClips316` (ready idle, M1 jab / cross / spinning back heel / two-hand web uppercut, X/C/V/G/Q clips) and, per the owner's X override, a heartbeat screen plus a feral predator run in Arachnid Mode. Damage, cooldowns and forces unchanged. Receipts: [Spider-Man](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Spider-Man.md#update-316-2026-10-20-kit-makeover-part-a). Needs the lead's Play check. Ctrl+S, then Publish.
- 2026-10-20 - Spider-Man 316, Part B (T ultimate): WEB OF MANHATTAN rebuilt as a 32 s cut (was 40 s v255): spider-sense freeze and comic panels, thwip / yank / double kick, the leap of faith, a four-swing chase, a web-bomb that pins the target across the canyon, a giant slingshot between two spires, a flying kick through the web (ONE damage event at 23.10), a street-net catch and an upside-down quip in the owner's own recorded voice. Every web uses `SpiderWebs316`. New `SpiderData316` / `SpiderChoreography316` / `SpiderStage316` / `SpiderFX316U` / `SpiderDirector316`; `UltimateClient101` routes SpiderMan to 316 with 255 as the fallback; `UltimateConfig101` 32 / 23.1; `CinemaCues264` `Q.Spider316`. Receipts and checks: [Spider-Man](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Spider-Man.md#spider-316-t-ultimate-web-of-manhattan-the-316-cut). Edit-mode stills: [Media/Spider 316/ult](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Media/Spider%20316/ult). Play is untested. Ctrl+S, then Publish.
- 2026-10-20 - Spider-Man 317 (T, after the owner's Play test):
  - Fixed: the old v197 `Staging` profile made the server reject the T in cluttered spots and relocate bodies; it is removed.
  - Fast physics swing chase (8 swings, 1.0–1.2 s each, up to ~100 studs/s) from a new start roof; legs cleaned up (together, no scissoring); every comic treatment replaced by regular hit effects (warm flash, flare, ring, sparks, dust, hit-stop, slow motion after the final contact).
  - Director error guard and late city placement.
  - Backups `*_pre317`. Details: [Spider-Man](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Spider-Man.md#update-317-2026-10-20-the-t-after-the-owners-play-test). Play is untested; Studio's viewport wasn't rendering, so the visuals are Blender previs only.
- 2026-10-20 - Spider-Man 317: webs opaque (#F2F2EE); C/V/G back to their pre-316 visuals and clips; no comic hit effects (regular VFX181 hits); Arachnid feral run rebuilt on the regular run's leg cycle with a menacing upper body. [Spider-Man](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Spider-Man.md). Needs the lead's Play check. Ctrl+S, then Publish.

- 2026-10-20: Wrote [125 voice cues for the remaining 25 public-release characters](../../12%20Audio%20and%20Voice/SMASH%20Production/Voice%20lines%20remaining%2025%20draft.md), including performance directions and X/C ability names checked against current Studio catalogs. Saved a recording script and structured JSON under outputs/VoiceLines20261020. Audio recording, upload and integration remain pending; no game scripts changed.
- 2026-10-20 - 318: Gojo Void background layered (galaxies, rings, nebula colours, bokeh behind close-ups); face z-fight traced to the skin Head piece (hidden on doubles since 317).
- 2026-10-20 - Spider-Man 318: Arachnid feral run uses the regular run's arm pump (no raised claws), feral idle arms relaxed. Needs the lead's Play check.
- 2026-10-20 - Spider-Man T 318 quality pass: no grey opening (the set is preloaded and the opening holds black until it is in); the kicked target flies one ballistic arc and is towed on a web through the chase (no random curve); every swing web is raycast-validated on a real facade above him (no swinging from under buildings); per-shot Blender review strips; references per shot. Backups `*_pre318`. [Spider-Man](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Spider-Man.md). Needs Play. Ctrl+S, then Publish.
- 2026-10-21 - Spider-Man T v319: rebuilt from a clean sheet (owner rejected 316–318). New 26 s cinematic planned from traced references (Insomniac SM2 reveal, Marvel Rivals trailer) plus films from memory; one route down the avenue; automated geography check (webs on real surfaces above him, ballistic launches, no under/inside, cut continuity) passes; damage at 16.30. New modules SpiderData/Choreography/Stage/FX/Director319, routed first (316, 255 fallbacks). Backups `*_pre319`. [Spider-Man](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Spider-Man.md). Needs the lead's Play check. Ctrl+S, then Publish.
- 2026-10-21 - Spider-Man T 320: the billboard web-pin holds to the end of the scene (6 strands limbs-to-board with splats + a cocoon, opaque), the dark crack decal removed. Backup `SpiderFX319U_pre320`. Ctrl+S, then Publish.
- 2026-10-21 - Tutorial 321: first-time players are sent to the Training Grounds after the loading screen (replay: lobby TrainingPortal) for six server-checked steps (punch 5, moves X/C/V/G, 5-hit combo, parry the red dummy, dash, ultimate), then TUTORIAL COMPLETE, back to the lobby and an outlined arrow on PLAY. Not a match (no rounds, quests, score, charge or economy). Flag TutorialDone321 saved on the Economy profile. Zone lighting table for the Batcave in RS.SpiderCombat.Tutorial321. [Tutorial](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Tutorial.md). Backups `*_pre321`. Needs the lead's Play check. Ctrl+S, then Publish.
- 2026-10-21 - 322: the purchased Movement Animation Pack V1.1 (BZ1 Studios / Dylan Lee) is the default walk / run / sprint, converted into the game's own R6 clip data (`SpiderCombat.LocoPack322`; nothing uploaded). Runs re-timed so planted soles keep pace (8-10 % drift at sprint, was 42 %); the walk can't plant at 16 studs/s and is capped at 2 cycles/s. 110 heroes changed: 62 on the pure pack (weapon heroes keep their arms) and 48 stylised heroes rebased on the pack cycle with their own carriage layered on top. The Arachnid feral run is rebased too. The 30 fliers and Shadow are unchanged. Kill switch: LocoPack322 attribute `Enabled`. Backups `*_pre322`. [Movement pack 322](../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Movement%20pack%20322.md). Edit-mode only; needs the lead's Play check. Ctrl+S, then Publish.
- 2026-10-22 - 322r (owner after Play: "the running animation is terrible, add the running animations from the pack"): Run and Sprint are now BZ1's Stylized Run 1 and Run 2 exactly as authored: no re-timing, flight arc, pin or settle, and the hips follow the pack's own root motion. They play at the authored 1.5 cycles/s × clamp(speed/base, 0.85-1.35); base is 26 for Run and 40 for Sprint. Stylised heroes get the upper-body layer only (legs untouched). The feral run is rebuilt the same way. The fliers and Shadow are unchanged. Backups `*_pre322r`, plus disk copies in StudioBackups322. [Movement pack 322](../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Movement%20pack%20322.md#revision-322r-2026-10-22-runs-exactly-as-bz1-animated-them). Needs a Play look. Ctrl+S, then Publish.
- 2026-10-22 - 322s: the pack runs (shapes unchanged) are now time-scaled like Roblox's Animate: cycles/s = 1.5 × clamp(speed/base, 0.85-2), with base 16 for Run and the feral run and base 18 for Sprint. That gives 2.44/s at 26 studs/s and 3.0/s from 32 (Sprint is always at the 3.0/s cap). Walk unchanged. Backups `*_pre322s`, disk copies in StudioBackups322.
- 2026-10-22 - 322x (owner: "implement the exact running animation from the pack"):
  - Run and Sprint are BZ1's Stylized Run 1 and Run 2 as their own 40 keyframes, played at the authored 1.0× (1.5 cycles/s).
  - Nothing procedural is layered on the run: no twist, lean, bank, hip solve or arm easing, and CityDirectionalAnimation skips its joint smoothing.
  - Prop heroes, Gojo and the stylised heroes keep their own layers; the fliers and Shadow are unchanged.
  - Proof against the pack's Animator at 24 phases: at most 0.022° per joint and 0.0004 studs.
  - Backups `*_pre322x`, plus disk copies in StudioBackups322. [Movement pack 322](../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Movement%20pack%20322.md). Needs Play. Ctrl+S, then Publish.
- 2026-10-22 - 322r render and physics pass (Edit only, no scripts touched): 629 tiny props lost CastShadow (silhouette at most 4 studs²), 112 parts lost CanTouch (only the two tutorial portal triggers have Touched listeners), 1,336 non-colliding visuals lost CanQuery (all Hall of Justice meshes, and Metropolis props up to 12 studs), 1,328 inert MeshParts went to Box collision, and 847 small Kahndaq and Metropolis props went to RenderFidelity Automatic. The Batcave stays Persistent (the replay portal has no loading cover). Two stray unanchored imports, `workspace.B322_Water` and `B322_Shell`, were found at the origin. Manifest and revert: `StudioBackups322/render322_changes.json`. [Render and physics pass 322](../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Render%20and%20physics%20pass%20322.md). Needs the Play check. Ctrl+S, then Publish.
- 2026-10-23 - 323 Spider-Man T "The Last Train" built in Edit from the 323 prompt (composer, stage, FX, director, spec, 136 copied monorail parts). It is wired as SpiderDirector323, with kill switch `Spider323=false` on UltimateConfig101 (319 stays as the fallback) and backups `*_pre324d`. Edit probes and the remaining issues are in [06 Build log](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Spider-Man%20Ultimate%20323/06%20Build%20log.md). Needs Play. Ctrl+S, then Publish.
- 2026-10-24 - 324k Dexter Morgan upgrade installed in Edit (not saved).
  - New G, "Dark Passenger: Kill Room": lunge and plastic-wrap snare, a six-sheet plastic room drops, four knife cuts, a finishing thrust with a knockdown. The total is 46 raw, the same as before.
  - Blender props (knife, syringe, wrap, sheets, floor film, work lamp). Non-mesh VFX across the kit.
  - New module `RS.SpiderCombat.DexterG324`, kill switches `Enabled` / `KitFX` / `Props`. Backups `*_pre324k`.
  - Tested in Edit: server beats on a virtual clock, the engine-sampled poses, and the client cues on test rigs. [Upgrade 324](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/DexterMorgan/Upgrade%20324.md).
  - Needs the owner's Play-test. Ctrl+S, then Publish.
- 2026-10-24 - 324j: Goku and Invincible kit upgrade (animation + non-mesh VFX). New clips for every kit move (`GokuClips324`, `InvincibleClips324`, played by `HeroMotion324J` after Anim323; M1 contacts land on the CombatTiming324 windup), client effects `HeroFX324J` (particles, beams, trails only), server `Kit324J` turns their handlers' Neon visuals into cues (damage, timing, cooldowns unchanged; HeroPower323 still applies). Hooks in RosterMotion, FX135Client, Rework116, CombatFX090; backups `*_pre324j`. Kill switch: attributes `Enabled` / `Goku` / `Invincible` on `HeroMotion324J`. Edit-mode tests pass; Play untested. [Goku](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Goku/Upgrade%20324.md), [Invincible](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Invincible/Upgrade%20324.md). Ctrl+S, then Publish.
- 2026-10-24 - 324o: Goku Spirit Bomb was invisible in Play. Cause: five stray empty `ExpansionEffects089` folders saved in Workspace, so the client found an empty one instead of the runtime's. The client now draws the bomb on its own part (it follows the server carrier when it is streamed in, otherwise computes it), and the strays were removed. The Kamehameha is bigger: a soft glow volume, a helix swirl, crackle in the charge, muzzle rings, scorch along the path, shake and a big end blast; visuals only. Backups `*_pre324o`. [Goku 324](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Goku/Upgrade%20324.md). Ctrl+S, then Publish.
- 2026-10-24 - 324n Dexter kit rework installed in Edit (not saved).
  - **Moves:** M1 4th hit sedates; Q Stalk (dash + shadow fade); X M99 Jab (extender, Sedation stacks); C Evidence Slide (glass-slide projectile, read, floor tripwire); V The Code (counter that wraps the attacker); G Kill Room now hunts read or sedated targets.
  - **Budget:** 4.751 vs 4.784 raw dmg/s of cooldown. Knockdown is still G-only.
  - **Kill switch:** `Kit324n` on DexterG324. Backups `*_pre324n`.
  - **Tests:** server kit, poses and client cues pass in Edit. [Upgrade 324](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/DexterMorgan/Upgrade%20324.md#rework-324n-the-whole-kit-as-gameplay-2026-10-24).
  - Needs the owner's Play-test. Ctrl+S, then Publish.
- 2026-10-24 - 324p: Invincible rework with new moves: Sonic Clap (X), Viltrumite Barrage (C), Still Standing (V, counter / second wind), Ground Zero (G, grab, fly and slam, the only knockdown), Supersonic Burst (Q), and a new M1 chain; new hover clips and non-mesh VFX. Damage per cooldown cycle 98 % of before; knockdown stays G-only. Catalog entry behind `HeroMotion324J.Invincible324p` (false = the 324j kit). Backups `*_pre324p`. Edit stub tests pass; Play untested. [Invincible](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Invincible/Upgrade%20324.md). Ctrl+S, then Publish.
- 2026-10-24 - 324x: Darth Vader kit upgrade. C Saber Throw is Battlefront II style (flat spinning lit saber on a curved boomerang loop, hits on the way out and back, he walks and uses the Force while it flies, clean catch); X Force Choke reworked (claw-hand lift, victim kicks and clutches the throat, dark pressure at the throat and along the grip, near-clear "space bending" ripple layers, local grade/blur/FOV squeeze); G Debris Crush reworked (pieces tear up one by one, heavy orbit, draw-in, lunging Force thrust, camera punch). Damage and cooldowns unchanged; knockdown still G-only. V lane hits use AbilityAssist. Kill switch `Vader324x` on SpiderCombat.VaderMotion324x. Backups `*_pre324x`. Edit tests pass; Play untested. [Darth Vader](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Darth%20Vader.md#kit-upgrade-324x-2026-10-24). Ctrl+S, then Publish.
- 2026-10-24 - 324z: Flash ultimate fights and kicks rebuilt + revolving camera on the run (time-slice orbit 18.15-19.40, snap back to real time). New modules FlashDirector324/FlashChoreography324/FlashFX324 + ServerStorage.OnDemand310.Flash324Data; Cutscenes324 chain and AssetStreaming310 Data322 updated (backups *_pre324z). Kill switch: FlashDirector324 attribute Enabled=false plays v254. QA (live 254 -> 324): pops 76/8 -> 0/0, plants 42/59 -> 55/55, contacts 13/39 -> 48/48, kicks 1/5 -> 7/7, fight camera steps 27 -> 0; scale 2.0 contacts 0/39 -> 41/48. Edit only, not saved, needs the owner's Play check. [Build and QA](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Flash%20Ultimate%20324/02%20Build%20and%20QA.md).
- 2026-10-24: Battle Beast ultimate 324 "WORTHY ADVERSARY" (18 s clash in the sun, after the Thragg comic splash) planned with 8 chapter agents and 10 ledger agents (2,683 notes), built from the 323 engine and installed in Studio Edit (not saved); Edit harness: 0 pops, plants 13/13, both contacts at every target scale, kill switch BattleBeast324. Play test pending.


<!-- studio-practice-20261024 -->
2026-10-24: Added [Professional Studio Practice Expansion](../../90%20Research%20Archive/Campaigns/Studio%20Practice%20Expansion%202026-10-24/INDEX.md): 54 original studies across five tracks, professional source presentations and bounded sampled visual review. Added two native Claude Code skills and a local Blender evidence toolkit; 21 regression checks and a synthetic official fSpy import passed in Blender 4.4.3. fSpy portable app/importer installed, preferences backed up, existing add-ons preserved. No live-game changes or model-training claim. Literal full-vault doubling remains unfinished; actual totals and review modes are recorded.
<!-- /studio-practice-20261024 -->

- 2026-10-24 — Loading repair 325 installed and Play-tested in place 123183928199368: tracked lobby-first batches, safe Skip, visible-UI/current-character collection, all twelve statues built first and verified before reveal, deferred arena/ultimate warmup, retry and stale-generation/character cleanup. Warm Studio ready time roughly 9.2s baseline to 7.29s final (7.96s reveal), 413/413 required jobs, zero failed. Delayed immediate Skip, respawn, failure/retry, deduplication, map supersession and movement checks passed. Backups *_pre325Loading20261024. Cold client/device checks remain open. Returned to Edit; not saved or published. [Details](../../11%20UI%20and%20UX/SMASH%20Production/Loading%20screen.md).


<!-- studio-second-pass-20261024 -->
2026-10-24: Added [Studio Practice Second Pass](../../90%20Research%20Archive/Campaigns/Studio%20Practice%20Expansion%202026-10-24/Second%20Pass/INDEX.md): 72 studies, six official conference videos totaling1,023,670,639bytes, 48 new-video sample inspections, 56 samples from existing WingIt footage and three art stills. Added a diagnostic root-translation proposal helper and twelve-check rigid-six export/reimport lab. Fifteen lab renders were visually inspected; technical success does not mean approved animation. Native Claude evidence skill/docs extended. No live edits or new installs. Tenfold target remains unfinished.
<!-- /studio-second-pass-20261024 -->


<!-- professional-knowledge-library-20261024 -->
## 2026-10-24 — Professional Knowledge Library

Added [Professional Knowledge Library](../../90%20Research%20Archive/Campaigns/Professional%20Knowledge%20Library%202026-10-24/INDEX.md): 10,079 licensed references + 99 original studies/guides (10,178 substantive notes). Added genre/optimization curriculum, focused retrieval and native Claude skills. See [receipt](../../90%20Research%20Archive/Campaigns/Professional%20Knowledge%20Library%202026-10-24/Expansion%20receipt.md) and progress for final audit/test results. Imported pages were not individually manually studied; no live-game changes or runtime optimization claims.
<!-- /professional-knowledge-library-20261024 -->
- 2026-10-24: Claude (this account) caught up after a week away: read Owner preferences (BZ1 movement pack 322 default, Ricochet/Backstretch modes, directed production, loading repair 325, research libraries), Timeline 2026-10-18..24 and Open issues; resume list annotated (Flash254 and BB281 superseded by 324 builds).

<!-- tool-integration-research-20261024 -->
## Tool and integration research — 2026-10-24

Added [the tool research collection](../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md): 76 assessments with overlap grouping, 15 lane workflows and 6 operating guides. Verified Studio status/member access and LibMP readiness, local executable versions and two public documentation queries. Blender connection failed. No installations, account changes, runtime captures, publishing or live-game edits. See progress/audit for exact totals and limits.
<!-- /tool-integration-research-20261024 -->
- 2026-10-24: Spider-Man X replacement started (owner clip Ability Arena 'Inferno Charge' 0:05.38-0:07.40, minus fire): frames decoded and studied (every frame, cropped sheets), beat sheet + frames saved (91 Shared References/Reference Collections/Spider-Man X punch reference (Inferno Charge).md), contract Blender/Spider325X/CONTRACT.md; animation helper (caster + victim clips matched to the clip) and gameplay/VFX helper (server move, non-mesh air/dust VFX, Arachnid retired behind a kill switch) running. Fresh script snapshot in Blender/_audit/src (old one in src_old).
- 2026-10-24: Spider325X gameplay/VFX built on disk (server SpiderX325, client SpiderXFX325, 14 patches, installer/rollback, offline check PASS): Haymaker Charge 6+22 dmg, 0.63 s approved hold, 18-stud knockback, cooldown 14 pre-scale (15.4 s live; was 36 for the buff), kill switch Spider325X=false. Waiting on the clips before install.
- 2026-10-24: UniverseRounds: bot-only (AI) rounds now pick a random released map (CrossroadsCity/EgyptianVillage=Kahndaq) each round instead of keeping the current one; when the pick differs the map loads as for voted rounds. Backup UltimateBackups.UniverseRounds_pre326map. Parses; not Play-tested.
- 2026-10-24: Female heroes blocky again: FemaleBody151 FEMALE={} (no Woman CharacterMeshes) and FemaleBody181 slim shells off (Supergirl skirt/belt kept); existing characters clear on the next hero change/respawn. Backups UltimateBackups.FemaleBody151/181_pre326blocky. Parses; not Play-tested. GL head rework started (new Blender hair + domino mask with recessed white lenses, Blender/GL326Head).
- 2026-10-24: M1 post-combo lockout 1.6 -> 0.6 s (CombatTiming324 FinisherLockout and SpiderCombat old 5-hit path; backups *_pre326m1). Round length 240 -> 300 s (UniverseRounds; backup UniverseRounds_pre326time; Zombies unchanged). Both parse; not Play-tested. Batman post-grapple cape glide being built (Blender/Batman326Glide).
- 2026-10-24: Spider325X clips delivered (attack 2.02 s, victim 1.50 s, whiff 1.20 s; gates pass: 0 joint steps >30 outside strikes, slide <=0.05, 0 clipping >0.10, contact gap 0). Coordinator compare with the reference: lunge too upright / legs hanging -> sent back for 45-60 deg pitch + tucked trailing legs; gameplay patch being merged with the clips into one installer.
- 2026-10-24: Spider325X Haymaker Charge INSTALLED in Edit (10 scripts patched + SpiderX325/SpiderXFX325/SpiderClips325X created; backups *_pre325x; kill switch Spider325X=false). Play boot: modules load, no 325X errors. Move not yet cast in Play. Absolute Batman/Superman/Wonder Woman skins started (Figma templates + Blender pieces, references downloaded to References/absolute-dc-20261024; Blender/Absolute326/CONTRACT.md); GL hair switched to a real Roblox catalog hair per the new owner hair rule.
- 2026-10-24: Green Lantern hair = real catalog Brown Charmer Hair (376548738) in ServerStorage.RosterVisualTemplates.GL326Head; RosterWardrobe skips the old mesh hair (and the old mask once GL326_Mask is imported) and welds the kit to the head (backup UltimateBackups.RosterWardrobe_pre326gl). Test rig: hair sits on HairAttachment. New mask + recessed white lenses built (Blender/GL326Head/out/GL326_Head.fbx, v5 renders checked) - waiting on Studio import.
- 2026-10-24: Batman post-grapple cape glide (326g) INSTALLED in Edit: Q let-go with 14+ studs of air -> glide (sink ~-9, 42 studs/s, camera steer, 32 deg bank, dive to 64), ends on landing plant/Space/Q/6 s/wall/hit/action; server-validated (Batman only, 10+ studs, clamp 100, 6.6 s cap); new Glide326/Glide326Motion/BM326GlideClips; kill switch Glide326=false; backups *_pre326g. Scalloped bat-wing mesh (BM326_GlideWing.fbx, 3.6k tris) waiting on import (glide uses the normal cape until then). Not Play-tested.
- 2026-10-24: Absolute Wonder Woman skin candidate v4 built (Figma shirt/pants https://www.figma.com/design/HfoYTUGTSLa8jZ6PmsP5Pq, 20 Blender pieces 69k tris: plate + raised W, corset, belt, W-hem cloak hip + leg tails, boots, sigil, wraps, bracer, tiara, cosmetic greatsword; Blender/Absolute326/WonderWoman). Tattoo on her right arm per all references. Waiting on import + catalog hair/face.
- 2026-10-25: M1 post-combo lockout 0.6 -> 1.1 s (CombatTiming324 FinisherLockout + SpiderCombat old 5-hit path).
- 2026-10-25: Absolute Batman (23 pieces, 86k tris, Figma https://www.figma.com/design/5OA9kVCVaxvMziUASMlXhq) and Absolute Superman (9 pieces, Figma https://www.figma.com/design/twcewaQ0l2XVTbXNFqEclg) skin candidates built in Blender/Absolute326; renders checked against the covers. Skin326 module + installer being written; imports pending (need mouse).
- 2026-10-25: Batman 326g2 installed in Edit: higher grapple (anchor 34, release lift 24, best apex ~40 vs 28 studs), no release flip for Batman, glide only while holding Space (from any fall with ~11+ studs of air, 6 s per airtime, release Space folds), air effects (wind streaks, tip/edge ribbons, wisps, flecks, ground dust, wind sound), 7-panel cape-to-wing morph code (BM326WingRig). Backups *_pre326g2; rollback_326g2. Wing panel FBX + Absolute skins + GL mask imports still pending: computer-use access to Studio was denied.
- 2026-10-25: Spider325X v2 installed in Edit (install_325x2; backups *_pre325x2): high jump (HRP lifted along path, apex 6.5 at 0.42, ceiling clamp), 360 air spin, overhand haymaker from above at 0.62, slam 0.89, release 1.15; VFX retimed (trail through jump/spin, take-off dust ring). Feel pass (overlap, hip-shoulder coil, arcs, squash/stretch) in progress; new clips will replace SpiderClips325X only.
- 2026-10-25: Spider325X feel pass installed (SpiderClips325X replaced; backup SpiderClips325X_pre325x3): left spin matching the right haymaker, 55-63 deg hip-shoulder coil releasing to 0 at contact, successive joint breaking (legs > chest +0.02 > arms > head), springs on off-arm/head/legs, deeper anticipation, apex hang, 2-frame hit-stop, slam settle bounce. Server reads victimOffset from the module (updated).
- 2026-10-25: Battle Beast M1 hit sounds 'sledge'+'grounder' removed (Cues135F; backup Cues135F_pre326bb). Voice-line subtitles: pill background hidden, Arcade outline and stroke removed, speaker name plain white 'Name:' (VoiceLines214; backup VoiceLines214_pre326sub). Skins batch 2 built (KC Superman, Superman-Prime, GL Batman, OG Cap, OG Thor; Blender/Skins327; Figma https://www.figma.com/design/z8jX7afSanpor922D10mwo), import pending.
- 2026-10-25: Imported GL326_Head (mask + recessed lenses) and BM326_WingPanels in Studio (computer-use). GL mask in RosterVisualTemplates.GL326Head, temporary fit scale 1.14 at head offset (0,0.265,-0.807): reads from the front (white eyes inside), floats at 3/4/side because the real R6 head is bigger/flatter than the modelling proxy -> refit requested. Wing panels imported to Workspace.BM326_WingPanels (install_326g2 rerun pending).
- 2026-10-25: Batman wing panels installed (7 panels -> RS.SpiderCombat.Batman326Assets.Wing); cape-to-wing morph now has its geometry. Imported copies removed. Needs Play check (panel orientation; Rot326 attribute if turned).
- 2026-10-25: GL mask refit DONE. Measured the R6 head with near-ortho captures + 1-stud cube: a vertical cylinder about 1.19 studs across, front at z -0.60, rounded top edges. The v6 rounded-box remodel was wrong, so I rebuilt with build_v5_cylinder.py (mask back r 0.615, 0.04 thick, lenses recessed 0.023 behind the mask front). The imported FBX comes in mirrored front-to-back, so it needs a 180° yaw. GL326Head HeadOffsets: Mask CFrame.new(0,0.2192,-0.4731)*Angles(0,pi,0), size 1.1098x0.4797x0.3638; EyeLenses CFrame.new(0,0.2109,-0.5400)*Angles(0,pi,0), size 0.7901x0.2059x0.1556, pure white. Checked on a fresh RosterWardrobe rig from the front, both 3/4 sides and the side: the mask hugs the face, the white eyes sit in the openings under the rim, and the face-decal eyes are covered. Backup: UltimateBackups.GL326Head_pre326v6. The v6 files are in Blender/GL326Head/out_v6.
- 2026-10-25: Skins batch 2 detail pass returned. OG Cap's striped heater shield is modelled and held on the left arm (7 pieces, replacesHeld VibraniumShield116Held). Figma panels are shaded, and there are more 3D suit pieces per skin. Import pending.
- 2026-10-25: Skins batch 2 INSTALLED, staff/owner only (RELEASE_PUBLIC=false): KingdomComeSuperman327, SupermanPrime327, GreenLanternBatman327, OGCaptainAmerica327, OGThor327.
  - Installer: Blender/Skins327/game/install_327s.luau. New ServerScriptService.Skin327 and ServerStorage.SkinTemplates327. UniverseRounds patched (backup UltimateBackups.UniverseRounds_pre327s). Undo with rollback_327s.luau.
  - Textures uploaded; ids in Blender/Skins327/image_ids.json.
  - Hairs (real catalog):
    - Pal Hair 63690008, recoloured black (KC) and gold (Prime, matching the golden reference).
    - Straight Blonde Hair 376526888 (Thor).
  - OG Cap: the striped heater shield is on his left arm and the round held shield is hidden while the skin is worn. The dry-run test confirmed it hides and restores.
  - Thor: helmet raised to Offset (0,0.70,0.01) and shortened to 0.8× height, because the brim covered his eyes. Wings at y 1.088.
  - Hair recolours and the Thor helmet change are template-only edits. Re-running install_327s would undo them.
  - Smoke test passed for all 5. Checked from the front in Edit. Needs a Play check: capes swinging, Thor's wristband/boot-stripe axis warnings, Cap shield throw.
- 2026-10-25: Absolute trio v7 detail pass returned. Each skin got more 3D armour and a more detailed Figma template:
  - Batman: 27 pieces, adding cowl seams and cape tethers.
  - Superman: 18 pieces, adding chest and ab plates, gauntlets and boot armour on the limbs.
  - Wonder Woman: 28 pieces, adding plate trim, corset plate and a layered cloak. The arm/leg panel swap is fixed.
  - install_326s regenerated (old copy saved as install_326s.pre_v7.luau). Textures uploaded and filled in (Blender/Absolute326/image_ids.json).
  - Catalog hair chosen: Superman Pal Hair 63690008; Wonder Woman Belle Of Belfast Long Hair 2956239660. Both get recoloured black after install.
  - Studio import is paused while the owner plays Roblox.
- 2026-10-25: Owner rejected the GL Batman and OG Cap looks; the shield face showed no stripes. Cause: the FBX importer turns meshes front-to-back (the GL mask proved it). Rotated all 97 Skins327 template pieces 180° about their own Y axis (backup UltimateBackups.SkinTemplates327_preYaw180). YAW=180 is set in install_327s and install_326s. NOT visually verified yet: Studio's 3D viewport wasn't rendering while the owner played.
- 2026-10-25: Superman-Prime gold glare effects (owner request), all non-mesh and in the SupermanPrime327 template, so they come and go with the skin:
  - glint ParticleEmitters (built-in sparkles texture) on the chest shell, delts, cape shoulders, cape and hair;
  - a periodic 1.5-stud glare flash on the emblem;
  - a warm gold PointLight (range 9);
  - suit shells changed to Metal with reflectance 0.12.
  - Backup UltimateBackups.SupermanPrime327_preGold. Play-mode visual check pending (viewport not rendering).
- 2026-10-25: Owner UI feedback (no "AI-look" rounded-rect thin-stroke borders) recorded in Owner preferences. A Figma redesign helper and a catalog-hair helper are running.
- 2026-10-25: The owner said the 327 skins look terrible ("the other Claude did so much better"). He pointed to the lantern skins (Yellow Lantern Batman, White Lantern Superman, the Corps suits) as perfect. Studied them in Play: they keep the hero's own base costume (cowl, jaw, cape, hair), keep the slim blocky R6 body, print a bold flat comic suit (Figma clothing or a decal panel), and add only thin fabric panels, a belt, boots, gauntlets and a ring. No bulky limb shells. Rule recorded in Owner preferences.
- 2026-10-25: Green Lantern Batman REBUILT as a green twin of YellowBatman099:
  - New module SSS.GreenBatman327, built from the Yellow source with a green palette. New decals: chest panel rbxassetid://137503505942722 and ring insignia rbxassetid://128716269697656. Made with Blender/GreenBatman327/make_tex.py: shapes only, GL symbol, no text.
  - SSS.LanternBatman327 is a dispatcher so SpiderCombat's constructs, impact bursts and cable come out green or yellow by skin.
  - Skin089 has a GreenLanternBatman327 definition and branch. Skin327.Apply skips that id.
  - Backups: UltimateBackups.SpiderCombat/Skin089/Skin327_pre327gb. YellowBatman099 is untouched.
  - Checked in Play side by side with Yellow Lantern Batman (Blender/GreenBatman327/play_check_vs_yellow.jpg). Matches its style.
- 2026-10-25: UI327 "Inked Plate" applied (owner: no AI-look rounded thin-stroke borders). Figma: https://www.figma.com/design/02l9Sr8S0tPzYhpu48PXvF (board 3:421).
  - The shared kit ReplicatedStorage.SpiderCombat.Arcade310 is patched (plate() added; A.chip, A.panel and A.button pill restyled). Backup UltimateBackups.Arcade310_preui327; undo with Blender/UI327/rollback_ui327.luau.
  - New style: square plates, an uneven heavy ink edge, a cut corner, a solid colour tab or slash or top band instead of the outline, halftone (rbxassetid://116829463457407) and a soft shadow. Brackets and circuit traces are opt-in.
  - Every chip, panel and pill made with the kit changes.
  - Play check: the hero filter buttons show the new plates. The shop VIP and Mega Pack cards weren't captured (the page didn't render when forced open by script).
  - Not covered: hero cards' rounded borders, the rarity strip outline, the window frame and large glowing buttons.
- 2026-10-25: Skins rebuilt LANTERN-STYLE (owner method).
  - **Skins:** KingdomComeSuperman327, SupermanPrime327, OGCaptainAmerica327, OGThor327, plus a new Absolute trio as AbsoluteBatman327, AbsoluteSuperman327 and AbsoluteWonderWoman327, replacing the never-installed Absolute326 shells.
  - **Skin327 lantern mode:** a template attribute Lantern327 plus a per-id LANTERN rule table. The hero's base costume stays on (hair, cape, cowl, held gear); rules hide or recolour base parts by Parent/Name and height. The suit is Figma-designed Shirt/Pants (Blender/Lantern327, Figma https://www.figma.com/design/7c6DsXdpOLN2k8oWdybbyu).
  - **Signature props kept:** Cap's helmet, goggles, chin strap and striped heater shield (round shield hidden); Thor's winged helmet and catalog blond hair. All shell pieces were removed.
  - **Superman-Prime:** gold hair and cape (Metal), gold body glints, a chest glare and a warm light, via goldFX in Skin327.
  - **Backups:** UltimateBackups.Skin327_preLantern and SkinTemplates327_preLantern.
  - **Checked in Play** using the shop previews built through the real dressing path (Blender/Lantern327/_play_checks/). The Absolute trio is staff-only like the rest.

<!-- studio-mastery-eight-hours-20261025 -->
2026-10-25: Started the owner-requested eight-hour studio mastery research campaign. Added directed-motion, engineering and player-production studies plus fresh visual evidence;5 studio videos saved and sampled. Offline authority-ledger tests passed48/48. No live-game edits, installs or claimed Claude model training. [Campaign and progress](../../90%20Research%20Archive/Campaigns/Studio%20Mastery%20Campaign%202026-10-25/INDEX.md).

<!-- studio-mastery-session002 -->
2026-10-25: Studio mastery session002 added35 applied studies across direction, R6, engineering, genres and reference-accurate modeling. Three additional publisher videos saved and sampled; Wolverine file reused. Executed3 Blender silhouette counterexample assertions and38 isolated camera-math checks. No live-game edits, installs, continuous playback or audio review. [Campaign](../../90%20Research%20Archive/Campaigns/Studio%20Mastery%20Campaign%202026-10-25/INDEX.md).

<!-- studio-mastery-session003 -->
2026-10-25: Studio mastery session003 added 28 applied studies across action direction, R6 contact, nonmesh formation, optimization diagnostics, player experience and character identity. New official Kukkiwon and creator Eric Jacobus videos sampled; existing official Shang-Chi footage reused. Close samples separate extension, retraction and placement. Offline diagnostic cases remain separate from live-engine evidence. [Campaign](../../90%20Research%20Archive/Campaigns/Studio%20Mastery%20Campaign%202026-10-25/INDEX.md).

<!-- studio-mastery-session004 -->
2026-10-25: Studio mastery session004 added finished Forge community-preview studies, official character/action footage, source-specific direction and map-design research. Root measured near-white captured area in one release excerpt; this is not GPU or safety certification. Background Blender export/import experiments exposed subframe and timebase false passes. No live-game edits or installs. [Campaign](../../90%20Research%20Archive/Campaigns/Studio%20Mastery%20Campaign%202026-10-25/INDEX.md).

<!-- studio-mastery-session005 -->
2026-10-25: Studio mastery session005 added Nimona creator boards, Capcom character direction, cinematic sound-source research, UI/audio/genre studies and isolated Eclipse-Blender source-function diagnostics. Root deepened the existing BONES lighting reference, removed a redundant download after matching compressed video streams, and calculated a four-Beam ring proposal. No live-game changes, installs or model-weight training. [Campaign](../../90%20Research%20Archive/Campaigns/Studio%20Mastery%20Campaign%202026-10-25/INDEX.md).

<!-- studio-mastery-session006 -->
2026-10-25: Studio mastery session006 adds primary fight-production and character references, rigid contact diagnostics, networking/contact/physics studies, cooperation and production decisions, plus five original modeling/material studies. Root inspected five controlled Blender renders and revisited Sony effect layers with eight new nominal source times. No live-game edits or installations. [Campaign](../../90%20Research%20Archive/Campaigns/Studio%20Mastery%20Campaign%202026-10-25/INDEX.md).

<!-- studio-mastery-session007 -->
2026-10-25: Studio mastery session007 adds THE LINE creator-breakdown/finished-film comparison studies, map and QA production guidance, persistence/recovery/toolchain studies and six focused nonmesh VFX notes. Root inspected one official atlas and produced a geometric projection diagram; no effect was imported or previewed in Studio. Existing finished footage reused. [Campaign](../../90%20Research%20Archive/Campaigns/Studio%20Mastery%20Campaign%202026-10-25/INDEX.md).

<!-- studio-mastery-session008 -->
2026-10-25: Studio mastery session008 adds official Street Fighter combat/guide studies, Larfleeze publisher-still analysis, reused Omni-Man reaction/staging samples, camera/lifecycle/profiling studies and UI/audio/control-feedback research. No live-game changes. [Campaign](../../90%20Research%20Archive/Campaigns/Studio%20Mastery%20Campaign%202026-10-25/INDEX.md).
- 2026-10-25 (night): Owner asked Claude to continue the massive overnight research push (AAA expertise in every category, most weight on animation, plus a long tools/plugins expansion). Started [Claude Research Campaign 2026-10-25](../../90%20Research%20Archive/Campaigns/Claude%20Research%20Campaign%202026-10-25/INDEX.md) with 6 parallel tracks:
  - A: R6 combat animation
  - B: acting, locomotion and cinematic motion
  - C: tools, plugins and integrations
  - D: non-mesh VFX
  - E: skins, clothing, hair and UI craft
  - F: prompting, review and studio production
  It complements ChatGPT's Studio Mastery Campaign, which stood at about 226 of 480 minutes.
- 2026-10-25: Research Track F (prompting, self-review, studio production) written: 42 notes + INDEX in [Track F](../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/INDEX.md), built from the four 2026-10-24/25 rejections (shell skins and basic hair, misread Haymaker clip, AI-look UI, mirrored import). Files only; no Studio or Blender changes. Checklists and prompts are untested on real deliveries.
- 2026-10-25: Research Track E (skins, classic clothing, catalog hair, accessories, game-UI craft) written: 44 notes + INDEX in [Track E](../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/INDEX.md). Built from the owner's lantern-vs-shell skin verdict, the hair-quality and anti-AI-look UI rules, the batch-2 reference images and the lantern/327 captures. Includes a skin brief template, a Figma clothing shading recipe, an anti-AI-look UI checklist, a catalog hair guide, replacement specs for the VIP pill/tag, Mega Pack card and ALL HEROES/CUTSCENE buttons, and a prompt pack. Files only; no Studio, Blender or Figma changes.
- 2026-10-25: Research Track D (spatial non-mesh VFX craft) written: 41 notes + INDEX in [Track D](../../03%20VFX/Claude%20Research/Nonmesh%20VFX%20Craft/INDEX.md). Covers AAA principles (League style guide, VFX Apprentice, realtimevfx critique), anime impact, smoke and debris, a Roblox engine atlas, 11 worked recipes with exact property values and timings (including Prime gold glare and the GL aura), and a Claude prompt/self-review pack. Files only; no Studio, Blender or Forge changes. Recipes are untested. The web-search budget ran out, so community battlegrounds tutorials are still a gap.
- 2026-10-25 (night): Campaign track B finished: 40 notes on acting, locomotion and cutscene motion. No footage viewed; R6 numbers untested.
- 2026-10-25 (night): Campaign track C finished: 49 tool notes, a Top 15 plan and a do-not-add list. Nothing was installed.
- 2026-10-25 (night): Campaign track A finished: 43 notes + INDEX in [Track A](../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/INDEX.md). Covers R6 combat animation: Roblox animation APIs, Smash/SF/Tekken frame data and hitstop, R6 joint and foot-drift geometry, eight 60 fps pose ledgers and a prompt/rubric pack. Files only. No footage viewed; poses are unrendered proposals. The search limit left Reddit, YouTube and battlegrounds footage as gaps.
- 2026-10-25 (wave 2): Campaign track H finished: 66 notes + INDEX (about 37,600 words) in [Track H](../../02%20R6%20Animation/Claude%20Research/Roblox%20Animation%20Community/INDEX.md). It harvests Roblox animation community technique from about 140 DevForum threads and about 50 YouTube description pages, checked against Roblox docs and staff announcements. Includes playback contracts (per-joint priority weight-sum rule, fades, markers), the PoseEasingDirection/legacy Cubic flip, a 21-pattern critique library, an R6 recipe catalog (8 detailed + 12 short), Moon/Eclipse feature maps and a prompt pack. Records 2026 platform changes for R6: the US 18+ DevEx R15 requirement and AJU Phase 3. Files only. No video watched, Reddit unreachable, all values untested.
- 2026-10-25 (wave 2): Campaign track L finished: 71 notes + INDEX in [Track L](../../07%20Game%20Design%20and%20Combat/Claude%20Research/Design%20Balance%20LiveOps/INDEX.md) on fighter balance (Sirlin, Riot, Blizzard, Smash mechanics), FFA metrics, Roblox discovery/retention/analytics, Creator Rewards and DevEx, ethical monetisation and paid-random-item rules, events, cadence and Discord. Includes a balance spreadsheet template, a 12-week live-ops calendar and a prompt pack. Research only; nothing changed in Studio.
- 2026-10-25 (wave 2): Campaign track G finished: 69 notes + INDEX in [Track G](../../07%20Game%20Design%20and%20Combat/Claude%20Research/Battlegrounds%20Genre/INDEX.md) on the battlegrounds genre (TSB, JJS, HBG, UBG, Deepwoken, Blox Fruits PvP, two new entrants). It has nine comparison matrices, per-mechanic deep dives, adopt/avoid lists, a G-only reconciliation, a proposed tuning sheet and design/review prompt packs. Sources: Fandom wikis via the MediaWiki API, official patch logs on those wikis, press guides, Roblox games/votes/badges/game-pass API data (2026-10-25) and four DevForum leads. No footage watched, no game played, Reddit unreachable; all numbers are claims to measure, and every proposal needs owner approval. Files only.
- 2026-10-25 (wave 2): Campaign track K finished: 69 notes + INDEX (about 39,000 words) in [Track K](../../08%20Scripting%20and%20APIs/Claude%20Research/Combat%20Systems%20Engineering/INDEX.md) on combat systems engineering. It covers hitbox queries, Roblox's server authority beta, capped rewind, remote delivery guarantees, token-bucket limits, a combat state machine reference, knockback ownership, R6 ragdoll, animation sync, data-driven moves with a lint for owner rules, a Studio test harness and network matrix, an exploit checklist and a Claude prompt pack. It also audits the exported SpiderCombat M1 path (the export is older than the current tuning). Nothing in the game changed; all Luau sketches are untested.
- 2026-10-25 (wave 2): Campaign track N finished: 71 notes + INDEX in [Track N](../../06%20Maps%20and%20Worlds/Claude%20Research/Arena%20Maps%20Lighting/INDEX.md) on arena maps, lighting and art direction. Covers arena size per fighter, an R6 metrics grid (JumpPower 64, so the apex is about 10.4 studs), camera clearance, spawns, edges, hazards, a camping audit, Smash/Brawlhalla/Injustice/Valorant/Halo lessons, and style cards for Metropolis, Gotham, Kahndaq, Watchtower and Themyscira. The Roblox lighting deep dive includes Unified Lighting (2025), light range 120 (2025-09) and Expanded Terrain, and optimisation covers instancing, Persistent vs streaming, and SLIM (which excludes R6). Also seven exact lighting/layout recipes, a read-only lighting audit script, a map review checklist and a prompt pack. Files only; no Studio changes. Values are untested proposals, no footage was watched, and battlegrounds map data remains a gap.
- 2026-10-25 (wave 2): Campaign track M finished: 76 notes + INDEX in [Track M](../../12%20Audio%20and%20Voice/Claude%20Research/Combat%20Audio%20Voice/INDEX.md) on combat audio, SFX and voice direction. Covers impact layering and weight tiers matched to hitstop, whooshes, charge-ups, G ultimate arcs, UI and music (adaptive layers, Play(atTime) scheduling), mix buses, threat weighting, HDR, LUFS targets, Roblox audio APIs, permissions and upload limits, licensing and AI tools (including an ElevenLabs voice-clone policy risk for the owner to weigh). It also contains measured evidence: the loudness of 290 local VO files (hero-vo ranges from -34.9 to -13.9 LUFS) and a static audit of the 2026-10-22 save (legacy Sounds only, no effects/music volume sliders, real HeroVoice200 values). New tool: `Tools/Audio/lufs_measure.py`. Files only. Nothing changed in Studio and no audio was listened to.
- 2026-10-25 (wave 2): Campaign track I finished: 63 notes + INDEX (about 51,000 words) in [Track I](../../04%20Characters%20and%20Pop%20Culture/Claude%20Research/Hero%20Combat%20Identity/INDEX.md) on hero combat identity. It has 42 hero packets (MK, DC, Marvel, anime, games and Star Wars heroes without deep combat notes), each covering source moves, stance, M1/X/C/V/G/RMB feel under current rules, an R6 pose ledger, a non-mesh VFX palette, counterplay and original G beats. Also nine method notes (rules as kit constraints, fighting-game translation with frame data, a control-denial audit of hero-note moves, archetypes, M1 families, colour collisions, pose notation, counterplay grammar, a cutscene template), nine family comparisons, a 42-row roster matrix and a hero-kit prompt. Sources: dc.com, Fandom/SmashWiki pages via their APIs, Ultimate Frame Data, Dustloop and Dashfight; SuperCombo was bot-blocked and no footage was watched. Files only; nothing changed in Studio.
- 2026-10-25 (wave 2): Campaign track P finished: 70 notes + INDEX in [Track P](../../13%20Tools%20and%20Plugins/Claude%20Research/Tools%20Automation%20Recipes/INDEX.md), a set of tool automation recipes. It covers official Studio MCP recipes (preflight, execute_luau safety and probes, Client/Server Play testing, StudioTestService, VirtualInput, StudioCaptureService, streaming capture gotchas, SceneAnalysisService, the Studio CLI RunScript), the installer pattern, Rokit/Rojo syncback/selene/StyLua/Lune/Wally/luau-lsp, Open Cloud (exact endpoints and scopes from the OpenAPI file, Luau Execution, publishing to a test place only, assets, DataStores, messaging), GitHub Actions, headless Blender, Figma Plugin API and Pillow pipelines. It also has a 19-loop verification library, a failure catalogue, receipts, approval gates and a prompt pack. Local tests were run in the scratchpad only: rojo build/sourcemap/syncback, selene over the 1167-file snapshot (60 errors, 117,704 warnings; a likely SpiderCombat `wall` bug), a limits audit (Cues135D and UniverseMenu at about 187/200 locals), the Pillow tools on Skins327 textures, and a mocked Open Cloud client. The tested scripts were saved to `Tools/Automation/` (imgtools, limits_audit, oc). Files only; Studio, Blender and Figma weren't touched and nothing was installed. 5 web searches.
- 2026-10-25 (wave 2): Campaign track O finished: 74 notes + INDEX (about 47,000 words) in [Track O](../../05%20Models%20and%20Materials/Claude%20Research/Stylized%20Modeling%20Texturing/INDEX.md) on stylised low-poly modelling and texturing for Roblox. Roblox Creator Docs, the Blender manual/API and Valve's two Dota 2 art guides were read in full; Polycount wiki pages, 80.lv interviews and Blizzard/Riot/Epic secondary sources were used as labelled. Findings: Roblox's per-mesh cap is now 20,000 triangles (house 10k kept); the vault rule, props_lib.export() and Roblox docs disagree on FBX settings (169 calls surveyed), with a test matrix proposed to settle the 100x/180° import fixes; Reimport is unused; the OG Cap heater shield ships as about 7 MeshParts. Deliverables: export checklist, reference-matching protocol, 13 asset recipes, review rubric, MCP prompt pack and draft scripts (only a Pillow composite was run). No Studio, Blender or game changes.
- 2026-10-25 (wave 2): Campaign track J finished: 68 notes + INDEX (about 49,000 words) plus 15 measured contact sheets in [Track J](../../01%20Cutscenes/Claude%20Research/Cinematography%20Trailers/INDEX.md) on cinematography, trailers and cutscene shot design. It covers R6 shot sizes in studs, a Roblox FOV-to-lens table, axis, cutting and transitions; anime impact frames and shake; and shot-by-shot supers measured from vault media (Injustice 2 Flash and Dr. Fate, Tekken 8 Rage Art), plus MK11 and Guilty Gear systems. Trailers get Derek Lieu practice and the Roblox video-thumbnail policy (no voice-over or lyrics). Camera scripting covers time-sampled tracks, a Catmull-Rom spline, SmoothDamp, priority, handback and cleanup. Deliverables: a 32-pattern library, three 40-second shot lists (Black Panther, Doctor Strange, Hulk), a trailer template, a rubric and a prompt pack. Sampled stills only: no continuous viewing, no audio, no Studio or game changes.
- 2026-10-25: Claude Research Campaign wave 2 finished (tracks G–P). Total 975 files, about 621k words. Owner decisions and live-code checks are in Open issues.
- 2026-10-25: Started **H328 Pumpkin Hollow** (owner: huge, ultra-detailed Halloween trick-or-treat neighbourhood, custom Figma skybox, references, subagents on everything, graders).
  - Search index rebuilt (37,705 notes) and used to retrieve the Track N and O map and modelling knowledge.
  - References: 30 Commons photos and 18 stylised thumbnails in `06 Maps and Worlds/References/halloween-neighborhood-20261025`.
  - Site plan in `Blender/Halloween328/Plan` (about 504k studs², about 3.8× Metropolis, 21 houses, mansion, chapel, barn, cemetery, park, corn maze).
  - Master brief: [Pumpkin Hollow](../../06%20Maps%20and%20Worlds/SMASH%20Maps/Pumpkin%20Hollow/00%20Pumpkin%20Hollow%20H328%20-%20master%20brief.md).
  - Builders dispatched: Ground, HousesA (HA1–3), HousesA2 (HA4–6), HousesB (HB1–3), HousesB2 (HB4–6), Mansion, Figma skybox, Decor, StreetKit.
  - Studio was reopened (it had closed); today's earlier changes were confirmed saved. MapOffset slot (0,0,6000) is confirmed empty.
- 2026-10-25 Pumpkin Hollow (H328) Figma skybox finished, as files only (nothing uploaded, Studio not touched).
  - Figma: https://www.figma.com/design/JlESsF8llZ2jMzNiFjTqfB (painting frame `Pano 4096x2048 (equirect)`).
  - Files in `Blender/Halloween328/Figma/Skybox/`: panorama, 6 faces, previews, seam check, README (axis table and Sky settings), SELF_GRADE (8.5/10).
  - Sky settings: CelestialBodiesShown=false, StarCount=0, SkyboxOrientation=(0,0,0). The painted moon is at +X (east), 18 degrees up, behind the mansion.
- 2026-10-25 Pumpkin Hollow (H328) Figma flat art finished, as files only (nothing uploaded, Studio and Blender not touched).
  - Figma: https://www.figma.com/design/bxukzwaqjkSxE4OSOSYfVT ("Smash Universe - Pumpkin Hollow Flat Art", 5 pages, about 5,080 layers, 0 TEXT nodes, no generate_image).
  - 43 PNGs in `Blender/Halloween328/Figma/FlatArt/out/`: 16 window interior cards, 4 lancet stained-glass windows, 6 pictogram stall boards, a tiling bunting strip, a carving poster, a garage monster face, 4 leaf decals, a chalk hopscotch (no digits), 2 puddle sheens, and tintable particle sprites (fog, mote, 3 leaves, bat and flame 2x2 flipbooks).
  - Alpha is recovered by black/white difference matting (`src/crop_export.py`). README (uses and sizes), contact sheet, SELF_GRADE 8.5/10.
  - Added later the same day (owner: rare ghosts drifting past lit windows): `out/particles/ghost_pass_A_512.png`, `ghost_pass_B_512.png` and `ghost_peek_512.png`. They are tintable (#CFFFE8) and have edge alpha 0. Flickering window lights are a runtime brightness animation (see the README). No new art was needed for them.
- 2026-10-25: Place cleanup (owner: free memory, faster loading). Removed:
  - 1,085 old backups plus 9 unreferenced ServerStorage items;
  - 6 duplicate VFX Forge caches in workspace.Terrain (about 1,000 client-downloaded instances).
  ServerStorage script source went 112.6 → 54.3 MB. All removed sources were exported to StudioBackups1026_cleanup, and today's backups were kept. [Place cleanup](../../10%20Optimization%20and%20QA/SMASH%20Production/Place%20cleanup%202026-10-25.md). Unsaved: the owner saves.
- 2026-10-25: Pumpkin Hollow H328 review loop. HousesA2 r2 FAIL (6.8/6.5/6.9: 'I'-shaped windows, unlit sunroom, open gable collision). Ground r2 FAIL 6.8 (far-ring leaf patches, budget). Decor FAIL 7.2 (TombBones reads as an X, 690k-triangle budget). Fix lists sent. The mansion pad, gate and V2 are recorded in layout.json.
- 2026-10-25: Pumpkin Hollow review round: HousesA r2, HousesB r2, HousesB2 r3, StreetKit r3, Mansion r2, ChapelBarn r2 and CemeteryPark r1 all FAIL; fix lists sent. Lead rulings: Landmarks budget split 60k/70k, ChapelBarn stone becomes the shared Stone, chapel steeple to (-150,-248), spawn (60,250)→(60,268), mansion height 97 accepted, crookedness 5–12%, collision must follow the mesh, and the collision box convention is documented in BUILDER_COMMON §12.
- 2026-10-25: Pumpkin Hollow window FX requested by the owner (some lit windows flicker; ghosts rarely drift past windows). Scripts written in Blender/Halloween328/Integrate/lua/window_fx*.lua(u) and they compile; ghost sprites commissioned from Figma; builders asked for window anchors.
- 2026-10-25: window ghosts changed to dark silhouettes (owner correction). Review loop capped (final round, accept at 7.5 or above with no blocker). Studio staging shell created: ServerStorage.Staging328.PumpkinHollow (MapOffset 0,0,6000, metadata, 8 spawns with SnapToGround, empty group folders); not in UniverseMaps or the vote yet. HousesA2 r4 delivered and in final review.
- 2026-10-25: Imported the owner's download "Top G Vault" (top-g-vault-main.zip, TDOD) as a library at [90 Research Archive/Campaigns/Top G Vault 2026-10-25](../../90%20Research%20Archive/Campaigns/Top%20G%20Vault%202026-10-25/INDEX.md): 5,835 files (3,981 notes, 1,514 catalog PNGs), `.obsidian/` (including the Top G Graph Music plugin) and `.gitignore` excluded. 20 vault-root links rewritten as relative links; the safety scan found no injection aimed at agents. Labelled "imported community reference, not tested in SMASH", with SMASH-rule conflicts listed. knowledge.py now labels these notes imported-community-reference; the index was rebuilt (41,691 notes). No game, Studio or Blender changes.
- 2026-10-25: Avengers Tower Christmas X329 pre-production (research and brief only, nothing built). Brief: [X329 master brief](../../06%20Maps%20and%20Worlds/SMASH%20Maps/Avengers%20Tower%20Christmas/00%20Avengers%20Tower%20Christmas%20-%20master%20brief.md). 41 references viewed and filed in 06 Maps and Worlds/References/avengers-tower-christmas-20261025 with SOURCES.md. Plan draft in Blender/AvengersXmas329/Plan (layout.json, plan_top.png). Concept: podium sky-plaza, tree at the centre, the tower behind it, glass lounge, terraces at +12, playable Quinjet pad at +34. Budget 1.51M tris / 1,520 MeshParts over 6 builder groups plus Figma. Eight owner decisions are open.
- 2026-10-25: Pumpkin Hollow integration started (owner: 'go now'). Snapshot in Integrate/snapshot_v1. Merged group FBX files are imported in a scratch Studio (temp H328Import.rbxlx); ids in Integrate/ids. Built in ServerStorage.Staging328.PumpkinHollow with lua/build_visual_h328.lua (core tier): Ground 110, StreetKit 418, CemeteryPark 266, Nature 511 MeshParts, 0 fails apart from cross-group Decor pumpkin piles pending the Decor ids. Accepted: StreetKit 7.9, CemeteryPark 7.5, Nature 7.5 (fence fixed), HousesA2 (waived at 7.3–7.4, no blockers), HB2 7.6. Pending quick fixes: Ground collision boxes, HousesA 'Y' arch bars, Mansion collision and stone balls; final checks on Decor, ChapelBarn and HousesB2.
- 2026-10-25: **Pumpkin Hollow is integrated and playable (staff-only).** ServerStorage.UniverseMaps.PumpkinHollow (MapOffset 0,0,6000, about 6,900 parts).
  - **Built:** Ground, StreetKit, CemeteryPark, Nature, all 21 houses (HousesA/A2/B/B2), the Mansion, Chapel/Barn and collision for every group. Decor is still to come (its import needs the mouse).
  - **Registered in:** UniverseRounds (map list, night look, edge 395), ReleaseMaps192, ArenaBotService (380), UniverseMenu, MapVote208 and WatchtowerEnvironment095 (Figma night skybox, Brightness 2.2, Ambient 118,108,160, Exposure .75, fog). Each has a `*_pre328map` backup in UltimateBackups. Release192 is not changed, so the map is staff-only until the owner releases it.
  - **Lighting:** 11 street-lamp PointLights (4 with shadows) and 21 porch lights.
  - **Window glass and glow:** glass warmed so the glow reads amber, not green; glow cards are mostly amber with a few purple and green.
  - **Backdrop:** treeline cards darkened to silhouettes.
  - **Window FX:** 170 panels, with silhouette ghosts uploaded (PumpkinWindowFX328 LocalScript).
  - **Play test:** spawn and 10 drop points all stand on ground; window FX runs on the client; server back to about 60 fps after load.
  - **Lighting incident:** the edit-mode night preview's task.delay restore never fired. Lobby lighting was restored by hand to 14.5 / Brightness 3 / Metropolis ambient and atmosphere with a default Sky, but the original lobby Sky object was lost and its exact textures are unknown.
- 2026-10-25: Imported the 94 Roblox Brain knowledge notes into 90 Research Archive/Campaigns/Roblox Brain 2026-10-25 and indexed them for search. The plugin's MCP server and skill were not installed, because they share tips with an outside server by default and the skill says not to tell the user.
- 2026-10-25: Pumpkin Hollow Decor imported and built: 398 pieces including extras on the 4 showcase lots, plus the CemeteryPark pumpkin piles and cobweb alpha. The map is complete in UniverseMaps (all 11 groups). A missed click put an Admin Abuse Toolbox model up for insertion in the scratch Studio; it was cancelled and confirmed not inserted. The owner was told to install the Roblox Brain plugin himself (third-party code).
- 2026-10-25: Pumpkin Hollow decor placement check. A raycast auto-grounding pass wrongly lifted 128 decor instances: visual MeshParts use CollisionFidelity Box, so rays hit bounding boxes. Every decor piece was restored exactly from build/Decor.json. A visual check of 7 lots (S-6, N-114, N116, C2, S116 and others) found one real fault, the InflateCat floating in front of the N116 porch, now moved onto the porch roof (via house roof collision). Lesson: never raycast against Box-fidelity visual meshes; use the collision proxies.
- 2026-10-25: UI327 regression fix (owner: 'buttons way too big'). Inked-plate fill-size children and the outside shadow strips made AutomaticSize panels (the ability-feedback notice, tooltips) grow every layout pass into a giant empty panel. Arcade310 plate(): self-sizing objects now get no plate children and keep a solid INK face; the check also runs when AutomaticSize is set later. Backup: UltimateBackups.Arcade310_pre327auto. Play-tested: notice stable at 480x66, tooltip 430x54.
- 2026-10-25: Pumpkin Hollow added to Release192.Maps. The vote and match pool only use released maps, staff included, so it wasn't appearing. It is public once the owner publishes. MapVote208 cards now share the 804 px row (3 cards x 256, titles 24 px). Play-checked: 3 cards visible and inside the window. Backups: *_pre328vote.
- 2026-10-25: MVP 330 stage installed into ReplicatedStorage.SpiderCombat.MVPStage310 (backup MVPStage310_pre330): a layered arena (crowd, light rigs, shafts, hero emblem, haze, gloss floor) with per-variant VFX and cameras. 13 textures uploaded, ids in the TEX table. Play-tested V1–V3 on the old clips: plays with no MVP310 errors. Waiting on MVPClips330 (5 variations). Files: 07 Game Design and Combat/SMASH Systems/Media/MVP 330/stage.
- 2026-10-25: MVP 330 complete. MVPClips330 (5 variations) installed beside the new stage. Play-tested all 5 with real payloads; no errors; V1, V4 and V5 checked in captures. Ends at about 4.6 s.
- 2026-10-25: Top G Vault full-edition asset parts 01, 02, 03, 04, 06, 12 and 13 (of 30) added. All 7 matched SHA256SUMS.txt; 13,633 files (13.15 GB) extracted outside OneDrive to C:/SmashAssets/TopG, 756 unique assets catalogued in [Asset Library](../../15%20Asset%20Library/Community%20Library/Asset%20Library/INDEX.md) with asset_catalog.json. Part 01 notes were identical to the free edition (none added); 4 new catalog data files saved under Full Edition Parts. Skipped: 18 .luau and the .obsidian folder; stream-test.zip not extracted. Nothing executed; no game changes.
- 2026-10-25: Haymaker v4 installed (backups *_pre325x4): range 36, apex 14.3, 29 studs to contact, launch 75/36 (about 27.5 studs), timeline 0.30/0.88/1.15/1.41/2.36, trail 0.29–0.92. Play: jump and travel confirmed (HRP 6.5 to 20 y), but the visual review was inconclusive. Owner rejected it ('terrible'): full v5 rebuild started as a staged team (director frame breakdown, then animator from scratch, then independent reviewer loop, then lead Play acceptance). v4 stays live until v5 passes.
- 2026-10-25: Vault reorganisation (owner: "organize the vault insanely well ... make sure the things that are important can be used"). No notes or folders moved or renamed.
  - **New:** [00 START HERE](../../00%20START%20HERE.md) (read-first list, task router, active projects, tools, evidence states) and [Rules at a glance](../Rules/Rules%20at%20a%20glance.md) (current binding rules with sources, dates and what each supersedes).
  - **Restructured (old links kept):** the vault [INDEX](../../INDEX.md) into tiers; [Research index](../../90%20Research%20Archive/Campaigns/INDEX.md) into a catalog with sizes, use-when and evidence states; [Heroes index](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/INDEX.md) with a one-line status per hero; Maps index gains the Batcave and current Pumpkin Hollow/Kahndaq status; Game, Workflows, UI, References and Knowledge indexes gain links to orphaned and new notes; [Open issues](Open%20issues.md) gains a top-10 "Current priorities".
  - **Link health (core folders):** 144 broken links → 11 (131 Knowledge links to renamed Quality Expansion reference files and 2 unencoded-parenthesis links fixed; the 11 left are Darth Vader Ultimate 324 links to planned notes). Orphans 21 → 0; folders without an index 20 → 0 (14 new INDEX notes).
  - Search index rebuilt with `knowledge.py --build`.

<!-- studio-mastery-session010 -->
2026-10-26: Studio mastery session010 adds9studies/5075prosewords,72nominal video sample targets from3recovered primary files, and14original static Blender renders. Source review and narrow visibility measurements are separated from proposed production/evaluation exercises. [Campaign](../../90%20Research%20Archive/Campaigns/Studio%20Mastery%20Campaign%202026-10-25/INDEX.md).
- 2026-10-26: Dashes (owner: 'all dashes travel the same distance, all smooth'). Measured 102 heroes in a Play harness: plain dash 12.3–13.3 studs (friction); move heroes 0–36 studs, about 15 snap or teleport. DashMotion310 M.Comp=1.21 now gives 15.5–16.4 studs in all directions with a smooth curve (backup DashMotion310_pre331). Owner chose 'keep their look, fix travel': Glide331 (one shared smooth 16-stud owner-side curve, blinks become fast glides) being designed offline in Blender/Dash331. Haymaker v5 review r1 FAILED 6.0 (head whip, take-off hitch, foot slide, apex and pin poses); animator on round 2.

<!-- studio-mastery-session011 -->
2026-10-26: Studio mastery session011 adds8studies/4,455prosewords; two primary video-only references,72nominal sampled targets, and18original Blender pivot renders. Three narrow assertion groups distinguish interior drift from endpoint agreement. [Campaign](../../90%20Research%20Archive/Campaigns/Studio%20Mastery%20Campaign%202026-10-25/INDEX.md).

<!-- studio-mastery-session012 -->
2026-10-26: Session012 adds8studies/5,389words, one sampled official Hela reveal,36nominal sample targets and12isolated contract tests. Added current R6/principle/VFX/performance routes to the start page and subject hubs; corrected stale blanket combat shorthand in the performance index. User requested stronger RAG; build/evaluation underway. [Campaign](../../90%20Research%20Archive/Campaigns/Studio%20Mastery%20Campaign%202026-10-25/INDEX.md).

2026-10-26 (332): Lobby shop buttons no longer vanish (Atelier310: prompt BillboardGuis live in PlayerGui, not the Prompts310 folder that respawns wiped; 0.5 s prompt guard; PPS watchdog 12 s → 2 s). Training Grounds portal moved flush to the Hall of Legends end wall with a navy abyss backing, side/top fill blocks and denser tunnel fog/streaks, so it is no longer see-through. Parry tutorial plays Joker's punch at normal speed (no slowdown per miss; "Slower" line removed). All earned Credits ×2 (UniverseRounds REWARD_MULT332). Flash G is now Shoulder Charge ×2 (22 dmg each, 44 for both, knockdown + launch; sprinter-set wind-up 0.36 s; non-mesh VFX). Flash clones removed (server echo, client run ghosts, idle vibration copies); replaced by a dense layered trail that is on while sprinting, boosted or attacking. Backups `*_pre332` in ServerStorage.UltimateBackups. [The Flash](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/The%20Flash.md)

2026-10-26 (332): VIP lobby card no longer shows a countdown (Mega Pack timer stays inside the VIP window). Starter Pack (10,000 Credits + Sukuna, 399 R$) is offered for 10 days (was 5); every existing profile gets one fresh 10-day window (StarterReset332), new players from first join. Play-checked: card shows 9d 23h 59m, VIP card blank. Haymaker v5 r2 reviewed FAIL 7.3 (REVIEW_r2.md); round 3 sent to the animator with amendments A/B/C.

2026-10-26 (332): Spider-Man V Web Slam made precise (owner: "less aimbot ... more precise and from less further"): CombatAssist088.Adjust no longer lock-ons/acquires for SpiderMan Pull (it bent the aim at any enemy within 15 deg / 100 studs); SpiderCombat pull() range 24 studs (was C.PullRange 50, ray +16), fallback line tolerance .9 / 1.8 close (was 1.55 / 3.2). Play-tested via the real request: 18 studs on body grabbed, edge of body grabbed, 30 studs missed, 3.5 studs beside missed. Backups CombatAssist088_pre332, SpiderCombat_pre332slam.

<!-- smashbrain-rag-20261026 -->
2026-10-26: Built a local passage-based SmashBrain RAG with incremental indexing, fresh owner-rule reads, source-line/hash receipts, bounded context, evidence-aware multi-query ranking and direct-link expansion. Added a production retrieval route to project Claude instructions and the vault start/router pages. [Guide](../../14%20Studio%20Production/Studio%20Playbook/SmashBrain%20RAG.md). No live-game change or model-weight training.

2026-10-26 (332): Web Tornado now splats distracting comic cobweb clumps (ink outline) onto caught players screens (WebClumps332 client + FX from SpiderVC218Server.Tornado); art in 07 Game Design and Combat/SMASH Systems/Media/WebClumps332; Play-tested with a dummy caster.

<!-- creative-priority-20261026 -->
2026-10-26: Owner prioritized creative categories. Added four top-level category hubs, preserving existing source paths and references: [Cutscenes](../../01%20Cutscenes/INDEX.md) · [R6 Animation](../../02%20R6%20Animation/INDEX.md) · [VFX](../../03%20VFX/INDEX.md) · [Characters](../../04%20Characters%20and%20Pop%20Culture/INDEX.md). New15GB qualified Roblox cutscene-media target and licensed asset/character research scope recorded; not yet complete.

2026-10-26 (332): Maps on demand: Egypt moved to ServerStorage; stored maps load when voted and are removed after their round; Metropolis, lobby and Training Grounds stay. Join world -23% instances / -32% parts (Studio). [Map placement and loading](../../06%20Maps%20and%20Worlds/SMASH%20Maps/Map%20placement%20and%20loading.md)

2026-10-26 (332): Glide331 installed (all special Q moves = one smooth 16-stud glide, own look kept). MaxStep 1.75, blink .22 s, floor .25 s. Bot harness + player client checks pass at 16.00 studs (details in [Q dash](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Q%20dash.md)). Backups *_pre331.

2026-10-26 (332): Spider-Man Haymaker v5 installed (review r3 ACCEPT 8.6; Play-tested: leap, pin, 34-stud launch, 29 dmg, no stun, no errors). [Spider-Man](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Spider-Man.md)

2026-10-26 (332): Avengers Tower Christmas X329 production started: BUILDER_COMMON (whole-vault step), 6 builders running, greybox AvengersTowerXmas in UniverseMaps (not in vote).

2026-10-26 (332): VoiceLines214 fixed: line 310 called A.chip with A never defined, so the module errored at load ("attempt to index nil with chip") and voice lines/subtitles were dead; the hidden pill styling call was removed. Play: 0 client errors, require ok. Backup VoiceLines214_pre332.


<!-- studio-mastery-session014 -->
2026-10-26 — Added nine scene/character/VFX reconstruction studies (7602 words), ten primary-folder Markdown files including their index, eight new videos (525321066 bytes), and one licensed particle archive. Inspected263 nominal sampled frames across14sources; no continuous playback/audio/live-game test. Classified eight Roblox cutscene/animation references totaling92,625,345bytes;15GBtarget incomplete. Corrected particle variant extraction and stale G-only shorthand in Eclipse guidance. RAG refreshed to41,864documents/352,094passages;22unitchecks andfivepacketprovenancechecks pass. [Studies](../../01%20Cutscenes/Reconstruction%20Studies/INDEX.md) · [Audit](../../01%20Cutscenes/Records/audit014.json).

2026-10-26 (332): Lighting had two Sky objects (Roblox modern default 591058823 + a legacy sky512 duplicate from the H328 preview mishap); the duplicate moved to UltimateBackups.Sky_legacyDup_pre332. The original custom lobby sky is not recoverable from the place or the vault (version history only). Pumpkin Hollow loaded through a real vote and round in Play today (on-demand test).

2026-10-26 (332): Pumpkin Hollow mansion porch lanterns lit: 2 warm PointLights (Range 16, Brightness 1.6, no shadow) at the lantern glow cores either side of the double door (Landmarks_Mansion.DoorLanterns332), positions from the build script mapped through the imported mesh transform (the import is rotated 180 deg vs Blender front); verified at night in a preview. Map lights 34/60.

2026-10-26 (X329 Figma group): 2D art painted in Python (numpy/PIL; Figma reachable but not used): 6-face night skybox from a 4096x2048 panorama (seam 0.33/255, moon NNE 40 deg behind cloud, skyline at/below horizon), CurtainGlassLit + skyline window atlases (70/15/15), 6 GiftPaper patterns, FrostGlass vignette, 9 VFX sprites. Moderation-checked; nothing uploaded; Studio orientation/Beam axis unverified. Files: `Blender/AvengersXmas329/Figma/out/README.md`.


<!-- studio-mastery-session015 -->
2026-10-26 — Added nine substantive reconstruction/performance studies (7,884 words) and a 24-source review register. Acquired 20 videos totaling 1,752,344,858 bytes; reviewed 412 sampled images across 24 sources, including seven targeted intervals with 112 decoded timestamps and 105 image-change measurements. These are sampled studies, not full viewing or audio review. The strict reconciled library now has 28 source-relevant files totaling 837,883,664 bytes; the 15 GB target remains incomplete. A long film, mixed gameplay, standalone weapon exercises and an uncertain camera montage remain outside the target. Checked 194 local links with no missing targets and verified two RAG packet citation records. [Studies](../../01%20Cutscenes/Reconstruction%20Studies/INDEX.md) · [Audit](../../01%20Cutscenes/Records/audit015.json). No live-game changes.

2026-10-26 (332): X329 tree and tower meshes integrated into AvengersTowerXmas (storage, not in vote); tree sparkle VFX script installed.


<!-- studio-mastery-session016 -->
2026-10-26 — Added nine substantive studies (7,507 words) and a 25-source review register. Topics: paired source comparison, nonmesh smoke/trajectory, rigid R6 receiver/support and all twelve principles, prop release, patient acting, offline-film lighting, weapon pickup, asset/streaming readiness, and version-specific Wolverine direction. Downloaded23videos totaling618,617,751bytes and reused2existingfiles. Inspected428sampledimages including128decoded detail samples; no continuous viewing, audio review or runtime reconstruction test. Strict source-selected cinematic ledger:43files,1,293,177,812bytes, with full-playback quality approval pending and15GBtarget still incomplete. Mixed gameplay, unfinished work and credits/long intervals pending selection are excluded. Checked223local links with0missing and verified2focused RAG packets. [Study index](../../01%20Cutscenes/Reconstruction%20Studies/INDEX.md) · [Register](../../01%20Cutscenes/Reference%20review%20register%20016.md) · [Audit](../../01%20Cutscenes/Records/audit016.json). No live-game changes or installations.


<!-- studio-mastery-session017 -->
2026-10-26 — Eight-hour research-time milestone audited; media target remains active. Added five cinematic/R6 studies (3,542 words), seven videos (7,533,726,468 bytes), and 428 prepared review images including60consecutive decoded frames and44selected-file boundary images. Nine distinct intervals added601,369,295source-selected bytes; total1,894,547,107of15,000,000,000bytes. Existing CESUS source reused, not counted twice. No continuous playback, audio review or live-game tests. Two focused RAG packets passed provenance and expected-note checks. [Campaign audit](../../90%20Research%20Archive/Campaigns/Studio%20Mastery%20Campaign%202026-10-25/Eight-hour%20research%20audit.md) · [Study index](../../01%20Cutscenes/Reconstruction%20Studies/INDEX.md).


<!-- studio-mastery-session018 -->
2026-10-26 — Added six cinematic/R6/VFX production studies (4,481 study words), an original40second scene plan and five new reference videos (692,624,619 bytes). Inspected400source-time sample targets plus44selected-output boundary images; no continuous playback or audio review. Broader selected intervals supersede two older Ink Game intervals, preserving files while avoiding overlap. Strict source-selected library now4,985,810,861bytes in66files/intervals toward15,000,000,000. Equinox menu remains excluded; Survival warning is removed from its counted selection. JunRoots articulated bodies are cinematography references, not rigid R6 anatomy. Two focused RAG retrieval/provenance checks passed. No live game, install, purchase, account or publication changed. [Reference register](../../01%20Cutscenes/Reference%20review%20register%20018.md) · [Study index](../../01%20Cutscenes/Reconstruction%20Studies/INDEX.md) · [Session audit](../../01%20Cutscenes/Records/audit018.json).


<!-- session019 -->
2026-10-26 — Session019 added six studies (4,291words), four source videos (814,972,383bytes),14nonoverlapping cinematic selections and444retained review images, including36consecutive roll frames. Strict library now6,471,757,580bytes in80entries. No continuous playback/audio/runtime test. Source metadata, visual observations and proposed R6/Forge production work remain distinct. [Register](../../01%20Cutscenes/Reference%20review%20register%20019.md) · [Audit](../../01%20Cutscenes/Records/audit019.json).


<!-- session020 -->
2026-10-26 — Session 020 added seven studies (4,885 words), five creator source videos (1,017,039,930 bytes), thirteen nonoverlapping cinematic selections and 468 retained review images including 48 consecutive comparison frames. Strict library: 8,112,291,255 bytes in 93 entries. No continuous viewing/audio/runtime test. [Register](../../01%20Cutscenes/Reference%20review%20register%20020.md) · [Audit](../../01%20Cutscenes/Records/audit020.json).


<!-- session021 -->
2026-10-26 — Session 021 added eight studies (5,264 words), fourteen source videos (871,054,935 bytes), nine nonoverlapping selected clips and 450 review images. Nine offline projection assertions passed. Strict library: 8,526,017,131 bytes in 102 entries. No continuous/audio/runtime review. [Register](../../01%20Cutscenes/Reference%20review%20register%20021.md) · [Audit](../../01%20Cutscenes/Records/audit021.json).


<!-- session022 -->
2026-10-26 — Session 022 added seven studies (4,053 words), four source downloads (1,634,397,350 bytes), ten selected intervals and 368 retained review images. Strict library: 8,730,908,973 bytes / 112 entries. No continuous/audio/runtime review. [Register](../../01%20Cutscenes/Reference%20review%20register%20022.md) · [Audit](../../01%20Cutscenes/Records/audit022.json).


<!-- session023 -->
2026-10-26 — Session 023 added seven studies / 3,951 words, five source downloads / 140,410,115 bytes and 368 retained review images. Nine selected intervals add 626,647,212 qualified bytes. [Register](../../01%20Cutscenes/Reference%20review%20register%20023.md). No continuous/audio/runtime review.


<!-- session024 -->
2026-10-26 — Session024: seven studies / 3,774 words; three new videos / 678,945,104 bytes; three existing sources resampled;292 retained review images. Three selected intervals add 609,519,183 qualified bytes. Seven camera-arithmetic checks, no runtime/audio/continuous review. [Register](../../01%20Cutscenes/Reference%20review%20register%20024.md).


<!-- session025 -->
2026-10-26 — Session025: seven studies / 4,300 words; four new videos / 6,509,331,359 bytes; one existing VFX source resampled;336 retained review images. Six selected intervals add 1,240,357,126 qualified bytes. No runtime/audio/continuous review. [Register](../../01%20Cutscenes/Reference%20review%20register%20025.md).


<!-- session026 -->
2026-10-26 — Session 026: seven studies / 4,624 words, 224 retained inspected images, four selected intervals / 1,231,749,586 newly qualifying bytes from an existing source. Seven synthetic contact checks passed; no live implementation, continuous or audio review. [Register](../../01%20Cutscenes/Reference%20review%20register%20026.md).


<!-- session027 -->
2026-10-26 — Session027: eight studies/5,223 words,304inspected images,4new source downloads/1,299,512,229bytes,4selected intervals/744,932,191newly qualifying bytes. No continuous/audio review or live implementation. [Register](../../01%20Cutscenes/Reference%20review%20register%20027.md).


<!-- session028 -->
2026-10-26 — Session028:7studies/4,585words,372new inspected images,3new source videos/674,854,964bytes,6selected intervals/522,316,422qualifying bytes,6isolated ownership-model cases. No continuous/audio review or live implementation. [Register](../../01%20Cutscenes/Reference%20review%20register%20028.md).


<!-- session029 -->
2026-10-26 — Session029:7studies/4,994words;366retained inspected images,342conservatively counted;3new videos/875,953,045bytes;6selections/123,302,807qualifying bytes. No continuous/audio viewing or implementation. [Register](../../01%20Cutscenes/Reference%20review%20register%20029.md).


<!-- session030 -->
2026-10-26 — Session030:7studies/5,095words;280retained inspected images;4new source files/1,279,605,019bytes;4selections/27,600,023qualifying bytes.1,235,817,708-byte episode excluded as duplicate footage. No continuous/audio review or implementation. [Register](../../01%20Cutscenes/Reference%20review%20register%20030.md).


<!-- session031 -->
2026-10-26 — Session031:6studies/5,386words;344inspected samples;4new source files/665,891,710bytes;4selections/99,784,181qualifying bytes. Fire showcase/anaglyph full parents and gameplay-leading selection excluded from strict target. No continuous/audio review or implementation. [Register](../../01%20Cutscenes/Reference%20review%20register%20031.md).


<!-- session032 -->
2026-10-26 — Session032:7studies/4,994words;436inspected samples;8new source files/565,340,468bytes;7selections/262,721,602qualifying bytes. Superman general cinema source excluded from Roblox target; NEXGENWIP labeled. No continuous/audio review or implementation. [Register](../../01%20Cutscenes/Reference%20review%20register%20032.md).


<!-- session033 -->
2026-10-26 — Session033:8studies/6,286words;426inspected samples;6new source files/682,697,744bytes;3selections/67,406,290qualifying bytes. Related-film uploads excluded pending correspondence; Vimeo401 recorded. No continuous/audio review or implementation. [Register](../../01%20Cutscenes/Reference%20review%20register%20033.md).


<!-- session034 -->
2026-10-26 — Session034:8studies/6,849words;440inspected samples;5new source files/859,858,614bytes;2selections/8,209,734qualifying bytes. Comparative footage separated from qualifying library. No continuous/audio review or implementation. [Register](../../01%20Cutscenes/Reference%20review%20register%20034.md).


<!-- session035 -->
2026-10-26 — Session035: 9 studies / 7,108 words; 592 inspected samples; 11 new source files / 636,284,566 bytes; four qualifying entries / 88,560,589 bytes. No continuous/audio review or implementation. [Register](../../01%20Cutscenes/Reference%20review%20register%20035.md).


<!-- session036 -->
2026-10-26 — Session036:8 studies /6,729 words;484 inspected images;3 source files /1,231,054,374 bytes;7 qualifying selections /207,756,161 bytes. No continuous/audio review or implementation. [Register](../../01%20Cutscenes/Reference%20review%20register%20036.md).


<!-- session037 -->
2026-10-26 — Session037:8 studies /6,096 words;432 inspected images;3 parent sources /1,390,121,741 bytes;6 selections /671,905,729 strict bytes. Library now15,263,677,809 bytes. No continuous/audio review or implementation. [Register](../../01%20Cutscenes/Reference%20review%20register%20037.md).


<!-- studio-mastery-complete -->
2026-10-26 — Studio Mastery campaign completed: 1084.117active minutes,458studies,330445words,15,263,677,809qualifying bytes. [Audit](../../90%20Research%20Archive/Campaigns/Studio%20Mastery%20Campaign%202026-10-25/COMPLETION%20REPORT.md).

2026-10-26 - Reorganized 69,090 files into 18 categories and added 16 priority topic maps. Rebuilt retrieval, verified six current packets, imported owner reference documents, inventoried 11 creator packs, and produced a filtered Markdown export. The additional 30 GB request remains incomplete. See [reorganization audit](../Navigation/Reorganization%202026-10-26.md).
