---

title: Open issues

tags: [history, open-issues]

date: 2026-10-25

---

# Open issues

## Current priorities (2026-10-25)

The top 10 open items, newest first. Each points to its full entry further down (search the quoted entry name) and the note it belongs to. Nothing below was removed. Related: [00 START HERE](../../00%20START%20HERE.md) · [Timeline](Timeline.md) · [Rules at a glance](../Rules/Rules%20at%20a%20glance.md)

1. **Pumpkin Hollow follow-ups** (entry "2026-10-25 Pumpkin Hollow follow-ups"): mansion door lanterns (front porch lit 2026-10-26; back-door lantern still unlit), the original lobby Sky was lost (the duplicate default sky was removed 2026-10-26; the owner can restore the original from version history), re-check textures for white surfaces, (real vote/round flow: Pumpkin Hollow loaded and unloaded through a real round 2026-10-26), polish list for HA3/HB1/HB3/HB5, owner Ctrl+S. [Brief](../../06%20Maps%20and%20Worlds/SMASH%20Maps/Pumpkin%20Hollow/00%20Pumpkin%20Hollow%20H328%20-%20master%20brief.md)
2. **Avengers Tower Christmas X329** (entry "2026-10-25 Avengers Tower Christmas X329"): 8 owner decisions (brief section 15), MapOffset check, greybox contact-time test. [Brief](../../06%20Maps%20and%20Worlds/SMASH%20Maps/Avengers%20Tower%20Christmas/00%20Avengers%20Tower%20Christmas%20-%20master%20brief.md)
3. **Confirm the 2026-10-25 live work survived** (entry "2026-10-25 Studio was found CLOSED"): check the `*_preLantern`, `*_pre327gb` and `Arcade310_preui327` backups exist. [Timeline](Timeline.md)
4. **Claw raycast bug** (entry "2026-10-25 CONFIRMED in the 2026-10-24 snapshot"): `SSS.SpiderCombat` line 1865, a comment swallows `local wall=...`; fix with a backup when Studio is open. [Track P](../../13%20Tools%20and%20Plugins/Claude%20Research/Tools%20Automation%20Recipes/INDEX.md)
5. **Spider-Man Haymaker Charge** (entry "2026-10-24 Spider325X"): v4 (installed 2026-10-25) was rejected by the owner; the staged v5 rebuild is in progress and v4 stays live until v5 passes. v5 still needs the Play cast against a bot (contact, carry, pin, launch, VFX, whiff, block/parry). [Spider-Man](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Spider-Man.md)
6. **Skins Play and visual checks** (entries "2026-10-25 Skins327", "Visual checks owed", "Lantern327 skins"): all 8 lantern skins in shop and match, GL Batman redesign, better catalog hair picks. [Economy shop and skins](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Economy%20shop%20and%20skins.md)
7. **UI327 owner review** (entry "2026-10-25 UI327"): shop VIP card, tags and filters; hero cards and the window frame still use the old outline look. [Menus and UI](../../11%20UI%20and%20UX/SMASH%20Production/Menus%20and%20UI.md)
8. **Owner decisions from the research campaign** (entries "(Track G)", "(track I hero identity", "(Track L)"): battlegrounds proposals, X/C/V control-denial audit of 21 heroes, paid-random-item compliance for Character Packs, PACK LUCK slider. [Claude Research Campaign](../../90%20Research%20Archive/Campaigns/Claude%20Research%20Campaign%202026-10-25/INDEX.md)
9. **Tool safety approvals** (entry "2026-10-25 Tools (track C)"): pin the archived `robloxstudio-mcp`, pin Blender MCP and turn its telemetry off. [Track C](../../13%20Tools%20and%20Plugins/Claude%20Research/Tools%20Plugins%20Integrations/INDEX.md)
10. **Vault hygiene** (entries "Vault hygiene"): the 2026-10-25 reorganisation fixed the core folders (see [Timeline](Timeline.md)); remaining link issues inside the research libraries were left as they are, plus Darth Vader Ultimate 324 links to 3 planned notes not written yet (05 Build sheet, ledgers 00 and 01).




## Quests — production verification (2026-10-11)

- [Daily and weekly quests](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Daily%20and%20weekly%20quests.md) passed Studio UI checks, rotation/claim rules, Rare+ rolls and isolated transaction tests. After the owner saves/publishes, smoke-test earned progress and a claim across real server rejoins. No production reward grants or publishing were performed.



## Spider197 FX/sound/subtitles (2026-10-11)

- Built locally only (`Blender/Spider197/FX`, see FX_MANIFEST.md). Not run in Roblox. Driven by fallback timings until the lead's `out/events.json` is in SpiderData197 (`C.Events`).

- Orchestrator: upload the five SP_DLG mp3s and fill DLG_01..05 in SpiderSound197; import `FX/out/Spider197_FX.fbx` as `ReplicatedStorage.SpiderCombat.Spider197Assets`; merge `FX/shakes_request.json` into the choreography shake table.

- Settings dependency: `Subtitles` and `DialogueVolume` player attributes do not exist in the settings UI yet.



As of 2026-10-10. Most installs were checked only by compile or Edit-mode tests.



## Dexter 324k (2026-10-24)
- Not Play-tested: the 324n kit (M99 Jab, Evidence Slide, The Code, Stalk, Sedation/read) plus the Kill Room G, kit VFX and mesh props need the owner's Play pass ([checklist](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/DexterMorgan/Upgrade%20324.md#8-owner-play-test-checklist-after-install)).

## Not verified in a real playtest

- Bigger Hall of Justice with 2x statues (statues only spawn at runtime).

- Hall lighting level, leaderboards and the Hero Armory shop in play.

- Faces, hats and hair alignment on lobby statues and HEROES previews.

- Pre-placed maps in an actual match, including the damaged-map reset.

- Gotham after the 1,982-mesh re-upload; dark lighting staying put.

- Monorail after the size fix.

- Visuals of all 23 cutscene effect reworks (the harness checks errors only).

- Aang, Aquaman, Ash and Atrocitus ultimates in a real match.

- SKIP LOADING button; speedster trails.

- Doc Ock arms self-repair; female bodies on live characters.



## Requested but not done

- Walk and run animation matching the owner's reference video exactly (second session, in progress).

- Metropolis destructible walls (the old destruction system only works on the old walls).

- Superboy-Prime duel moveset; a mean face for Prime (placeholder Superman face).

- Prime locked for other players (unlocked only for the owner).

- Loki dagger, Sub-Zero ice blades and Red Hood pistols grips not measured; Minato kunai unconfirmed.

- Textures still in "pending review" may draw black until Roblox approves them.



## Owner actions

- Ctrl+S and Publish after each round.

- Set `Lighting.Technology` to Future by hand for the best shadows.

- Delete `ServerStorage.ZZ_OldBackups_DeleteMe` and `ZZPages` if still present.



Related: [Timeline](Timeline.md), [Testing](../../10%20Optimization%20and%20QA/Production%20Guides/Testing.md), [History](INDEX.md)

- 2026-10-10: verify The Flash clones no longer push anyone (Ghost189 now registered by GhostGroup189 at server start).

- 2026-10-10: playtest Loco190 walk vs run (Batman, Spider-Man, Captain America shield arm) and check Flash still uses his own run.

- 2026-10-10: playtest the Q dash by hand (directional dash animation + DashFX191 effect on Iron Man, Thor, Superman, the white-circle zip for Spider-Man/Batman, a few 'move' heroes like Goku, Godzilla). Ask the owner about Kakashi (Sharingan Copy) and Ben 10 (alien select): both lived on RMB and are now just a dash, so their kits lost that mechanic. Flight-toggle heroes can no longer fly.

- 2026-10-10: check Dexter shows only his face model (HideHead191).



- 2026-10-11: Roblox catalog avatar replacements installed for Doomsday/Hulk/Beast Boy. Runtime costume routes, growth scale round trip, switching, and five Beast Boy form restores passed. Still review full combat, Red Hulk skin and menu previews; owner save/publish pending.

- 2026-10-10: owner to check the new energy-barrier walls/ceiling (ForceField material) in a fresh playtest; not seen yet.

- 2026-10-10: owner to review new hero cards (Figma art, rarity colours, poses) and HUD bar slant / Q height. Image upload tool has no auth: upload art via Studio's importer (textured OBJ quad) and read TextureID.

- 2026-10-10: Darth Vader card still shows no legs: base legs exist (opaque, correct place) but his visible robe/legs from his costume don't render on the card although the detail panel shows them. Next: compare the detail-panel rig and the card rig part by part.

- 2026-10-10: Release192 checked in Studio only (public preview + owner view). Not yet tested on a live server with chick291947. Staff loading a held-back arena (cloned back from ServerStorage) is untested. "Stealth Superman" skin doesn't exist; Stealth Captain was released instead. Confirm with the owner.

- 2026-10-10: in-match RMB look (free mouse) not yet playtested.

- 2026-10-10: ability card colours approved by owner. Unsure ability kinds to review: Yoda G, Deadpool/Leonardo (no descriptions), 16-24 stud dashes counted as ranged. Edit letters in SpiderCombat.AbilityKind192.

- 2026-10-10: dressed training dummy not yet seen in a playtest. Tutorial: owner wants one; contents not decided yet.

- 2026-10-10: pack reveal music (reveal192.mp3) uploaded but not listed in Asset Manager yet; set SpiderCombat attribute PackRevealSound192 when the id appears. Pack body image (122912047285500) was blank in one test (likely still in review): re-check. Duplicate refunds and hero unlock persistence not yet tested on a live server.

- 2026-10-10: test a real Robux credit purchase on the live game (Studio purchases are free test prompts) and a Mythical reveal with the song (APM 1836280076).

- 2026-10-10: watch the Atrocitus ultimate in a real playtest to confirm the Ysmault swap at 10.2 s looks right.

- 2026-10-11: check the admin PACK LUCK slider fits the panel and a 10x pack gives a Mythical (not yet tested).



- 2026-10-11: test a Mythical reveal for the heaven light + music fade (PATCH194).

- 2026-10-11: Kahndaq196 installed and aligned. To verify in a playtest: spawns, barrier (corner towers poke through the ±184 barrier visually), collision on stairs/roofs, flame animation, performance (props ~1.2M tris; cut palms if slow). Sunfall backup ServerStorage.EgyptianVillage_pre195 kept unless the owner wants it deleted.



## Arena AI — remaining playtests (2026-10-11)



- [Arena AI](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Arena%20AI.md) passed Studio autonomous fights, KOs, respawns, solo FFA, two released maps and a controlled population-cap replacement/refill test. Still verify actual multi-client join/leave, late entry under client-loading delays, full results presentation, low-end performance and all hero kits. Bots currently do not initiate cinematic ultimates, sustained flight or unvalidated grapples. Bounds reflect current maps and should be revisited during the ongoing Kahndaq rebuild. Owner save/publish pending.



## Arena AI pace follow-up — 2026-10-11

- Sprinting and physical movement are now measured, including the RootPart/MoveTo cancellation fix; native occasional parries verified (3/12 controlled attacks, 9 hits). Continue broad map/hero and multi-client playtests listed above. Player feedback should tune the balance between pressure, movement and fallible parries; do not claim perfect human behavior.



## Scoreboard follow-up — 2026-10-11

- Native assist, lifecycle and controlled replacement/refill passed; still test actual multi-client arrivals/departures and all hero/skin crops. Owner save/publish pending. [Details](../../11%20UI%20and%20UX/SMASH%20Production/Menus%20and%20UI.md).



- 2026-10-11: SMASH UNIVERSE six-character thumbnail not generated: built-in image tool rejected both the initial action composition and simpler poster retry. Reference images and prompts saved; no output asset exists.

- 2026-10-11 resolved: Kahndaq bot spawn Terrain filtering; queued FFA now verified five live moving bots. Training dummy removed from Metropolis and Kahndaq.





## Movement and ability balance follow-up — 2026-10-11 (197)

- Single-client Studio smoothing and 17 native damage cases passed. Test actual two-human-client movement under latency/jitter, low-end/high-NPC-count performance, and full per-hero arena/duel movesets. Startup stalls in this large place remain; the changes do not claim to remove network latency. [Details](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Movement%20and%20speed%20tiers.md). Owner save/publish pending.

- KnockdownGuard206 untested live; edge case: an M1 finisher within 3.5 s of an X/C/V press also loses its knockdown.

- FallGuard207: any map with walkable areas >45 studs below ArenaCenter.Y would wrongly rescue players there; untested live. RMB aim overlaps each gun hero's RMB ability.

- MapVote208 / auto round cycle untested live (overlay look, scaling, landmark miniatures).

- Voice relay/subtitles, cooldown x1.2, G-only knockdown/stun v214 untested live; G abilities not using CooldownAerial would be blocked.

- Spider G215 Tornado Slingshot untested live (timing of reel vs punch contact, web line orientation, clip overriding via LocomotionMotion178).

- Inked Steel phase 1 (combat HUD) untested in a live match; phases 2-5 (hex nav/panels, Shop, Heroes, Loading) pending.

- UI220 decal plate_count (76860139285761) was not loading right after upload (likely moderation queue); recheck. (Medallions replaced by UI223 soft-shadow versions, which loaded.)

- Inked Steel still to build: menu window frame (SHOP title plate, credits pill, hex close from the canvas header), Heroes menu, then Figma-first screens: Quests daily/weekly, Collection, Profile, Settings, scoreboard, results, pack open, notifications, owner panel. Map vote plate and lobby countdown plate still carry the old hard shadow.

- Unused hard-shadow uploads UI221_meds_Roster/Inventory and UI222_med_Roster/Inventory/Play can be archived on the dashboard.

- Check in a live server after publish: SpiderCombat duplicate cleanup (Spider-Man clips, Inked Steel HUD/medallions), shop/loading text sizes, statue plates. 331 duplicates parked in ServerStorage.SpiderCombatDupes223; delete only after the owner confirms the game works.

- Green Lantern 230 installed but not playtested: check each move in a match (construct orientation in flight, aura, piece-by-piece dissolve, clip timing vs hits).

- Superman 234 installed but not playtested: check breath cone follows the mouth, ice crust on targets, rush vapour cone direction, clap dome, dive sheath and crater timing.

- Deathstroke 236 installed but not playtested: rifle placement on the torso, glint while scoped, shot FX, new clip names playing (DS236*).

- Flash G 237 not playtested: orbit radius/speed, victim pin, uppercut height under roofs, flip kick contact and landing.

- Batman 238 + Flash flip-kick fix not playtested.

- Playtest Flash G (server flip, Blender lightning) + Batman V/G (slowed) + liveliness pass on all new clips.

- Aquaman VFX 247 not playtested yet: check tentacle sucker side faces the middle, shark jaw opening, wall lean direction (2026-10-13).



## VFX research access — 2026-10-14



- [Research library](../../91%20Shared%20References/Reference%20Collections/VFX%20and%20cinematic%20research%20library.md): new TikTok video discovery could not be completed in the available logged-out browser session (login overlay/no usable results; web robots restriction). Eight YouTube downloads and all three supplied clips are available. Save4k UI controls were not reliably actionable; yt-dlp completed the downloads. No game implementation is blocked by this research limitation.



- 2026-10-14 Flash v250: models imported + edit-mode visual pass done; still needs a REAL gameplay test (two avatar sizes, interruption, repeat activation, damage once at 23.2). Known authored limits: Mawarikomi arc 277 deg; shot-01 camera is overhead over the opponent shoulder; small arm grazes 1-3 s and a 0.3 stud fist sink at 23.2; runner visible ~43% per lap (ribbon covers it). No sound design yet; Figma texture sheets not made (download approval needed).



## Deep research verification boundaries — 2026-10-14



- [Deep dive](../../91%20Shared%20References/Reference%20Collections/VFX%20and%20animation%20deep%20dive%20index.md): active VFXForge plugin version is not established by its local filename; live EmitModule lacks current upstream helpers and needs version-matched testing before any future upgrade. Trail retirement and scale overload observations are source-derived, not tested defects.

- TikTok public post playback/downloading remained unavailable for the checked VFX post; other TikTok links are unreviewed leads. Twenty additional YouTube references are saved.

- Proposed animation/VFX exercises, network cases and performance budgets require future authorized gameplay testing. The guides do not claim those tests passed.



## Quality research boundaries — 2026-10-15 UTC



- [Quality Expansion validation](../../90%20Research%20Archive/Campaigns/Quality%20Expansion/Records/Validation.md) records sampled-media scope, restricted source access, and character-version gaps. These are research limitations, not newly diagnosed live-game defects.

- Current playability of the 141-note roster was not reverified. Unknown legacy move descriptions and conflicting historical notes must be checked against Studio before future implementation. Tool candidates are researched, not installed or runtime-tested.

## Arena fighter research archive — 2026-10-14

- [Tool availability](../../90%20Research%20Archive/Campaigns/Deep%20Archive/Tools/Plugins%20and%20tools.md): Archimedes and the current F3X Store build could not be downloaded without authentication. The available browser was signed out. Legacy F3X is archived but is not the current Store build. Existing local Moon cache does not establish current entitlement or newest release. Downloaded Blender tools remain untested with the project rig and Blender 4.4.
- [Research evidence](../../90%20Research%20Archive/Campaigns/Deep%20Archive/Records/Validation.md): video availability and hashes do not imply full viewing. Six short showcase sheets were inspected; selected caption windows are identified in study records. Proposed combat/network/UI exercises require a future authorized implementation and actual gameplay tests.


## 2026-10-14 — Authenticated TikTok research

Login resolved search access. Cataloged 48 discovery links; saved four verified reference MP4s with TikTok’s native Download video menu. Inspected six frames per local clip and sampled two other clips in the browser. Two download attempts returned empty files and are excluded. Standalone playback remains inconsistent; search-overlay playback worked. Added [field notes](../../90%20Research%20Archive/Campaigns/Deep%20Archive/Studies/TikTok%20VFX%20and%20combat%20animation%20field%20notes.md). No game changes.


## 2026-10-15 — Four-hour research expansion underway

First active session: 42.62 minutes. Added 21 downloaded references/tutorials, 10 sampled visual studies, 8034 words across five substantive studies/prompts, and candidate video coverage for all 141 existing roster names. Refined 26 weak or identity-sensitive searches. Finished showcases and strong previews are a priority. The four-hour task is still in progress with a thread heartbeat; no live game changes. [Research and progress](../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/INDEX.md).


## 2026-10-15 — Intensive research session 2

Four-hour research is still in progress. Most roster candidates remain metadata discoveries. Current studies use sampled frames, not full viewing, audio analysis or tested implementation. Marr and official Stormtrooper downloads failed and are excluded. Gojo release-location gap is resolved through closer samples; exact motion/cut timing remains open. Runtime animation and camera briefs are proposals only. [Research and progress](../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/INDEX.md).


## 2026-10-15 — Intensive research session 3

Four-hour expansion remains active. Most roster candidates still need direct visual verification; Scorpion download failed. Promotional Heroes Battlegrounds footage is classified separately from gameplay. Thor Odinson identity mismatch resolved with sampled footage. Continuous motion/audio and runtime tests remain unverified; research prompts do not authorize implementation. [Research and progress](../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/INDEX.md).


## 2026-10-15 — Intensive research session 4

Four-hour work remains active. Corrected Cyborg target to Victor Stone; Superboy-Prime has publisher identity context but no new motion review. Ash sources unavailable; most roster candidates remain unreviewed. Thragg channel ownership not independently audited. All new footage review was sampled stills, not continuous playback/audio or runtime tests. Existing owner Flash/Lantern references reused without duplicate downloads. Research proposals do not authorize implementation. [Research and progress](../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/INDEX.md).


## 2026-10-15 — Intensive research session 5

Four-hour research remains active. Portal attribution unresolved; source caption disclaims model ownership. Shanks/Mihawk attack-to-character mapping unverified. Ash official clip unavailable; TikTok Acheron media save failed and no actual action frame was inspected. All new visual evidence is sampled stills, not continuous viewing/audio or runtime tests. Most roster candidates remain discovery-only. Five reference studies each exceed 900 words, with visible observations separated from original production proposals. [Research and progress](../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/INDEX.md).


## 2026-10-15 — Intensive research session 6

Four-hour research remains active. UI references are portfolio concepts; Bayview is a seller flythrough with unverified performance/authorship. Optimus has sampled protective acting but no verified transformation breakdown. Scorpion footage required age-confirmed access and was not downloaded/reviewed; publisher text covers Hanzo Hasashi for that era. CHARGE production-log and Blender Child Of text used public indexed excerpts where direct pages failed. No continuous viewing, audio audit, runtime test or paid asset access claimed. [Research and progress](../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/INDEX.md).


## 2026-10-15 — Intensive research session 7

Four-hour research remains active. Stormtrooper now has sampled motion from a fan-uploaded excerpt, with official identity context; earlier failed access remains recorded. Naruto was an existing download, newly sampled. Historical promotional footage and edited creator captions are not current-build, game-UI or roster proof. Most original roster candidates remain unreviewed. No continuous viewing, audio audit or runtime test claimed. Final time/coverage audit and remaining active work are still required. [Research and progress](../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/INDEX.md).


## 2026-10-15 — Four-hour research pass completed

Timed research is complete; broader 100 deeply described references, exhaustive 141-character coverage and 30GB remain unmet. Nineteen roster entries have scene samples, one has an original-character component study, and 121 lack linked visual review. Ash access, Scorpion age-confirmed footage, Superboy-Prime motion, some TikTok provenance, continuous action/audio analysis and live implementation testing remain open. See final report for evidence boundaries. [Completion report](../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/FINAL%20REPORT.md).
- 2026-10-16 Green Lantern v253: needs a real 2-player playtest (damage 27.4, restore, map prop hiding). Rough spots from the helper: a few one-frame arm snaps (artillery hit, Mogo take-off); the glove construct reads more like a can than a glove; dragon body may smear at its top speed (220 studs/s) and could brush the camera now it is x2 scale (animator kept 5 studs from the x1 body path).

<!-- development:full-library-limits -->
## 2026-10-15 — Development expansion validation boundaries

The 420-note expansion and twenty category-profile revisions are complete; metadata, index reachability, local link targets and new media integrity passed. Remaining work is evidence-dependent: Claude runtime discovery; continuous motion/audio review of the new trailer; representative device, service, import and gameplay tests when implementation is requested; and the older unresolved roster/reference coverage. The current archive is approximately 33.48 GB, mostly media, so the old four-hour report’s storage gap is historical rather than a current total. Storage size does not establish quality or exhaustive coverage. No new live-game defect was discovered in this research pass. [Scope and totals](../../14%20Studio%20Production/Knowledge/Development/Expansion%20report.md).
<!-- /development:full-library-limits -->
- 2026-10-16 Flash v254: needs a real 2-player playtest (damage 25.2, real-time rhythm of the barrages, zoom feel at speed). Known: one-frame foot slides at frames 16/142, shallow R6 foot dips, sky-set speed head mostly hidden by the clouds.
- 2026-10-16 cutscenes GL253 / Flash254 / Spider255 / Superman256 / Batman257: all live, need real 2-player playtests (damage timing, restore, staging PlaceAt for the 40 s ones). Batman: small leg snaps remain (8.1, 8.33, 9.67, 10.4, 19.37, 24.83). Superman: SM256_Orbit pieces unused (black seam); orbit uses the FL250 Earth.
- 2026-10-16 queue (owner order): Ant-Man v258 -> Deathstroke -> Bane -> Joker -> Green Arrow -> Goku -> Darth Vader.
- 2026-10-16 Deathstroke v259: previewed katana fight + execution; still needs a real playtest. Known: 48 limb-overlap frames, a few one-frame joint pops.
- 2026-10-16 Ant-Man v258: previewed key shots (dive, quantum, giant); still needs a real playtest.
- 2026-10-16 PC: update the motherboard BIOS (i9-14900KF, BIOS April 2024 predates Intel's instability microcode fix); Blender crashes on P-cores until then.
- 2026-10-16 Joker v261 set/FX: import Blender/Joker261/out/JK261_Funhouse.fbx + JK261_FX.fbx (apply manifest true sizes), then check in Studio: bulb count (~910 Lamp parts; add PointLights to ~1 in 6 only), Mirror panels (Roblox reflections are weak; decoys carry the effect), fog sheet transparency, gas/smoke billows read a bit smooth, total set ~251k tris.
- 2026-10-16 Joker v261 animation (JokerCine261.lua): the integrator must use the extra tracks (coaster rows: hide the set's parked car; glove rows: GloveSpring base + extension), grips in meta.grip (cane is held by the crook, shaft along the arm), jackBoxYaw 180. Check in Studio: string-light cables on the Joker coaster-leap path (lands at z 37.8, short of the z 39-40 cable), the foe draping through the bottles on the launch-booth counter (intended prize scatter), a 2-frame decoy close to the lens at 23.37 (S25/S26), and 30 overlap frames of hands-on-body contact (shove, tap, golf address). Previs only; never viewed in the live engine.
- 2026-10-10: playtest the map energy borders (look, height 150, position vs the return-to-arena check).
- 2026-10-16 cutscene roster (Shop192 pool = 61 heroes). New 40 s cutscenes done: GreenLantern, Flash, SpiderMan, Superman, Batman, AntMan, Deathstroke, Bane, Joker, Goku. In progress: GreenArrow 262, DarthVader 264, IronMan 265, WonderWoman 266. Older ultimates kept: Aquaman, AshKetchum, Kratos, Naruto, SuperboyPrime, Thanos. Still need one (lobby statues first): Thor, Hulk, CaptainAmerica, Wolverine, then BattleBeast, BlackPanther, BlueBeetle, CristianoRonaldo, Cyborg, Cyclops, DexterMorgan, DoctorOctopus, DoctorStrange, Doomsday, Gaara, Garou, GeorgeWashington, GhostRider, Hades, HarleyQuinn, HarryPotter, Invincible, LexLuthor, Luffy, Magneto, MartianManhunter, Poseidon, Punisher, ReverseFlash, RickGrimes, Saitama, Sasuke, ScarletWitch, Sentry, Sonic, SpongeBob, SungJinwoo, Supergirl, Thragg, Venom, Zeus.
- 2026-10-16: VFX polish on the 10 cutscene FX modules is unverified in Studio: check Batman's cloud bat silhouette orientation/size under the beam, that Bane's fading craters don't vanish in a framed aftermath shot, and the new finisher ground rings on Flash/Superman/Goku/Ant-Man from the actual cameras.
- 2026-10-16: CinemaAudio264/CinemaCues264 not wired or heard yet: install both in SpiderCombat, add the Attach line to the 10 directors, then listen as participant (VO over SFX, Flash b2Hits barrage, bed exits at cover, late join silence). Missing assets (nil): glass, Batmobile engine, tyre skid, Gotham rain, stadium crowd, funhouse calliope, insect, seagulls, jungle, Joker laugh; no Goku or fitting Spider-Man cutscene VO.
- 2026-10-16: started Thor 267 ("God of Thunder", Bifrost cliff, Call the Storm finale) and Hulk 268 ("Hulk Smash", canyon, Meteor Crash finale); contracts in Blender/Thor267 and Blender/Hulk268. Green Arrow 262 animation delivered (some strike sink / foot slide noted), game modules being written.
- 2026-10-16: listen to the new cutscene audio (CinemaAudio264) as a participant in a playtest: voice over FX, Flash barrage, loop exits at cover. Missing sounds (glass, Batmobile engine, rain, crowd, Joker laugh, etc.) play silence until IDs are found.
- 2026-10-16: Green Arrow v262: kick contacts sink 0.3-0.5 studs, backpedal foot slide, final close-up bowstring crosses face, zip cable still visible at 37 s. Animation re-author leftovers: Spider-Man/Ant-Man/Flash fast arm swings, no hit-stop on GL/Superman/Batman contact, Joker foot slide frame 1005.
- 2026-10-16: Wonder Woman v266 meshes not yet imported or seen in Studio: check the paving joint repetition, mist sheet look (TextureID alpha), sea material, slam-column topple from the actual camera, and that the lasso segment width (0.32) reads at cutscene distance. Debris1-4/marble rubble are hard-edged cut stone by design.
- 2026-10-16: Wonder Woman v266 set/FX not yet imported or seen in Studio: apply truth sizes from the manifests, set mist sheets to alpha TextureID with CastShadow off, check the Sea material/scroll, and confirm the slam column topple and LightningDome read from the real cameras. Debris/rubble blocks are convex (faceted) cut stone by design; review if the owner wants them rounder.
- 2026-10-16: Iron Man v265 meshes not yet imported or seen in Studio: apply truth sizes from the manifests; give the impact wall SpotLights (its wash fixtures are in _hero.lamp_points) or it reads black at night; check the far-city block repetition, sky wisps (alpha TextureID, CastShadow off) and the city-grid emissive strength from the real cameras. The open faceplate is a raised visor floating just above the crown (no face texture), review against the shot.
- 2026-10-16: Thor v267 animation not yet integrated or seen in Studio. Known leftovers: Thor/foe legs overlap ~0.45 studs while Thor drags the foe (12.47-13.2 s); single-frame foot slips ~0.5 studs at 5.2 s, 8.53 s (Thor) and 6.0 s (foe charge); hammer head grazes 0.1 below the stone on the 2.8 s landing and the 32.6-33.4 s kneel; 13.0 s opens on the cloud deck before they burst out; strike arm steps up to ~160 deg/frame on 4-frame hammer smears (7.9 s, 15.27 s). The previs used stand-in clouds and no FX.
- 2026-10-16: Hulk v268 animation not yet integrated or seen in Studio. The director must scale Hulk's rig about the HRP by the `scale` track (caster root rows already include the 3*k lift, like Bane260); if the game's Hulk is already larger than a normal R6 the contacts will be off by that factor. Known leftovers: the ankle catch closes a 0.13-stud gap over 0.12 s; slam swings move the held foe ~6.3 studs/frame (8.27 s, 9.47 s); heads touch 0.16 studs on the 7.33 s body hook; small foot slips 0.35-0.42 studs at 10.0 s (spin start) and 12.1 s (walk); one RLeg pose step ~68 deg on the 22.1 s shelf punch. Previs used stand-in rigs and no FX.
- 2026-10-16: playtest the 6 new cutscenes with real hero models: Hulk scale normalisation, Iron Man reactor/helmet overlay vs the model, Vader/Thor cape doubling with avatar capes. Upload missing set textures (DV264, IM265, WW266, TH267, HK268) and map them in each filer TEX table. Add CinemaCues264 entries for GreenArrow262, Vader264, IronMan265, WonderWoman266, Thor267, Hulk268 (currently silent).
- 2026-10-16: started Captain America 269 ("Liberty Breaker", ruined bridge, ricochet shield) and Wolverine 270 ("Weapon X", snowy forest, claw sparks only - no gore); contracts in Blender/CaptainAmerica269 and Blender/Wolverine270. Next after them: BattleBeast, BlackPanther, BlueBeetle, Cyborg, Cyclops, DoctorOctopus, DoctorStrange, Doomsday, ... (see roster line above).
- 2026-10-16: Batch-2 cutscene audio gaps (nil, silent): lightsaber ignite/hum/clash, Vader breathing, Iron Man repulsor, Bifrost, crushed-metal tank; no Vader VO. Approximations in use: hum/zap/arc for the saber, beam/laser for the unibeam, warpBoom for the Bifrost, clang for the tank.
- (done 2026-10-17) fluidity re-author queue: batch 2 Batman, Superman, Bane, Deathstroke; batch 3 Goku, Green Arrow, Vader, Iron Man; batch 4 Wonder Woman, Thor, Hulk, Captain America, Green Lantern; then Wolverine. Each: install re-split data, QA, preview.

<!-- r6-instructions-research-20261017 -->
- 2026-10-17 UTC: R6 research and mandatory reference workflow are installed in shared project instruction files, but an active Claude session's reload/discovery is unverified. Reported twitching and odd footwork still need actual candidate reproduction and authorized animation/runtime repair; written guidance is not that repair. [Focused repair benchmark](../../02%20R6%20Animation/R6%20Production/Mechanics/07%20A%20falsifiable%20R6%20animation%20repair%20benchmark.md).
- 2026-10-17: check Superman v256 spins: the 26 deg/frame joint limiter ported from superman_anim.py could take a rotation the long way round (reversed spin) - fixed in Iron Man; verify Superman playback for any spin that turns the wrong way.
- (done 2026-10-17, BP271+DS272 live) Black Panther 271 game modules installed in Studio (PantherChoreography/Stage/FX/Director271 + BlackPanther271Data); NOT live yet - waiting for the set import (still blocked by an overlapping app window). Both BP271 and DS272 need: import 2 FBX each, file with filer271/272, config profile + retime 40/32 + V132 entry, QA, preview, audio cues.
- 2026-10-17: Cutscene audio gaps added: true waterfall loop, jungle night insects (Black Panther), clock tick for Strange's time freeze (all nil, silent).
- 2026-10-17: Cutscene audio gaps added: Venom rain loop (B.rain, silent), metal creak for Wanda's lampBend (servo+clang approximate).
- 2026-10-17: Cutscene audio gaps added: real motorcycle engine for the Hellcycle (chainsaw saw/sawStart stand in), dedicated metal plate clatter for Doc Ock's ripPlates (clang + debris stand in).
- 2026-10-17: Cutscene audio gaps added: a dedicated metal screech/tear for Magneto (rip + sawScrape stand in).
- 2026-10-17 Magneto278: only stills inspected; normal-speed motion review + real-avatar check (accessory hiding may hide hair/hat on a helmetless avatar) still needed. Missing a dedicated metal-screech sound.
- 2026-10-17 Sonic280/Invincible279 sets: textures not uploaded to Roblox (procedural PNGs in out/tex); skybox orientation and in-engine look unverified.
- 2026-10-17 Sonic280: stills only; normal-speed motion review pending. Aura spikes still a bit lemon/opaque; one sunflower at (12,-30) crosses shot S06 for ~6 frames; 1-frame leg touch at loop exit; odd passes glancing; waterfall/tornado motion unseen; sound cues pending.
- 2026-10-17: Sonic280 audio gaps: no Sonic voice recordings (captions text-only), no birds/breeze ambience (light wind stands in), no cartoon boing for bounces (popAiry stands in).
- 2026-10-17: Invincible279 audio gaps: no Invincible voice recordings (captions text-only), no city traffic ambience (wind stands in), no true glass break for carHit (iceShatter stands in).
- 2026-10-17 Invincible279: stills only; normal-speed motion pending. Cylinder particle rings direction unverified; Palette-role props grey; crater shows only after 0.5 s if the contact camera is close (by design); no VO.
- 2026-10-17 BattleBeast281: RageEyes tilt (angry, inner-down) differs from in-game Bloodlust eyes (outer-down) - owner to pick; sunset sun direction vs skybox glow unverified; mace scale vs real hero size unverified.
- 2026-10-17: A helper's taskkill /IM blender.exe may have closed the owner's live Blender; check for unsaved work. BlueBeetle282 foe run drifts (max 0.145) open.
- 2026-10-17: BlueBeetle282 audio gaps: no dedicated wing snap (wings stands in), no alien voice processing for Khaji Da (transform+powerUp2+phasey stand in), no city night traffic/insects (wind stands in).
- 2026-10-17 BlueBeetle282: stills only; night scene is dark (navy foe blends) - consider more ambient after a motion review; a bright rectangle near the sea at the right edge of the contact shot (likely a sea/moon plane) unverified; closed wing shells may double with an avatar back scarab; arm-cannon mirroring unverified.
- 2026-10-17: BattleBeast281 audio gaps: no Battle Beast voice recordings (captions text-only; superseded 2026-10-24: batch 4 added five HeroVO_BattleBeast lines), no heartbeat for rageOn (growl + whoosh stand in), no exhale for rest (slowed inhale stands in).
- 2026-10-17 (stopped by owner): resume BattleBeast281 animation fix pass + game modules; Cyclops283 animation; Doomsday284 import + animation. Remaining not started: 23 heroes.
- 2026-10-17 GL aura: verify in play mode (strength on bright and dark maps, Gotham no-glow rule vs owner aura request).
- 2026-10-17 Flash254 non-mesh FX: needs Studio install + play-mode check (times listed in the Flash note); afterimages: owner said no (keep off); F-Flash-08 head hidden by clouds; Director camera restore lacks a generation token (CLEANUP-07).
- 2026-10-17 Superman256 non-mesh FX: needs Studio install + play-mode check: hit sizes at 3.27/7.8/13.1/15.33/32.4, rings expand flat, foe readable through dust by 32.8, heat beams locked to eyes 21.6-23.0, re-entry 25.5-29.3, no contrail in orbit, no trail bridging at cuts 16.7/25.2/27.57, Reduced Flashes/Low quality, mid-scene Destroy, 2-player damage.
- 2026-10-17 Bane260 non-mesh FX: needs Studio install + play-mode check (tubes/veins 13-16 s, rings flat at 12.75/15.14/21.8/26.25/32.0, roar rings 14.88, no crater vanishing mid-shot 32-35.07, smoke at the 2.98 cut, interrupt x10, ReducedFlashes). Craters are now ~5.7 studs (was ~25) - owner may prefer bigger; tube/vein routes traced from a still.

- 2026-10-17 compliance checker: VFX-21 not run on any hero (burst radii live in the FX modules: declare `fx_radius`); CAMERA-05 not run for Superman/Bane (no match cuts declared in the vault); reactions of held bodies (Bane slams, catches, blocks) need frame review; the (proposed) thresholds still need calibration against owner-approved footage. Every PASS is data-level only, so visual acceptance (PROCESS-05) has not been done. The fix lists are the three [compliance reports](../../14%20Studio%20Production/Workflows/Compliance/INDEX.md).
<!-- motion-atlas-open -->
The immediate actual-note doubling checkpoint has been reached; [measured growth report](../../90%20Research%20Archive/Campaigns/Motion%20Manga%20and%20Character%20Atlas%202026-10-17/Graph%20growth%20report.md) records the audit. The larger tripling target and deeper individual-source review remain unfinished. Downloaded footage is not automatically watched. [Progress and remaining targets](../../90%20Research%20Archive/Campaigns/Motion%20Manga%20and%20Character%20Atlas%202026-10-17/Records/progress.json)
<!-- /motion-atlas-open -->

- 2026-10-17 icon work: delete the temporary staging model `Workspace.IconStudio194` (two hero copies + green backdrop + lights at Y=3000) in Studio edit mode; it couldn't be removed because Studio was in Play mode. Icon v1 awaits owner feedback.
- 2026-10-17 VFX visual check blocked: Studio edit-mode captures never render particles (tested with a plain emitter); play-mode preview from the lobby renders only sky (stage/actors at ~90000 studs not drawn, menu/camera interference). Need a working play-mode harness (start a round first, or trigger the real ultimate) before the non-mesh FX can be visually accepted.

<!-- studio-capability-history -->
The [studio playbook](../../14%20Studio%20Production/Studio%20Playbook/INDEX.md) is prepared and local checks pass. Actual Claude profile discovery/reload, 21 competency trials, human playtests and a matched quality/usage benchmark remain unverified. Native definitions belong to the RobloxGames project. The [graph expansion evidence](../../90%20Research%20Archive/Campaigns/Studio%20Capability%20Expansion%202026-10-17/Completion%20and%20evidence.md) distinguishes completed file growth from source/runtime and rendered-graph gaps.
<!-- /studio-capability-history -->
- 2026-10-17 Superman256: ANIM-13 recovery clause fails only because the knee is mid-air (no ground to land on); owner approval needed or replace with a grounded strike. The same 335-deg smoother bug may exist in other heroes' generators (ported) - check. Clinch-knee head clipping being fixed.

<!-- eclipse-forge-20261017 -->
[Eclipse/Forge training](../../13%20Tools%20and%20Plugins/Plugin%20Training/INDEX.md) is researched and routed. Still unverified: active Eclipse/editor build, exact export format, direct Forge event compatibility, twelve proficiency exercises, normal-speed authored output and runtime cleanup/replay. The current inspected Forge module lacks the newer public Clear return method; do not call it without a verified contract.
<!-- /eclipse-forge-20261017 -->
- 2026-10-17 balance audit (Blender/_audit/gameplay/balance_audit.md): 32 X/C/V abilities on 26 public heroes (+ Superboy-Prime C) set a "pulled" freeze that blocks move/attack/block = a non-G stun; KnockdownGuard206 does not check it. Guard gaps: Harley trap fires after its window, speedster Q untracked, 5th-punch 0.66 s stun vs 0.6 s cap, cancelling one stun wipes others'. Black Panther's Kinetic Release unusable. Owner decision needed on pulls. Hero notes list pre-scale cooldowns and "unknown" M1 damage.

<!-- ecosystem-20261017 -->
- [Plugin ecosystem study](../../90%20Research%20Archive/Campaigns/Plugin%20Ecosystem%20and%20Game%20Studies%202026-10-17/INDEX.md): TikTok video downloads failed; sources remain accessible links with limited browser snapshot observations. Continuous motion/audio review, exact contact-frame measurement and the Eclipse/Forge practice exercises remain unrun. Unmerged Forge Pause/Resume must not be assumed available.
- 2026-10-17 RESUME LIST (paused by owner). 2026-10-24 catch-up: item 1 superseded by Flash 324; item 7 Battle Beast superseded by BB ultimate 324; Movement pack 322 replaces Loco190; gameplay patchset (item 3) has files on disk (patchset.json, apply/rollback) but no record of being applied - check before using; others still open:
  1. Flash254: fix ANIM-17 clipping (33 frames), run the head check, make the final-punch arm visible, revert the zoom FOV; then install (data in Blender/Flash254/game/data, not installed).
  2. Bane260: clear 9 small slides and 11 clipping frames, run the head check, re-split game/data; then install.
  3. Gameplay patchset (Blender/_audit/gameplay): build patchset.json from m1_patches + balance_patches with the owner decisions (pulls 0.35 s, M1 hitstun 0.3, parry 0.35, finisher on 4th hit capped 0.45, no gang lock, P2/P3/P4/P8/P9, balance P1-P16, guard fixes); apply with *_preGP backups and a bot playtest.
  4. M1 animation (gameplay/m1anim): fix the kick lift-off flick, the set-down and the fast joint frames; then pilot on Aang + Batman.
  5. Superman256: owner to decide on the airborne knee (ANIM-13).
  6. Non-mesh FX (Flash/Superman/Bane): play-mode visual check.
  7. Cutscenes: Battle Beast (animation fix + modules), Cyclops (animation), Doomsday (import + animation); then the remaining 23 heroes.


## SMASH: Ricochet (2026-10-18)
- Real two-client playtest not run (Studio MCP only runs solo play; Studio at ~29 GB private memory crashed on several playtest starts). Multiplayer flow verified only with the server-side fake-player harness (`ServerStorage.RicochetTools.MatchTest`).
- Visual review still needed in play mode for the latest kit/hero changes (Superman frost + laser aim line, GL wall/fist, Vader saber, Wolverine pounce, Cap's real shield orientation, Wonder Woman, Cyclops, Thanos, Deadpool, Naruto, Storm, Venom, Joker).
- Gojo is the balance outlier (~20% in bot-vs-bot) because the barrier is his only lever; owner decision needed (longer uptime vs keeping "brief barrier, long downtime").
- No new Figma frames were made; the UI reuses the existing Figma-exported Inked Steel assets. VFX Forge's editor was not operated; effects are native emitters/beams/trails reusing VFXLibrary165 templates.
- The place is in Team Create: everything sits in the session until the owner publishes. The one-time duplicate-reward check in the harness needs a re-run (the first run compared the wrong match id).

## SMASH: Backstretch (2026-10-18)
- No real play-mode or multi-client test yet: HUD, garage UI, input, prediction/reconciliation, rewards and mobile layout are only compile-checked and logic-reviewed. The race sim, bots, abilities and renderer were exercised headless and in edit-mode previews.
- Pitting/blowover feel comes from the fan wiki's description, not from playing Backstretch Battles. Tune `PIT_KICK`, `BLOWOVER_*`, `ROOF_*`, `BOT_AGGRO` in `bs/Config.lua` after the owner plays it. ~6.5 blowovers per 12-car race right now.
- Engine loop sound id 87787793166062 not verified. No music track. Ability icons are emoji, not Figma icons. No Blender/Figma assets authored. Car body is a third-party Creator Store model (17482985182).
- 12-car grid per the owner's spec (Backstretch Battles uses 18).
- 2026-10-18 physics rebuild: not yet run with two real clients (contact between two driver-owned cars). Air-lift blowovers are now rare (0 in two bot races); tune `AERO_LIFT` / `BOT_AGGRO` after the owner plays. The main game spams `UniverseMenu:951 attempt to index function with 'Visible'` in play mode (pre-existing, not Backstretch).

<!-- directed-production-20261019 -->
## 2026-10-19 — Directed production research gaps

- [Expansion and coverage](../../90%20Research%20Archive/Campaigns/Directed%20Production%20Expansion%202026-10-19/INDEX.md): literal 77,319-note / 259.8 GB target is not achieved; current batch counts are in progress.json.
- Installed Eclipse UI/build and full Blender exchange remain unverified because native screen capture timed out. Source-function tests are not an end-to-end transfer.
- Exact 1° and 120° FOV source-helper checks fail from boundary rounding in tested Blender 4.4.3 / companion v1.5.15; interior test values passed.
- Continuous source/candidate playback, audio review and authored Eclipse/Forge exercises remain unrun. Larfleeze motion lead unavailable; static evidence is labeled.
- Updated Claude instructions are on disk; an already-running session is not proven to have reloaded them.
<!-- /directed-production-20261019 -->

- Directed-production receiver follow-up: independently animated camera-parent parity failed in the isolated pinned-source fixture (4/2/0 unit errors at frames 0/12/24). Static-parent samples, sampled winding and timing passed. See [measured bridge checks](../../02%20R6%20Animation/Directed%20Production/Eclipse%20and%20Animation/03%20Measured%20Blender%20bridge%20checks%20and%20limits.md). No full Studio transfer is certified.

## 2026-10-20 — Sukuna 312: needs a live playtest

- [Sukuna](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Sukuna.md) 312 was checked with compile checks, numeric pose checks and Edit-mode stills from a stepped-clock harness. Nothing has been checked in Play yet. Things to watch: the X/C/V/G effects at normal speed (caster, victim and bystander views); the screen slash and FOV punch on hits; ReducedFlashes and HitFlash off; the red grade and vignette inside the domain; the Fuga arrow trail and smoke (the smoke was thinned after the last capture and not re-captured); feet during Fuga's step; the Q dash wake; the M1 4th-hit cut; FX135 F.Busy and frame time during the domain with several fighters (performance is unprofiled); repeated casts and dying mid-cast (pool reuse, no leftovers).
- Duel mode (Duel170H09) still uses the old Sukuna effects. There is no T ultimate for Sukuna.

## 2026-10-20 — MVP cutscene 314: needs a live playtest

- The [MVP cutscene](../../01%20Cutscenes/SMASH%20Production/MVP%20cutscene.md) has only been checked in Edit mode (syntax, full-timeline runs for 3 archetypes x 4 settings, cleanup, stills). Watch in Play:
  - normal-speed rhythm and the hit-stop feel;
  - the hand/foot trails in motion;
  - sounds;
  - skip at 1.5 s;
  - ReducedFlashes and Low effects;
  - finishing inside the 7 s Results with network delay;
  - mobile letterbox and banner;
  - real hero costumes and colours (fliers, heavies and agile heroes);
  - camera, HUD and mouse restored after the cut.

## 2026-10-20 — Sukuna 314 ultimate: needs a live playtest

- [Sukuna](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Sukuna.md) T (MALEVOLENT SHRINE) was checked with bake metrics and Edit-mode stills from a stepped-clock harness. Nothing has been checked in Play yet. Things to watch:
  - charge and cast with a bot target and with a player target, on both released maps;
  - HOLD310 teleport out and back;
  - damage lands once at 24.0 s;
  - the caster and victim views;
  - camera, HUD and mouse restored, including on death or leaving mid-cut;
  - the sounds and the two silences (0–2 s, 19–21 s);
  - ReducedFlashes, HitFlash off and Low effects;
  - frame time during the flurry (12.4–19 s) and the detonation (24–28 s);
  - target foot drift during the stagger at about 13.2 s.
- Owner import pending: `Blender/Sukuna314/out/SK314_FX.fbx` (shrine, skull, pool, crescents, fire shells, lantern, pillar) into `ServerStorage.OnDemand310.Sukuna314Assets.SK314.<Group>`. Until then the reused meshes and the part-built shrine ship.



## Render and physics pass 322r (2026-10-22)

- Play check outstanding: views, shadows, Kahndaq LOD at distance, swinging, combat hits near props, camera, lobby prompts, and Batcave arrival. See [Render and physics pass 322](../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Render%20and%20physics%20pass%20322.md#play-check-lead-not-done-yet).
- `workspace.B322_Water` (12) and `workspace.B322_Shell` (35) are unanchored, collidable MeshParts about 2,000 studs wide at the lobby and Metropolis origin, with no script references. Remove or place them before any playtest.
- Batcave `Preload322` world-ready step (Batcave 08 §7.2) is not implemented. A new player's first Batcave view can show meshes arriving.
- Decision pending: Batcave PersistentPerPlayer (saves returning players about 1.6k instances, 251 meshes and 86 textures). It needs a preload wait in `Tutorial321.place()` for the portal replay.
- 2026-10-24 - 324j Goku / Invincible kits: needs the owner's Play test (checklists in the two Upgrade 324 notes). Unverified in Play: FX135 cue arrival, Spirit Bomb carrier smoothness, Trails on moving fighters, frame time with several casters. Goku's v263 ultimate effects (GokuFX263) predate the non-mesh rule and were not audited.
- 2026-10-24 - 324p Invincible rework: needs the Play test (checklist in 04 Characters and Pop Culture/SMASH Roster/Invincible/Upgrade 324.md). Open: velocity launches and drags on real players, the Ground Zero carry near walls and slopes, the counter against projectiles, and bots in real fights. Fixed later the same day: the BotProfiles155 profile and the AbilityKind192 card colours (G is now close up) both follow the `Invincible324p` switch.
- 2026-10-24 - 324x Darth Vader kit: needs the owner's Play test (checklist in 04 Characters and Pop Culture/SMASH Roster/Darth Vader.md, 324x section). Unverified in Play: the choke victim held by AlignPosition/AlignOrientation on real players, the thrown saber's client path vs the server hitbox at high ping, the local Blur/ColorCorrection for the choked player, and the debris draw-in on uneven ground. No Battlefront II footage exists in the vault; motion follows the Vader research note and Maul's saber-throw cue.
- 2026-10-24 Flash 324 (unverified until Play): hanging debris / lightning / grade of the slowed run; Ctrl+S needed. Scale 1.6-2.0: 3-7 approach grazes (fist/foot cuts the bigger body's corner before landing), 1 target plant at 2.0 (728-756). The whole-run sprint clip still has 31-35 deg/60 Hz leg steps (unchanged in-game clip). [Build and QA](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Flash%20Ultimate%20324/02%20Build%20and%20QA.md)


<!-- studio-practice-20261024 -->
[Studio Practice Expansion](../../90%20Research%20Archive/Campaigns/Studio%20Practice%20Expansion%202026-10-24/INDEX.md): literal doubling remains open against the recorded 25,924-note/87.1 GB baseline. The local Blender toolkit is tested on synthetic fixtures, not a production hero or Studio round trip. Real-photo fSpy calibration, continuous playback/audio review of the new professional clips and loaded-skill verification in the user's active Claude session remain unverified. Those gaps are not blockers to using the completed notes/tools, but must not be reported as completed expertise.
<!-- /studio-practice-20261024 -->

## Loading repair 325 — 2026-10-24

- Warm Studio normal reveal, delayed immediate Skip, respawn, retry/deduplication and obsolete-map-report checks passed. Cold published-client CDN, mobile/low-end GPU and full real-arena entry timing remain unverified; do not present the 7.29s warm ready measurement as a universal join time.
- PBR source-image warming cannot certify Roblox's processed texture-pack rendering. Regenerate LobbyManifest325 after changing lobby geometry/materials and retain a first-reveal visual check.
- Existing unrelated audio/cinematic asset type failures (including 6510695035 and several 911.../912... IDs), OliverAiku preview failure, and world startup CPU/memory costs remain. A permanently unavailable required visual shows Retry, never false success.
- Save/publish remains the owner's step. [Implementation and evidence](../../11%20UI%20and%20UX/SMASH%20Production/Loading%20screen.md).


<!-- studio-second-pass-20261024 -->
[Tenfold research ambition](../../90%20Research%20Archive/Campaigns/Studio%20Practice%20Expansion%202026-10-24/Records/progress.json) remains unfinished. Second pass adds useful research and local tool evidence, while production animation quality, live Eclipse/Studio exchange, continuous footage/audio review and actual active-Claude skill usage still require their own evidence.
<!-- /studio-second-pass-20261024 -->


<!-- professional-knowledge-library-20261024 -->
## Professional Knowledge Library — remaining evidence limits

The [new library](../../90%20Research%20Archive/Campaigns/Professional%20Knowledge%20Library%202026-10-24/INDEX.md) provides references and proposed exercises, not demonstrated mastery. Native Claude skill loading must be verified in the actual session. Genre benchmarks, real-device optimization runs and production animation/plugin interchange remain task-specific work to execute when implementation is requested. The current pass does not claim continuous TikTok/video/audio review. Rich imported formatting and time-sensitive API behavior require checking the pinned/current upstream source as appropriate.
<!-- /professional-knowledge-library-20261024 -->

<!-- tool-integration-research-20261024 -->
## Tool integration follow-through

[Research and pilots](../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md) are complete as a selection package. Remaining implementation work: restore/verify Blender connection when needed; run small Eclipse/Forge transfer witnesses; validate native profiler/test invocation; evaluate documentation and intake candidates after connection. Context7/Firecrawl suggestions are not connection proof. Avoid duplicating existing tools or treating archived TestEZ as an actively maintained new default.
<!-- /tool-integration-research-20261024 -->
- 2026-10-24 Spider325X: cast it in Play vs a bot (contact, carry, pin, launch, VFX, whiff, block/parry). Risk: the victim clip runs to 2.02 after release at 1.15, so it may own the victim's body while walking for up to 0.87 s - shorten it to landing if visible.
- 2026-10-24 GL326 head: mask + lenses installed and verified in Edit (2026-10-25). Remaining: Play check of the corps recolours (LanternCorpsSuit115), and Black Lantern DeathEye313 eyes may double up with the lenses.
- 2026-10-24 Batman glide 326g: import BM326_GlideWing.fbx then re-run install_326g (copies it to Batman326Assets.GlideWing); Play-test list in Blender/Batman326Glide (2-player replication, ends, skins).
- 2026-10-25 Skins327: Play-check all 5. Points to check:
  - capes and cape hems swing;
  - Thor wristbands and boot stripes (the importer may have turned them);
  - Cap: heater shield on the arm; the throw still uses the base round shield;
  - Prime: belt oval Neon glare.
  Template-only tweaks (hair recolours, Thor helmet) must be carried into build_327s if the installer is re-run. Release to the public shop is the owner's call.
- 2026-10-25 Absolute326 v7: import the 3 FBX into Workspace.Absolute326Import.<Hero>, then run install_326s (dry run, then apply). Recolour the Superman/WW hair handles black. Check front, 3/4 and back, then in Play: Batman's CapeTethers motor plus the Glide326 hide, and Superman's limb welds. Staff-only until the owner releases.
- 2026-10-25 Visual checks owed once Studio renders again:
  - Skins327 after the 180° yaw fix: front, 3/4 and back of all 5, especially the Cap shield stripes and the GL Batman collar and shells.
  - Prime gold glints and glare in Play (glare size, not too busy).
  - After that, redesign GL Batman per the reference: slimmer, a green chest panel with a glowing ring collar, a cowl that shows the jaw, and a cape with green glowing edges. Also slim down OG Cap's sleeves and boots.
- 2026-10-25 UI327: the owner should look over the shop VIP card, VIP tags and filters. The hero cards' rounded beige borders, the rarity filter strip outline and the cyber window frame still use the old outline look. Extend the plate style if the owner wants it everywhere.
- 2026-10-25 Lantern327 skins: the owner should review all 8 in the shop and in a match.
  - Thor's face is the player's own (the base Thor beard/hair head pieces are hidden). His arms read a little pale lavender in lobby light.
  - Prime may be too bright for some maps.
  - Hair: KC and Absolute Superman use base Superman hair (the owner asked for quality catalog hair; a better UGC pick is still open).
  - GL Batman's ability names still use the Batman defaults (Yellow Lantern Batman has FEAR names in SpiderClient).

<!-- studio-mastery-eight-hours-20261025 -->
- Eight-hour studio mastery campaign remains in progress toward480 NEW active minutes. Continuous footage/audio review, further modeling/Forge/Eclipse/genre/tooling work, and live implementation benchmarks remain open. TikTok ordinary downloads failed; one post received four paused-frame inspections. DC clip unavailable and MK Omni-Man clip age-gated; no bypass attempted. [Research frontier](../../90%20Research%20Archive/Campaigns/Studio%20Mastery%20Campaign%202026-10-25/Research%20frontier.md).

<!-- studio-mastery-session002 -->
Studio mastery session002: complete uninterrupted real-life kick timing remains a gap because the selected official montage contains rapid cuts. Modeling has one synthetic Blender counterexample, not a production model or Studio round-trip. Actual Eclipse/Forge runtime parity, audio listening and live benchmarks remain untested. [Frontier](../../90%20Research%20Archive/Campaigns/Studio%20Mastery%20Campaign%202026-10-25/Research%20frontier.md).

<!-- studio-mastery-session003 -->
Studio mastery session003 narrowed the real-life action gap: a selected Kukkiwon kick has visible support and recovery with no observed cut across the dense interval. Continuous playback, audio and an actual R6 translation remain untested. New diagnostics expose false passes from endpoint-only contact, moving floors and incomplete frame statistics. No installed Eclipse/Forge conformance or live improvement claimed. [Frontier](../../90%20Research%20Archive/Campaigns/Studio%20Mastery%20Campaign%202026-10-25/Research%20frontier.md).

<!-- studio-mastery-session004 -->
Session004: Two Forge gallery effects were sampled beyond thumbnails, but their primitive composition is unknown; nonmesh adaptations are proposals. Pinned beam constant-branch/local-space questions remain unexecuted. Isolated Blender/glTF discrepancies do not certify Eclipse or Roblox import behavior. Continuous playback/audio, actual player tests and candidate authoring remain gaps. [Frontier](../../90%20Research%20Archive/Campaigns/Studio%20Mastery%20Campaign%202026-10-25/Research%20frontier.md).

<!-- studio-mastery-session005 -->
Session005: Eclipse producer samples can miss an off-grid pulse while raw curve metadata retains it; destination consumption is untested. Driver-only sampling and selective-digest limits need destination witnesses. Forge parent/constant/cache concerns remain static questions. The ring experiment checks mathematical centerlines, not rendering or cost. New sound notes use primary testimony, not actual listening. [Frontier](../../90%20Research%20Archive/Campaigns/Studio%20Mastery%20Campaign%202026-10-25/Research%20frontier.md).

<!-- studio-mastery-session006 -->
Session006: correct-looking source materials still need destination comparison. The current Roblox texture-specifications page contains both4096 and1024 limits; scope remains unresolved. Rigid support switching can create a jump in a proxy, but this does not diagnose the actual game. Offline contact/stream tests do not establish engine correctness or measured device cost. [Frontier](../../90%20Research%20Archive/Campaigns/Studio%20Mastery%20Campaign%202026-10-25/Research%20frontier.md).

<!-- studio-mastery-session007 -->
Session007: Forge public particle source reads template TimeScale in a timer while assigning emitted-object TimeScale; this is a static investigation question, not a confirmed installed-plugin defect. OneShot timing, particle ownership, fallback and cancellation require an actual safe preview. QA visit counts are not state coverage. Persistence fault models are not backend verification. [Frontier](../../90%20Research%20Archive/Campaigns/Studio%20Mastery%20Campaign%202026-10-25/Research%20frontier.md).

<!-- studio-mastery-session008 -->
Session008: Larfleeze remains without accessible reviewed motion in this campaign. Omni-Man samples are not continuous viewing or audio review, and the Invincible VS move demonstrations were not played. Camera/lifecycle witnesses remain offline models; public Trove source is not the installed implementation. Character and player-experience Claude exercises remain unattempted. [Frontier](../../90%20Research%20Archive/Campaigns/Studio%20Mastery%20Campaign%202026-10-25/Research%20frontier.md).

<!-- track-e-2026-10-25 -->
Track E research (2026-10-25): untested items. No catalog hair ids shortlisted yet (Superman forelock, Prime blond, OG Thor long blond); layered accessories on R6 unverified; the 3D-piece stud limits are estimates (measure YellowBatman099 in Studio); the replacement UI components and shading recipe are not drawn or owner-reviewed; no primary Fortnite/Valorant/Apex art-direction source found. [Track E](../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/INDEX.md).
- 2026-10-25 Track D non-mesh VFX: all 11 recipes in [Track D](../../03%20VFX/Claude%20Research/Nonmesh%20VFX%20Craft/INDEX.md) are untested. Still to verify in a test place: the VelocityPerpendicular ground-ring trick, beam semicircle orientation, Drag units and the same-frame Emit issue. The community battlegrounds tutorial sweep and the 2025-26 release-note sweep are pending (search budget ran out).
- 2026-10-25 Tools (track C), owner approval needed:
  - `~/.claude.json` runs `npx -y robloxstudio-mcp@latest`. That repo was archived 2026-06-06 after its npm account was lost. Pin `@2.6.0`, or pilot the maintained `@chrrxs/robloxstudio-mcp-inspector` fork.
  - Blender MCP runs unpinned `uvx blender-mcp` with telemetry on by default. Pin it and disable telemetry.
  - Plugins: allowlist by exact asset id and grep for backdoors after installs. Paid clones of free plugins and fake scanners are live in the Creator Store.
  - See [Top 15](../../13%20Tools%20and%20Plugins/Claude%20Research/Tools%20Plugins%20Integrations/INDEX.md).
- 2026-10-25 Vault hygiene: the whole-vault lint reports 408 broken markdown links, 147 broken wikilinks and 52 orphan notes, all from before the Claude Research Campaign (its tracks lint clean). Needs a cleanup pass.
- 2026-10-25 (Track L) Character Packs and paid random items: once the Robux credit packs are live, packs bought with Credits count as paid random items. Check that numeric odds show before Credits are spent, that a server-side PolicyService ArePaidRandomItemsRestricted path exists, and that the maturity questionnaire answer matches. The audit is unverified against live code. See [51](../../07%20Game%20Design%20and%20Combat/Claude%20Research/Design%20Balance%20LiveOps/51%20Character%20Pack%20paid%20random%20item%20audit.md).
- 2026-10-25 (Track L) Admin PACK LUCK slider changes a player's odds without updating the displayed odds. Proposal for the owner: limit it to staff or admin-granted Credits. See [52](../../07%20Game%20Design%20and%20Combat/Claude%20Research/Design%20Balance%20LiveOps/52%20Pack%20luck%20pity%20and%20per-player%20odds.md).
- 2026-10-25 (Track G) Owner decisions pending from the battlegrounds study: anti-gank burst for FFA, KO credit to top damage dealer, attacker recovery on blocked M1s, front-only block, Q M1-only invulnerability and startup-cancel, limited M1 feint, answerable G targeting startup, and whether short X/C/V vertical pops count as knockdowns. See [61](../../07%20Game%20Design%20and%20Combat/Claude%20Research/Battlegrounds%20Genre/61%20What%20Smash%20Universe%20should%20adopt.md) and [65](../../07%20Game%20Design%20and%20Combat/Claude%20Research/Battlegrounds%20Genre/65%20Proposed%20tuning%20sheet%20to%20test.md).
- 2026-10-25 (Track G) Unrecorded SMASH combat values to read from live config (read-only): M1 startup/active/box size, block angle and block movement speed, attacker recovery on blocked hits, whether the parry window is decided on the server, KO credit rule, health regen, ultimate charge from bots and on hero switch. Also confirm which game the owner's "Ability Arena" Inferno Charge clip came from.
- 2026-10-25 (track H) Platform items to verify:
  - Roblox's Avatar Joint Upgrade (Motor6D replaced by constraint joints) becomes mandatory by the end of 2026. Every R6 joint script (animation, ragdoll, cutscenes) needs checking before then.
  - The 2026 higher Creator Rewards payout for US adult players reportedly applies only to games set to R15. That's an owner business decision; don't use workarounds.
  - The default R6 Animate script may only speed up the default walk, which would explain custom walks not matching movement speed. Not yet confirmed in the current script.
  - Source: [H Roblox Animation Community](../../02%20R6%20Animation/Claude%20Research/Roblox%20Animation%20Community/INDEX.md).
- 2026-10-25 (track K) Combat engineering items to verify in live code (read-only first):
  - Knockdown recovery calls `Humanoid:ChangeState(GettingUp)` from the server after ownership returns to automatic. Per the API reference this is probably ignored for player characters (seen in the Cine189 export).
  - Whether live M1 code still tracks the chain only on the attacker. If it does, alternating attackers can extend control, which the 2026-10-17 rule forbids.
  - The single 40-per-second rate limit in SpiderCombatServer, and whether `value` is validated per action.
  - Proposed fixes and tests: [K Combat Systems Engineering](../../08%20Scripting%20and%20APIs/Claude%20Research/Combat%20Systems%20Engineering/INDEX.md), [K02](../../08%20Scripting%20and%20APIs/Claude%20Research/Combat%20Systems%20Engineering/K02%20Audit%20of%20the%20exported%20M1%20path.md), [K68](../../08%20Scripting%20and%20APIs/Claude%20Research/Combat%20Systems%20Engineering/K68%20Combat%20refactor%20roadmap.md).
- 2026-10-25 (track N) Maps and lighting to verify:
  - In Sept 2025 the light Range cap went from 60 to 120. Scripts that set Range above 60 now take full effect, so Gotham may be brighter and costlier than intended. Grep `.Range`.
  - "Technology=Future" has been replaced by LightingStyle/PrioritizeLightingQuality, which can't be set by script.
  - Metropolis is about 22k sq studs per fighter (suggested 8–15k) and lists only 2 spawns (rule: players + 2).
  - SLIM doesn't apply to R6 heroes.
  - Source: [N Arena Maps Lighting](../../06%20Maps%20and%20Worlds/Claude%20Research/Arena%20Maps%20Lighting/INDEX.md).
- 2026-10-25 (Track M audio research, proposals only, need owner approval): hero VO source files vary by about 21 LU (Supergirl about -34 LUFS vs Sentry about -14). A per-ID gain attribute would fix this without re-uploading. Combat and voice Sounds use no SoundGroup and there are no effects or music volume sliders. ElevenLabs instant-voice-clone lines may conflict with ElevenLabs' consent and under-18 policy (owner decision). See [Track M](../../12%20Audio%20and%20Voice/Claude%20Research/Combat%20Audio%20Voice/INDEX.md) notes 37, 62 and 70.
- 2026-10-25 (track I hero identity, proposals only, need owner decisions): hero notes still describe stuns, freezes, long binds or knockdowns on X/C/V/RMB for 21 heroes (9 more need hold-length checks); live code wasn't checked. Owner decisions: whether Sinestro's yellow constructs share Green Lantern's mesh exemption; a ≤0.35 s flash-freeze for Sub-Zero's X or slow only; moving Itachi's freeze to a G; moving Bowser's Flying Slam to G; Doctor Doom's undefined X and RMB. See [02 audit](../../04%20Characters%20and%20Pop%20Culture/Claude%20Research/Hero%20Combat%20Identity/02%20Control-denial%20audit%20of%20catalog%20moves.md) and [92 gaps](../../04%20Characters%20and%20Pop%20Culture/Claude%20Research/Hero%20Combat%20Identity/92%20Source%20ledger%20and%20gaps.md).
- 2026-10-25 (track P tools research, findings only, nothing changed): these leads come from the offline snapshot `Blender/_audit/src` (2026-10-24). Check each one against the live source before acting.
  - `ServerScriptService.SpiderCombat` around line 1865: `local wall=workspace:Raycast(...)` comes after a `--` comment on the same line. The declaration is commented out, so `wall` is nil and the claw flight never stops at walls.
  - selene `undefined_variable` hits:
    - `L` in ArmanChoreography132:1828 (`stepL=L`);
    - `dark` in ATrainSet163:740;
    - `SKID` in ATrainFX163:1435;
    - `active` in GothamClient175:306.
  - Limits watch: Cues135D and UniverseMenu each hold about 187 simultaneously live locals (the limit is 200). New installers must not add top-level locals to them.
  - Skins327 shirt seam outliers to check visually:
    - GreenLanternBatman, sides to back: about 38;
    - OGThor: about 26.
  - See [P25 selene](../../13%20Tools%20and%20Plugins/Claude%20Research/Tools%20Automation%20Recipes/25%20selene%20lint%20recipe.md), [P30 limits audit](../../13%20Tools%20and%20Plugins/Claude%20Research/Tools%20Automation%20Recipes/30%20Offline%20script%20limits%20audit.md) and [P56 texture validator](../../13%20Tools%20and%20Plugins/Claude%20Research/Tools%20Automation%20Recipes/56%20PIL%20clothing%20template%20validator%20and%20seam%20report.md).
- 2026-10-25 (Track O, unverified pipeline questions; scratch-place tests, owner present):
  - FBX settings conflict: 05 Models and Materials/Production Guides/Blender pipeline.md says embedded textures and Face smoothing; Blender/props_lib.py export() writes neither embed nor Face (Normals Only, bake_space_transform=True). Run the [axis and yaw test matrix](../../05%20Models%20and%20Materials/Claude%20Research/Stylized%20Modeling%20Texturing/14%20Axis%20and%20yaw%20test%20matrix.md) before changing either.
  - Does Studio keep custom (weighted) normals? Four-way cube test in [O 17](../../05%20Models%20and%20Materials/Claude%20Research/Stylized%20Modeling%20Texturing/17%20Smoothing%20and%20custom%20normals%20through%20import.md).
  - Does Reimport keep truth.json sizes and the per-MeshPart yaw? Test in [O 11](../../05%20Models%20and%20Materials/Claude%20Research/Stylized%20Modeling%20Texturing/11%20Reimport%20and%20stable%20mesh%20names.md).
  - Measure shipped props and lantern skin pieces (MjolnirHeld133, VibraniumShield116Held, YellowBatman099) to replace estimates in the Track O recipes.
- 2026-10-25 Vault hygiene update: a later whole-vault lint reports 819 broken markdown links, 147 broken wikilinks and 68 orphans, none in campaign tracks. The count rose from the earlier 408; new tracks may have exposed links into old notes. Needs a cleanup pass.
- 2026-10-25 Track J (cinematography) unverified items. These are research proposals only; nothing was changed in the game.
  - Read-only audit of UltimateClient101, CineRig122 and CityShoulderCamera: render priority, Focus updates, FOV, movement restore, and interruption paths. See [J 54](../../01%20Cutscenes/Claude%20Research/Cinematography%20Trailers/54%20Render-step%20priority%20and%20camera%20conflicts.md) and [J 55](../../01%20Cutscenes/Claude%20Research/Cinematography%20Trailers/55%20Handing%20the%20camera%20back%20to%20gameplay.md).
  - Test whether a remote-set PointLight is lost when Focus stays at the player ([J 47](../../01%20Cutscenes/Claude%20Research/Cinematography%20Trailers/47%20Roblox%20camera%20control%20fundamentals.md)), and the near-plane clipping distance for fist-to-lens shots ([J 20](../../01%20Cutscenes/Claude%20Research/Cinematography%20Trailers/20%20Foreshortened%20fist-to-lens%20perspective.md)).
  - Record what bystanders currently see during an ultimate ([J 66](../../01%20Cutscenes/Claude%20Research/Cinematography%20Trailers/66%20What%20bystanders%20see%20during%20a%20cinematic%20ultimate.md)).
  - Owner decisions needed: Hulk "Meteor Crash" behaviour, the Doctor Strange green Eye accent, and the letterbox target ratio (2.2:1 proposed).
- 2026-10-25 CONFIRMED in the 2026-10-24 snapshot: SSS.SpiderCombat line 1865. `-- 241: slow enough to watch the claw fly;local wall=workspace:Raycast(clawPos,step,rp(c))`: the comment swallows the raycast, so the claw never stops at walls. Fix: move the comment to the end of the line. Apply in Studio with a backup once Studio is open.
- 2026-10-25 Studio was found CLOSED during the overnight research. If the owner hadn't saved, today's live changes may be lost (Lantern327 skins, GL Batman, UI327 plates, the GL mask, the Skins327 yaw fix). Check on reopen whether UltimateBackups `*_preLantern`, `*_pre327gb` and `Arcade310_preui327` exist.
- 2026-10-25 Pumpkin Hollow skybox: Roblox absolute face directions (Ft=-Z, Lf=+X) still need a Studio check. On upload, look at +X from a rooftop: the moon should be there. If it shows at -X, set SkyboxOrientation=(0,180,0). Also check the faces after Roblox compression. Details: `Blender/Halloween328/Figma/Skybox/README.md`.
- 2026-10-25 Pumpkin Hollow flat art: not yet seen in Studio. Check the window-card emissive level under Bloom (threshold 1.6), the stained-glass alpha on the chapel and mausoleum, and the bunting horizontal tiling after upload and compression. Moderation was visual only (no OCR installed); there are 0 TEXT nodes in Figma. Details: `Blender/Halloween328/Figma/FlatArt/README.md`.
- 2026-10-25 Pumpkin Hollow review loop: no group has passed yet. Latest scores:

  | Group | Latest score(s) | Round |
  |---|---|---|
  | HousesA | 7.0 / 6.8 / 6.3 | r2 |
  | HousesA2 | 6.8 / 6.5 / 6.9 | r2 |
  | HousesB | 7.1 / 7.2 / 6.5 | r2 |
  | HousesB2 | 7.5 / 7.2 / 7.5 | r3 |
  | Ground | 6.8 | r2 |
  | StreetKit | 7.7 | r3 |
  | Mansion | 7.4 | r2 |
  | ChapelBarn | 6.0 | r2 |
  | Nature | 5.9 | r1 |
  | Decor | 7.2 | r1 |
  | CemeteryPark | 6.1 | r1 |

  Fix lists have been sent to every group. Recurring defects are now written as rules in `Blender/Halloween328/BUILDER_COMMON.md` §11–12: zero facets, collision following the mesh, no letter shapes, renders from the final FBX, and the collision box convention.
  - **Integration to-dos:** `Integrate/tools/make_collision.py` and `lua/build_collision.lua` must apply `roll` as a trailing Rz (Ry·Rx·Rz), as §12 says. Studio import, collision feel and performance are untested.
- 2026-10-25 Pumpkin Hollow window FX: not yet seen in game. After integration, upload the ghost sprites, fill CONFIG.ghostImages/peekImage, and Play-test that the flicker reads, the ghost stays clipped to the window, the frequency feels rare, and performance holds with all panels active.
- 2026-10-25 Top G Vault import ([index](../../90%20Research%20Archive/Campaigns/Top%20G%20Vault%202026-10-25/INDEX.md)): owner to decide on the excluded "Top G Graph Music" Obsidian plugin (it autoplays YouTube in a hidden webview and loads a remote TradingView script; not recommended). Basename ambiguity remains: 108 imported and 33 existing basename-only wikilinks now have more than one candidate, mainly API pages duplicated by the Roblox Development Encyclopedia. Source defects were left as they are: 6 missing `_assets` image embeds, 8 non-file links, 28 ambiguous internal wikilinks. The Fast Game Kit Luau was neither run nor reviewed.
- 2026-10-25 Avengers Tower Christmas X329: pre-production brief drafted; building waits for H328 integration. Open: the 8 owner decisions in brief section 15; MapOffset (6000, 900, 6000) to be checked in Studio; greybox contact-time test (walkable area is about 25k studs² per fighter, above the Track N band, so the compact-octagon fallback may be needed); quality-tier API for the VFX culling is unverified; the film and game-art references are URL-only and were not viewed.
- 2026-10-25 Pumpkin Hollow follow-ups:
  1. ~~Decor kit~~: done 2026-10-25. Porch and step snaps checked visually on 7 lots; the N116 cat was fixed. The other 14 lots haven't been viewed.
  2. **Mansion door lanterns:** no PointLights yet (the lanterns are merged into bigger meshes).
  3. **Lobby Sky:** the original was lost in the preview mishap and replaced with a default Sky. The owner may restore it from version history if it looked different.
  4. **Textures:** some new textures were still being processed by Roblox, and one TexturePack rate-limit hit happened (retried after the reset). Re-check for white surfaces.
  5. **Real map vote:** not tested through the actual vote and round flow, including the arena lighting path. The manual test used a clone.
  6. **Polish list:** in `Blender/Halloween328/Review/*_r3/r4.md`. HA3, HB1, HB3 and HB5 are integrated below the 7.5 bar.
  7. **Owner must press Ctrl+S.**

## Top G Vault full-edition asset parts (2026-10-25)

- 23 of 30 parts are not downloaded: 05, 07–11, 14–30 (more Poly Haven 1k and 4K Pro, all Poly Haven Roblox-Ready assets, the VFX mesh pack, Roblox Docs). Checksums are in `C:/Users/hayks/Downloads/SHA256SUMS.txt`; verify before extracting. See [Asset Library](../../15%20Asset%20Library/Community%20Library/Asset%20Library/INDEX.md).
- Incomplete at missing-part boundaries: Steel Frame Shelves 03 (1k) and Modular Electricity Poles (4K Pro) have no FBX; Pine Sapling Small (1k), Watering Can Metal 01 (4K Pro) and Coast Line 02 (4K Pro) may be incomplete. Re-catalog when parts 05, 07, 11 and 14 arrive.
- No checksum mismatches. `stream-test.zip` in Downloads (57,867 bytes, 20 notes) is not listed in SHA256SUMS.txt and was not extracted; owner to decide.

<!-- studio-mastery-session010 -->
Session010: three recovered video files are video-only and sampled, with no continuous playback/audio. Fourteen static Blender renders demonstrate occlusion and metric limits, not game collision/performance. Actual R6 authored takes, engine import and Claude/player evaluation remain open. Helper usage-limit failures persist; no retry or overlap time credited. [Campaign frontier](../../90%20Research%20Archive/Campaigns/Studio%20Mastery%20Campaign%202026-10-25/Research%20frontier.md).

<!-- studio-mastery-session011 -->
Session011: Eclipse controls were sampled in creator footage, not operated in the installed plugin. Synthetic Blender pivot success does not establish production R6 transfer, balance or visual polish. No continuous playback, audio or Claude evaluation. Meet the Spy download unavailable due to sign-in/age gate; no bypass attempted. [Frontier](../../90%20Research%20Archive/Campaigns/Studio%20Mastery%20Campaign%202026-10-25/Research%20frontier.md).

<!-- studio-mastery-session012 -->
Session012: no live performance capture, game optimization, authored R6 take, continuous viewing/audio, installed Forge test or Claude evaluation. Stronger RAG requested and implementation pending. [Research frontier](../../90%20Research%20Archive/Campaigns/Studio%20Mastery%20Campaign%202026-10-25/Research%20frontier.md).

## 332 (2026-10-26)
- Flash Shoulder Charge: watch at normal speed in a real match (the test arena kept getting interrupted by bots/respawns; an unknown driver cast M1/G on the idle test player).
- Portal tutorial/parry: Play-check the normal-speed parry timing with a new account.
- Credits ×2: review shop prices against the doubled earn rate.

<!-- smashbrain-rag-20261026 -->
RAG2026-10-26: Local retrieval implemented and evaluated; neural semantic retrieval, independently graded generated answers and confirmed loading by a live Claude session remain unverified. Media links still require actual inspection. [Guide](../../14%20Studio%20Production/Studio%20Playbook/SmashBrain%20RAG.md).

- 332 maps on demand: measure join time and client memory on a real (cold, networked, mobile) client. Studio timings are within noise.

- Glide331: test with replication lag, stairs/drops, interrupts mid-glide, Doom/Ock players, Steve pearl, Terminator in a live match; bot plain dash is ~15.3 studs.

- Haymaker v5: owner normal-speed viewing; step dust 1.93/2.15; f16-18 launch push polish (reviewer r3 item 1).
