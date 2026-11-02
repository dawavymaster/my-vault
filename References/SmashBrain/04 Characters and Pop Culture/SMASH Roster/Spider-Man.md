---
title: "Spider-Man"
tags: [hero, marvel]
aliases: [SpiderMan]
---
# Spider-Man

## Identity
- Franchise: Marvel
- Internal id: `SpiderMan`
- In-game display name: SPIDER-MAN
- Role/title text: WEB ACROBAT (from DuelCatalog158)
- Colour: RGB 225, 241, 255
- Duel mode style (DuelCatalog158): Web pulls and acrobatics create close pressure during brief reflex boosts.

## Stats
- Health: 200 (base HP; +100 on 2026-10-11)
- Speed tier: standard (walk 16, sprint 26, SpeedPolicy135)
- Base punch (M1) damage: unknown

## Movement
- Flight: no flight toggle in the catalog (legacy hero; unknown).
- Speed: walk 16, sprint 26.

## Moves
| Key | Move | Description | Damage | Cooldown (s) |
|---|---|---|---|---|
| X | Arachnid Mode | unknown | unknown | 30 |
| C | Web Tornado (reworked 2026-10-12: web whirlwind drags enemies in, burst) | unknown | unknown | 18 |
| V | Web Slam (reworked 2026-10-12: yank, overhead lift, ground slam) | unknown | unknown | 18 |
| G | Tornado Slingshot (2026-10-12) | Tornado kick knocks the target back, twin webs slingshot them into a super punch (knockdown). | 14 + 30 | 22 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

Duel mode kit (DuelCatalog158, 2D duel mode; damage is on the duel health scale, not the arena scale):

| Key | Move | Description | Duel damage | Duel cooldown (s) |
|---|---|---|---|---|
| X | Arachnid Mode | Focus for 4.5 seconds: +10% damage and +13% speed. The cast can be punished. | 0 | 12 |
| C | Web Tornado (reworked 2026-10-12: web whirlwind drags enemies in, burst) | Strike within 8 studs 8 times for 97 total damage. Spacing outside the reach punishes the commitment. | 97 | 8 |
| V | Web Slam (reworked 2026-10-12: yank, overhead lift, ground slam) | Catch within 23 studs, draw the opponent closer, then strike for 83 total damage. Guard prevents a free approach. | 83 | 9 |
| G | Aerial Finisher | Lift a nearby opponent with 2 rising hits for 173 total damage; 7-stud reach. | 173 | 20 |
| Q | Web Zip | Advance 16 studs through the lane and strike once for 32 total damage. A miss leaves recovery. | 32 | 6 |

## Special
- Special key move: unknown (legacy hero, not in the shared catalog).

## Ultimate
**Current (2026-10-16): v255 "WEB OF MANHATTAN" (rework, 40 s)**: 100 damage at 33.40 s (full-speed final kick). Source: [CONTRACT.md](../../../Blender/Spider255/CONTRACT.md).
- Beats: spider-sense 0.4, face web 2.1, dropkick 3.0 + flurry, knee 4.6, uppercut 5.6, zip up and cut to the NYC canyon 6.8; swing chase towing the foe (anchors 7.5/9.56); glass punch 10.8 (crack), wall run 11.2, spin kick 12.8; rooftop fight 13.95-18.6 around the water tower (hits 15.0-17.8), tower burst 18.6; web bombs 19.6/19.9/20.2 pin the foe to the billboard 21.0; dive, webs to both spires 23.4, slingshot stretch 24-27, launch 27.0, two physics swings, foe falls 32.2, final kick 33.4, street web catches him 33.5-33.95, perch/hang 34.55-40, cover 39.5.
- Modules: SpiderChoreography255 / SpiderStage255 (golden-hour NYC canyon from Spider255Assets.City) / SpiderFX255 (web strands from the web track, splats, sense lines, comic stars, glass crack + shards, water burst, web bombs/nets, wind streaks, street web placed from data meta) / SpiderDirector255 + Spider255Data. Config: retime override 40 s / 33.4 (appended before Config.ForHero; the in-table edit was lost when Studio reloaded); client V132.SpiderMan = SpiderDirector255 (the V132 priority table overrode the earlier SpiderDirector122 swap, so v255 was not actually live until 2026-10-16 late). Preview checked: swing chase, glass punch, rooftop/water tower, slingshot, street web. Backups ServerStorage UltimateConfig101_pre255, UltimateClient101_pre255. QAUlt188 OK.

**Previous (replaced 2026-10-16): v122/132**
- Name: WEB OF MANHATTAN
- Duration: 33.97 s
- Damage: 100 at 33.47 s (impact at 29.57 s)
- Config: UltimateConfig101

**Beats:**
Most beat times are computed when the swing trajectories are simulated at load:
- Shots 1-3: swings in, three-point landing.
- Shots 4-5: spider-sense, dodge, yank, flying knee.
- Shots 6-7: punch through glass, run down the wall, spin kick, knee drop.
- Shot 8: a web bomb opens into a net.
- Shot 9: slingshot. Shots 10-11: pursuit and overtake.
- Shots 12-13: dive into the street web.
- 29.57 final kick; about 30.97 perch; about 31.37 the quip; fade to black from about 33.47 (damage). Other exact times: unknown.

**Effects:** Domed web splats, lumpy web tip, a strand-wrapped web bomb, a shattered-glass crater, spreading spider-web glass cracks, comic starbursts, zigzag spider-sense lines, glass shards (14, or 6 on Low).

**Modules/director:** SpiderDirector132, SpiderChoreography122, SpiderStage132, SpiderFX122 (patched), CineRig122, CinematicMath101.

## Skins
- Venom: cosmetic variant. Source: Skin089.
- Symbiote Spider Man: cosmetic variant. Source: Skin089.
- Spider-Man 2099 (Legendary, 1150 price): Midnight-blue Miguel O'Hara suit, crimson faceplate, forearm talons and a translucent web cape. Source: Skin133.
- Spider-Man Noir (Legendary, 1150 price): Textured black mask, stark white eyes, fedora, raised collar and fitted overcoat. Source: Skin133.
- Scarlet Spider (Epic, 950 price): Ben Reilly-inspired scarlet mask, pale lenses and blue sleeveless hoodie. Source: Skin134.
- Miles Morales (Legendary, 1200 price): Black-and-crimson web suit with sculpted angular white eye lenses. Source: Skin134.

## Status
- Ultimate: The G2 install notes (undated) say none of the October 2026 rework has been run in Roblox Studio yet. If the importer adds a SurfaceAppearance, energy meshes may look flat.
- Legacy hero: kit comes from CopyCatalog133 and its own server script, not from HeroCatalog084, so descriptions, role text and per-move damage are unknown here.
- Other known issues: none recorded in the sources.
- Defined or referenced in: CopyCatalog133, Duel170H_SpiderMan

Related: [Heroes index](INDEX.md), [Marvel heroes](Marvel.md)

## Proposed cinematic brief — 2026-10-11
The owner requested a highly detailed new [Spider-Man cutscene prompt](../../01%20Cutscenes/Production%20Guides/Spider-Man%20cutscene%20prompt.md). It proposes a 32-second Web of Manhattan sequence, including detailed background art, mandatory Figma texturing, Blender animation and necessary assets, subagents, and reuse or careful sourcing of VFX. This is a writing-only proposal; it has not replaced the existing cutscene or changed gameplay animations.

## 2026-10-11: WEB OF MANHATTAN (Spider197) build started
Owner: "look at this and make it" with the [Spider-Man cutscene prompt](../../01%20Cutscenes/Production%20Guides/Spider-Man%20cutscene%20prompt.md) plus five recorded voice lines (copies in `12 Audio and Voice/References/spider197-audio/`; job copies `Blender/Spider197/audio/`, durations 2.69/2.04/1.88/0.91/2.35 s). Job folder `Blender/Spider197/` (SHARED.md pins modules SpiderDirector/Choreography/Data/Set/FX/Sound197, 32 s timeline, damage 22.70, dialogue cues, anchor names). Builders: lead (choreography/camera/director), environment + Figma textures, FX + sound + subtitles; reviewer after a preview exists. Old SpiderDirector132 route stays until the new one is installed and verified.

## Gameplay voice lines (2026-10-11)
Owner: occasional lines heard only by the Spider-Man player. `StarterPlayerScripts.SpiderVoice197` (LocalScript, SoundService, local only). Triggers: new-round spawn (player attribute RoundJoinedAt change, 75%), kill (RoundKOs increase, 45%), successful Web Slam (FX remote "Slam" with attacker = me, 35%), Web Tornado cast (FX "Tornado", 30%), knocked down (own KnockdownUntil, 40%). 12 s global gap, 30-60 s per-line cooldowns, no lines during a cinematic. Asset ids are read from `ReplicatedStorage.SpiderCombat` attributes `SpiderVO_Spawn/Kill/WebSlam/WebTornado/KnockedDown` (uploaded, see Blender/Spider197/AUDIO_IDS.md). Files: `12 Audio and Voice/References/spider197-audio/SP_VO_*.mp3`.

## 2026-10-11: Spider197 FX, sound and subtitles (built locally, not installed)
- `SpiderFX197`: webs from the wrist grip attachments with fired/taut/slack states and splats on solid anchors; a compact bundle that opens into a deformable N1..N4 net lattice (thick perimeter, radial supports, light weave) whose hub follows the target's root, with fixed anchors and damped settling; spider-sense as thin directional pale marks; restrained kick accents at 9.55 and 22.70 (dust ring, radial mark, 2-3 frame flash); gravel, brick grit, paper scraps and motes. Respects ReducedFlashes and EffectsQuality.
- `SpiderSound197` + `SpiderSubtitle197`: one dialogue table (ids DLG_01..05 still `rbxassetid://0`); subtitles in Montserrat with a charcoal backing and a gold accent. Figma: [SP_Subtitle_Desktop](https://www.figma.com/design/blDbLDPmg9K9ps3ry86QF2/SmashUniverse-Hero-Cards-191?node-id=48-98). Uses `Subtitles` / `DialogueVolume` attributes, which the settings UI doesn't have yet.
- Meshes: `Blender/Spider197/FX/out/Spider197_FX.fbx` (WebSplat, WebTip, WebBundle, DustRing, ImpactMark); falls back to the C189 meshes, then to parts.

- 2026-10-11: Owner: voice lines slightly more frequent. SpiderVoice197 now Spawn 85%/50s, Kill 60%/30s, WebSlam 45%/25s, WebTornado 40%/25s, KnockedDown 50%/22s, global gap 9s.

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/Spider-Man.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->

- 2026-10-16 fluidity re-author: arena trimmed from ~11 actions in 6.8 s (dropped duck/cartwheel, spinning heel, twin-web pull, push-off backflip); haymaker gets a 0.5 s wind-up; combo jab-cross-hook with a settle; roof fight gets ~19% more screen time (axe kick dropped, flash kick gets a crouch); skating jog replaced by a web-zip to the parapet; 540 apex spin replaced by one controlled turn; strikes ease into contact; feet auto-plant; hit-stop now 2 frames at 33.40 (contact unchanged to match the server timing). Joint steps >30 deg 435/72 -> 0/5; Euler flips 9 -> 1; floor-sliding feet 96/88 -> 43/55. Note: a local repair spread big jumps over up to 8 frames on ~10% of arm frames. Old data ServerStorage.Spider255Data_prefluid.

<!-- motion-atlas-character-research -->
## Current research route — 2026-10-17

[Version-specific combat profile](../Motion%20Atlas/Character%20Combat%20Profiles/Spider-Man%20-%20elastic%20routes%20and%20readable%20acrobatics.md) · [Related production exercise](../../14%20Studio%20Production/Motion%20Atlas/Production%20Bridges/02%20Parkour%20support%20becomes%20a%20readable%20web%20route.md) · [Current owner R6 standard](../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)

These are sampled-reference studies and proposals, not a new live-game audit or moveset change. Current G-only control-denial and non-mesh VFX rules take precedence over conflicting historical descriptions above.
<!-- /motion-atlas-character-research -->

<!-- directed-production-20261019 -->
## 2026-10-19 — Character direction study

[New reference study and original scene exercise](../Directed%20Production/Character%20Direction/05%20Spider-Man%20-%20web%20anchors%20and%20action%20handoffs.md). Sampled visual evidence and production proposals only; no moveset, roster or live-animation change.
<!-- /directed-production-20261019 -->

## X Haymaker Charge 325X (2026-10-24, installed in Edit, not saved)
- **What it is:** replaces Arachnid Mode. The owner asked for the Ability Arena "Inferno Charge" clip at 0:05.38-0:07.40, made to look exactly like it minus the fire. See the [reference and beat sheet](../../91%20Shared%20References/Reference%20Collections/Spider-Man%20X%20punch%20reference%20%28Inferno%20Charge%29.md).
- **Sequence:**
  - Run-in with the fist charging.
  - A skimming lunge, pitched about 55 deg, legs tucked and trailing.
  - Contact at 0.52 s.
  - A 6-stud carry, a skid at 0.89 and a pin.
  - Release at 1.15 s: a point-blank blast and knockback launch (60 studs/s forward + 22 up, about 13.5 studs).
  - Control returns at 2.02 s.
- **Rules and numbers:**
  - The hold is 0.63 s, an approved exception; KnockdownGuard206 clamps it to 0.65 for this move only. No knockdown, no stun.
  - Damage 6 + 22. Cooldown 14 s pre-scale, 15.4 s in game (owner approved).
  - A whiff costs 0.45 s of recovery. A parry stuns Spider-Man; a block takes chip damage.
- **Modules:** `SSS.SpiderX325` (server), `RS.SpiderCombat.SpiderXFX325` (non-mesh air, force and dust VFX), `RS.SpiderCombat.SpiderClips325X` (Blender-baked clips: attack 2.02 s, victim 1.50 s, whiff 1.20 s), plus hooks in SpiderCombat, Config, KnockdownGuard206, Cues135D, SpiderMotion316, SpiderClient, BotProfiles155, CopyCatalog133, UniverseMenu and IsagiClient.
- **Kill switch:** the `Spider325X=false` attribute on `RS.SpiderCombat` brings Arachnid Mode back.
- **Backups and undo:** backups are `UltimateBackups.*_pre325x`; undo with `Blender/Spider325X/game/rollback_325x.luau`.
- **Tested:**
  - Install dry run clean; 10/10 scripts patched.
  - In Play, both modules load with no errors from 325X.
  - Clip gates: 0 joint steps over 30 deg outside strike frames, slide 0.0495 or less, clipping 0.086 or less, contact gap 0.
- **Not yet tested:** the move itself in Play (cast against a bot), the VFX look, and network smoothing.

<!-- spider-316-kit -->
## Update 316 (2026-10-20): kit makeover, Part A

Brief: [Spider-Man makeover - director prompt](../../01%20Cutscenes/Production%20Guides/Spider-Man%20makeover%20-%20director%20prompt.md), sections 1-5, 7, 8 and 9 (kit). The T ultimate (section 6) belongs to a separate agent, which reuses the web module below. Owner override for X (2026-10-20): Arachnid Mode gets a heartbeat screen effect and a feral, "lost control" run. Damage, cooldowns, hit shapes, forces and server timing are unchanged. The server still owns every hit.

### Reference receipts (viewed this pass)
| Move | Reference | Taken |
|---|---|---|
| Idle / M1 | Marvel's Spider-Man 2 reveal (`01 Cutscenes/Cinematic Atlas/Showcase staging studies/Frames/ZRhJT2nmvA4/targeted-1.jpg`): 80 s airborne over an opponent, 84 s grounded with space between, 88 s low spider crouch; Spider-Man combat profile (vault) | a light bladed ready stance; grounded jab and cross; a distinct finishing silhouette (two-hand launcher); no target lock or relocation |
| M3 kick | `Combat Animation Studies/Evidence/WAvVdlrHAKA-kick-sheet-00.jpg` (Hwoarang, 39.5-41.4 s); [owner kick standard](../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md) | knee chamber, straight support leg, torso counter-lean at full reach, re-plant |
| X feral / sense | SM2 reveal 88 s (low, wide spider crouch); brief text for Ditko spider-sense lines (no comic page viewed) | hunched predator pose, jagged sense squiggles |
| Webs | SM2 reveal 434 s (`ZRhJT2nmvA4/00434.000s.jpg`): a thin, bright, taut line with a darker edge against the sky | an inked strand texture (light core, blue-grey edge) so a web reads on bright sky; taut lines straighten and thin |
| C / V / G / Q | brief text (Insomniac web whirl, Raimi yank, slingshot, web-zip); no matching clip in the local library | radial web fire and recoil, twin taut webs, slingshot load, whip release |

Limits: still frames only, no audio, no Spider-Verse footage viewed (none is in the local library). Comparisons: [Media/Spider 316/Compare](Media/Spider%20316/Compare).

### What changed
- **`RS.SpiderCombat.SpiderWebs316`** (new, client, shared): the elastic web system. Its API is documented at the top of the module:
  - `W.fire{from,to,...}` returns a line handle with `:tension(k)`, `:yank(p)`, `:snap()`, `:cut()`, `:release(t)` and `:retarget(spec)`.
  - Also `W.net{...}`, `W.cocoon{...}`, `W.splat(...)`, `W.wrist(char,side)`, `W.colorFor(char)`, `W.surface(...)`, `W.clear()`, and `W.Step(dt)` with `W.manual` for Edit-mode previews.
  - Each line is a Catmull-Rom chain of 4 Beams (2 on Low) through pooled Terrain attachments. It is tapered (thicker at the anchor) and uses an inked strand texture.
  - Each line has damped springs: a gravity sag when slack, a travelling wave on fire, a recoil packet on stick, a 23/31 Hz vibration on yank, and an overshoot whip on snap.
  - A splat is a decal disc that squashes in, plus a burst of strand particles.
  - A net is a radial-and-ring lattice whose nodes are springs; it stretches, then wobbles to rest.
  - Caps: at most 16 lines (the oldest is snapped). Everything is pooled and cleans up.
  - Skins: Venom and Symbiote webs are black; Noir webs are warm grey.
- **`RS.SpiderCombat.SpiderFX316`** (new, client): every kit visual. It is installed by `Cues135D.Init` and sets `shared.SpiderFX316`, which makes `SpiderVC218FX`, `SpiderG215FX` and SpiderClient's web cues stand down.
  - Kill switch: set the module attribute `Enabled=false` to keep the old visuals.
  - Cue names and timing are unchanged:
    - `SpiderVC218` webhit / slam / tornado / tick / burst
    - `SpiderG215` spin / kick / web / yank / punch
    - `Arachnid`, `WebZip`, `WebMiss` / `WebPull`, `WebJump`
  - Hooks: `Hit.SpiderMan` (M1 star, halftone puff and streaks; a THWACK! card on the 4th hit), `Watch.CombatPoseAt` (M1 limb trails, M4 twin thwip, ZipLand dust), `Watch.ArachnidUntil` and `Watch.SwingAnchor310` (swing wind streaks).
  - Impact frames are a short desaturated, darker grade plus a halftone screen. With ReducedFlashes they become a soft vignette; with HitFlash off there is nothing. They replace the old white full-screen flashes. Onomatopoeia (THWACK!, POW!) is UI text in Oswald Bold.
- **X Arachnid Mode** (owner override):
  - On cast, everyone sees jagged squiggles around the head, a halftone pulse ring and a one-beat desaturation.
  - For the whole mode, everyone sees a dark red outline Highlight and, while running, dark red wisps from the hands and eyes.
  - The heartbeat is on Spider-Man's own screen only. It is a "lub-dub" at 88 bpm, rising to 124 bpm for 2.5 s after a hit or a KO. Each beat tightens a dark red vignette, creeps faint veins in from the corners, pulls the FOV by 2°, adds a contrast/desaturation thump and plays a low thud pair.
  - With ReducedFlashes the vignette stays, the colour thump is dropped and the FOV pull is 0.8°.
  - It stops at once when the mode ends, on death, in a cinematic (`Cinematic101Active`), on a new character or in the lobby.
- **Animation:** `RS.SpiderCombat.SpiderMotion316` (installed last on `RosterMotion`; kill switch `SpiderMotion316.Enabled=false`) plus `SpiderClips316`. The clips are baked by `Blender/Spider316/kit/spider_kit.py` on the anim178 R6 rig (authoring copy `spider_kit316.blend`).
  - Clips: `Spider316_Idle`, `_M1` jab, `_M2` cross, `_M3` spinning back heel (planted on the left foot), `_M4` two-hand web uppercut, `_Arachnid`, `_Tornado`, `_Slam`, `_Sling`, `_Swing`, `_Zip`, `_ZipLand`, `_WebPull`, `_WebJump`, `_FeralIdle` and `_FeralRun`.
  - The feral run is played at speed / 24 studs per second, so a planted sole keeps pace with the ground. It blends in while `ArachnidUntil` is active and blends back out over about 0.25 s.
  - The approved gait (Loco190) is untouched outside the mode.
- **`SSS.SpiderCombat`:** Spider-Man's M1 uses the 4-pose chain, as Gojo's does (`Punch1..4`, pose names only; the hit window, damage and combo counter are unchanged).
- **`Swing310`** (client): Spider-Man's Q rope is now a SpiderWebs316 line. It fires, sticks, goes taut while he swings and snaps with a whip on release. Batman's cable is unchanged.
- **`VFX181.OWN.SpiderMan=true`:** the generic cast and hit layer skips Spider-Man's ability hits.
- **Backups:** `ServerStorage.UltimateBackups/{Cues135D,RosterMotion,VFX181,Swing310,SpiderClient,SpiderVC218FX,SpiderG215FX,SpiderCombat}_pre316`.
- **Textures** (PIL, no text; `Blender/Spider316/kit/tex316.py`, IDs in `tex/ASSET_IDS.md`):
  - inked web strand `112878274702198`
  - web splat `108696183532523`
  - halftone puff `105411083166878`
  - halftone ring `86784558679368`
  - halftone screen `122276474872693`
  - comic star `123477108226564`
  - sense squiggle `75332019930349`
  - heart vignette `137508500974897`
  - veins `130823010711448`
- **Mirrors:** `Blender/Spider316/kit/game/*.lua`. The Edit-mode harness is `ServerStorage.SpiderKitPreview316`.

### Control denial (G-only rule): report, nothing added
The existing C and V already move opponents. They were not changed, and no relocation was added.
- **C Web Tornado** (`SpiderVC218Server.Tornado`): enemies within 13 studs get a `LinearVelocity` swirl that drags them in and around, and the burst throws them out.
- **V Web Slam** (`SpiderVC218Server.Slam`): the target is set to PlatformStand with WalkSpeed 0 and is reeled in by CFrame into the kick.

Both predate this pass (218) and break the vault's G-only rule, so they are the owner's call.

### Measured (baked clips, 30 fps; `Blender/Spider316/kit/out/kit_report.json`)
| Clip | Contact | Max joint step / frame | Sole drift (studs) | Lowest corner | Contact miss |
|---|---|---|---|---|---|
| Idle | - | 1.1° | 0.002 | +0.006 | - |
| M1 jab | 0.10 s | 50.5° (strike) | 0.05 | -0.10 | 0.68 |
| M2 cross | 0.11 s | 54.7° (strike) | 0.03 | -0.11 | 0.27 |
| M3 back heel | 0.16 s | 76.5° (retraction) | 0.016 (support) | -0.10 | 0.72 |
| M4 web uppercut | 0.12 s | 75.9° (strike) | 0.002 | +0.005 | 0.29 |
| Arachnid | - | 46.6° (the head snap) | 0.005 | 0.00 | - |
| Tornado (2 turns on the left foot) | - | 59.7° (arm fire) | 0.001 | +0.007 | - |
| Slam | 0.68 s | 86° (hammer) | 0.004 | +0.002 | 0.41 |
| Sling | 1.32 s | 68° (landing) | 0.064 (landing) | -0.02 | 0.32 |
| Feral idle / feral run | - | 5.5° / 35.4° | 0.001 / planted-sole error 0.00 at the authored speed | +0.007 / -0.025 | - |

How to read the table:
- Contact miss is the distance from the striking limb end to the authored contact point on an opponent 3.1 studs ahead. The rigid R6 arms reach about 2.6-2.8 studs with planted feet, so contacts land fully extended on a slightly closer opponent.
- Steps over 30° happen only on strike, snap and landing frames. The server's 0.075-0.185 s M1 window leaves 2-3 strike frames.
- The M2/M3 lowest corner (-0.1) is a foot-block corner twisting with the torso yaw. The sole centres stay pinned.

### Edit-mode stills ([Media/Spider 316](Media/Spider%20316))
These are stills from the `SpiderKitPreview316` harness: grey test dummies in classic-suit colours on the Metropolis avenue, not the real costume.
- 01 idle; 02-05 M1-M4 contacts (05 shows the halftone impact frame)
- 06 X cast squiggles; 07 heartbeat at peak; 08 and 09 feral run (side, behind)
- 10 C; 11 and 12 V haul and impact; 13 and 14 G load and POW impact; 15 Q swing
- 16a-d web fire, stick (sag + splat), tension (straight, thinner), snap; 17 net stretch

Checked in the harness:
- **ReducedFlashes:** no grade, a soft vignette, the heartbeat colour thump off, FOV -0.8°.
- **HitFlash off:** no impact frame.
- **Cleanup:** no `SpiderWebs316`, Terrain attachments, screen UI or `SpiderHeart316` left after teardown.

Not shown in the stills:
- The THWACK!/POW! billboard cards exist by code but don't render in Edit-mode captures.
- The snap still (16d) is 0.07 s in, when the line has already whipped back to the anchor.

### Needs the lead's Play check
- Cue arrival and timing on players and bots.
- The M1 4-chain blends at real speed.
- The feral run's foot pace at sprint and walk speeds and the blend back to Loco190.
- The heartbeat FOV alongside CityShoulderCamera and Swing310's FOV.
- The swing rope from the local swinger and from remote players.
- Skins: symbiote webs, and Highlight count with many Spider-Men.
- 60 fps with several Spider-Men.
- No sound was reviewed by ear; existing Sound135 names were used.
<!-- /spider-316-kit -->

<!-- spider-316-ult -->
## Spider 316 T ultimate: "WEB OF MANHATTAN", the 316 cut

Brief: [Spider-Man makeover - director prompt](../../01%20Cutscenes/Production%20Guides/Spider-Man%20makeover%20-%20director%20prompt.md), sections 1-4, 6-9 (Part B, 2026-10-20). Built on the Gojo 315/316 template. Edit-mode verified only; **Play is untested**.

**Name decision:** kept **WEB OF MANHATTAN** (the owner's existing T name; the Spider-Verse language is the style, "SPIDER-VERSE STRIKE" was not adopted).

### Shots as built (32 s, 30 fps, 960 frames; one damage event at the flying kick's contact, 23.10 s)
The full table is written back into [the brief, section 6](../../01%20Cutscenes/Production%20Guides/Spider-Man%20makeover%20-%20director%20prompt.md#shot-list-as-built-316-2026-10-20). In short:
- S1 0-2.55: spider-sense freeze, comic panels, backflip over the punch.
- S2 2.55-5.20: thwip, yank, flying double kick (THWACK!).
- S3 5.20-8.95: three bounds to the edge, the leap of faith (camera upside down, the body on 2s, the title caption).
- S4 8.95-15.0: four swings, corkscrew, front flip, the hero pose at the bottom of the arc (11.97).
- S5 15.0-18.5: the web-bomb pins the target in a web across the canyon; barrage; panels; zip; superhero landing.
- S6 18.5-22.0: twin webs to the spire needles, the walk back, the longest hold.
- S7 22.0-22.6: release.
- S8 22.6-25.3: the flying kick through the web (**23.10 damage**), the wall crack, the fall.
- S9 25.3-32: the street-net catch, the upside-down hang on a lamp post, the quip, cover at 31.5.

Two deliberate changes from the brief: the S5 pin is a web strung across the canyon (not a billboard or water tower), and S6 starts on the roof behind the two spires (the spires are the slingshot's fork). Both keep the "through the net" finisher and the fall to the street.

### Reference receipts (review mode: sampled stills and vault notes; no film or game footage played)
| Shot | Reference | Taken | Not copied |
|---|---|---|---|
| S1 | Marvel's Spider-Man 2 reveal (ZRhJT2nmvA4), frame 80 s (`01 Cutscenes/Cinematic Atlas/Showcase staging studies/Frames/ZRhJT2nmvA4/00080.000s.jpg`) | the body arcing over the opponent's attack line | the symbiote suit |
| S2 | the same, 84 s; the vault [combat profile](../Motion%20Atlas/Character%20Combat%20Profiles/Spider-Man%20-%20elastic%20routes%20and%20readable%20acrobatics.md) | grounded spacing before the strike; every web has a deliberate anchor; the strike follows from the body position | forced relocation in ordinary moves (this is the T) |
| S4 | the same, 434 s and 438 s | one long line to a high anchor; the camera low behind the swinger, with a landmark in frame | Miles' green electric trails |
| S3, S1 panels, S8 cards | brief section 1 (Into the Spider-Verse: leap of faith, panels, onomatopoeia, halftone) | the upside-down fall, the comic page split, the printed impact frame | no Spider-Verse footage exists in the local library; these follow the brief's text |
| S6 | brief section 1 (Insomniac slingshot finisher, McFarlane spaghetti webs) | the giant slingshot load as the longest hold | same caveat as above |
| S9 | the Raimi upside-down pose (brief); the owner's recorded lines `12 Audio and Voice/References/spider197-audio/SP_DLG_02/03/05` (texts from `Blender/Spider197/SHARED.md`) | the hang beside the netted target; three of the owner's lines, captioned only while they play | the 197 script's other lines |
| Kicks, crouch | [R6 crouches and kicks owner standard](../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md) | thighs pitch into the torso; the brace is a lunge | splits |
| City | `Blender/Spider255/CONTRACT.md`, `env/city.py`, the city blend (raycast probes) | geography, roof heights, the spire needles, lamp posts | the v255 golden hour (316 is blue hour) |

### Build
- **New:** `RS.SpiderCombat.SpiderData316` (+12 row modules), `SpiderChoreography316`, `SpiderStage316`, `SpiderFX316U`, `SpiderDirector316`; `ServerStorage.SpiderUltPreview316` (the Edit-mode harness; it dresses the preview with `RosterWardrobe` and borrows `OnDemand310.Spider255Assets` as a temporary clone). Mirrors: `Blender/Spider316/ult/game/*.lua`.
- **Edited:**
  - `UltimateConfig101`: a 316 block after the v255 retime. `Heroes.SpiderMan` = WEB OF MANHATTAN, Duration 32, AuthoredDuration 32, ImpactAt = DamageAt = 23.1, Staging.PlaceAt 31.4 (was 40 / 33.4).
  - `StarterPlayerScripts.UltimateClient101`: `V132.SpiderMan = need("SpiderDirector316") or need("SpiderDirector255") or need("SpiderDirector197")`. V132 has priority over the old hero chain, so 316 is what plays.
  - `CinemaCues264`: `Q.Spider316` (Sound135 ids only, hush = contact, vo rows for the owner's three lines).
  - `RS.SpiderCombat` attributes `SpiderVO_DLG02/03/05` (the owner's 2026-10-11 uploads; checked loading at 2.04 / 1.88 / 2.35 s).
- **Backups:** `UltimateBackups/UltimateConfig101_pre316`, `UltimateClient101_pre316` and `CinemaCues264_pre316` already existed (made by the Gojo 316 pass, so they predate both Gojo 316 and this change); per the rule they were not overwritten. Restoring them would also undo Gojo 316.
- **Assets:** no new mesh import. The city is `Spider255Assets.City`, already streamed by `AssetStreaming310` (`SpiderMan={"Spider255Assets"}`), so no `Spider316Assets` folder was needed. Debris are brick Parts (physical). Every energy and web effect is non-mesh.
- **Textures (PIL, abstract only, no text):** halftone puff `96608237924204`, comic burst `76341461797581`, spider-sense strip `136211599374717`, halftone screen `129671112926145`, wall crack `88407561963793`; blue-hour sky Ft/Bk/Lf/Rt/Up/Dn `72384619289809`, `70715513304140`, `123808862188835`, `82882610448211`, `122612123169008`, `122125139357806`. Source: `Blender/Spider316/ult/tex/sp316_make.py`, `sp316_sky.py`. Reused: VFXTextures181 (shock ring, spark streak, wind strip, smoke puff, trail, spark dot) and the 314/315 focus, speed and vignette sheets.
- **Web system:** every web is `SpiderWebs316` (`W.fire` + tension/yank/snap/cut, `W.net` for the pin and street nets, `W.cocoon`, `W.splat`), played from `SpiderData316.webs/.nets`. Origins are `W.wrist` on the double; anchors are raycast facade points baked in Blender (the swing anchors, the needles, the strand anchors). The FX kills only its own handles on exit (never `W.clear()`).

### Measured (bake checks) and Edit-mode verification
- Joint steps over 30°/frame: 13 for Spidey, all 30-34° (kick snaps, the web-bomb and strike throws, the zip-landing flip); none for the target. Planted-foot drift max 0.022 studs/frame. No body part inside the city geometry.
- Contact witness at 23.10: both soles 0.06-0.09 studs outside the target's torso (ANIM-15). The S2 double kick: 0.00 / 0.22.
- Camera: aim steps over 4°/frame only on the declared THWACK whip (3.47-3.53), two swing-chase frames (10.9, 14.8), the release ride (22.1) and right after contact (23.13-23.17). The lens never comes within 0.6 studs of the city or 0.3 of an actor, and never passes through a wall between frames.
- Edit-mode harness:
  - a full 0-32 s run with no errors; the three captions attach from the played lines;
  - Bloom Threshold 1.25; at most one light at a time, brightness 1.78; at 23.12 the impact grade is warm (Brightness -0.06, never white);
  - ReducedFlashes: no grade swap and no halftone, a vignette pulse instead. After that probe, the double-kick light was also suppressed under ReducedFlashes; that patch was not re-probed;
  - teardown leaves nothing in Workspace, the Camera or Lighting.
- Stills (the real Spider-Man costume via RosterWardrobe, one head): [Media/Spider 316/ult](Media/Spider%20316/ult) (15 stills, `00 contact sheet.jpg`, `Compare/` side-by-sides for S1 and S4, the Blender previs sheet and the texture previews). Stills 10 and 11 were taken before the final 1-stud move of the roof mark.
- Static: no CollisionFidelity, RenderFidelity or other plugin-only writes; no mid-line `--` comments.

### Not done / open (needs the lead's Play check)
- Nothing has run in Play: the camera, HUD and mouse restore; the HOLD310 trip; the damage at 23.10 on a bot and on a player; the audio mix and hush; 60 fps (unprofiled); the remote set at (90000, 1600, -90000) under StreamingEnabled.
- The webs read thin at swing distance in blue-hour light (`SpiderWebs316` fixes LightInfluence .7 / LightEmission .12; the FX uses wider widths instead).
- The swing chase covers less distance than an Insomniac swing, and the target's long launch arc is cartoon physics (stated).
- Skins: only the classic suit was seen in Edit. Miles, 2099, Noir, Scarlet and symbiote doubles need a Play look (the web tint follows `W.colorFor`).
- Requests for `SpiderWebs316` (not edited): a per-line `light`/`emission` option; a `splatLife` option for long-held lines; a public `h:destroy()` (the FX uses `Line:kill`); `W.surface` uses RespectCanCollide, so it ignores the CanCollide-false cutscene sets (the FX passes explicit normals).
<!-- /spider-316-ult -->

<!-- spider-317-ult -->
## Update 317 (2026-10-20): the T after the owner's Play test

Owner feedback (verbatim): "The cutscene just doesnt work, the webs dont look good, the leg movement is weird. … do spidermans iconic swinging, make the swinging faster its WAAYYYY too slow." Then: "Remove the comic thwack effects. Just make it regular hit effects." The webs stay `SpiderWebs316`; the kit agent made them opaque, and the cutscene does not override web transparency.

**"Doesn't work": what was broken**
- SpiderMan still carried the v197 in-arena `Staging` profile. The server **rejected the T** wherever it could not find a 6×7×14 floor box ("Not enough open ground here for WEB OF MANHATTAN"). At 31.4 s it also moved both real bodies to staged marks. 316 plays in its own remote set with the HOLD310 trip, like Gojo 315 and Sukuna 314, so the 316 config block now sets `Staging = nil`.
- Defensive changes:
  - `SpiderDirector316:Update` runs inside a pcall: on any error it warns once and restores the camera, HUD and Lighting, so nobody is left stuck.
  - `SpiderStage316` places any city group that `AssetStreaming310` delivers late (it rescans every 0.5 s and removes the fallback slabs once the city is complete).
- No Spider316 error was found in the output log (it was truncated to the end of the session), and the `SpiderWebs316` API is unchanged.

**Swinging (iconic and fast)**
- The start moved to the roof of the west tower at z 280–340 (y 140), so the chase has ~380 studs of canyon.
- The leap of faith is shorter: 6.45–7.46, with the camera upside down and the body on 2s.
- The chase is a real rope pendulum at 240 Hz:
  - gravity 118 studs/s², a pump down the arc, the rope shortening 12 %;
  - release when the travel turns upward, a short flight, and the next web fired 0.07 s before the attach;
  - a corkscrew or tuck flip after every 2nd/3rd swing;
  - a lateral steer keeps the arcs inside the canyon.
- Measured:

| Swing | Attach | Release | Hand / side |
|---|---|---|---|
| 1 | 7.46 | 8.41 | R / east |
| 2 | 8.82 | 9.58 | L / west |
| 3 | 9.99 | 10.61 | R / east |
| 4 | 10.85 | 11.67 | L / west |
| 5 | 12.07 | 12.84 | R / east |
| 6 | 13.24 | 13.95 | L / west |
| 7 | 14.07 | 14.75 | R / east |
| bomb swing | 14.75 | 16.52 | L / west |

- Release to release is 1.0–1.2 s, including the tricks. Speed runs from ~40 studs/s at the tops to ~100 at the bottoms (v316 was ~25–30).
- The bottom-of-arc hero shot is at 11.15. The chase stays at 100–140 studs, alongside the tumbling target.
- The camera tethers behind and below (smoothed), and the FOV opens from 56° to 72° with speed. Wind streaks run with his speed.
- Poses: the web arm on the line, the free arm out for balance, legs together, tucking forward into the bottom and extending at release.

**Legs:** every airborne pose now has symmetric, together legs (no scissoring). Tucks are capped at 92° (no leg through the torso), and the kick chamber at 98°. The caster's springs are stiffer (1.6), and the walk-back and landings keep planted feet (max drift 0.024 studs/frame). Steps over 30°/frame: 11, all 30–36° (kick snaps, throws).

**No comic treatments:** the THWIP/THWACK/POW cards, halftone frames and puffs, comic burst, comic panels, the title caption box, focus/speed-line UI and spider-sense squiggles are gone (the freeze is a dolly push-in with a sound sting). Hits are now:
- a 2-frame warm flash (orange at 22 %, never white; ReducedFlashes/HitFlash off: a vignette pulse);
- a flare, a shock ring, sparks and dust; one light ≤ 1.78;
- a camera punch and shake;
- a 2-frame hit-stop on both kicks, plus 0.3 s of slow motion **after** the final contact (the approach stays full speed; one warp for bodies, camera and FX; audio on the real clock);
- added crack layers on both kick sounds.

**Edited (backups `UltimateBackups/*_pre317`):** SpiderChoreography316, SpiderStage316, SpiderFX316U, SpiderDirector316, SpiderData316, UltimateConfig101 (`Staging = nil`; still 32 s, DamageAt 23.1), CinemaCues264 (swing cues follow the `swings`/`releases`/`tricks` list events).

**Verified in Edit:**
- a full 0–32 run with no errors;
- the UI holds only the vignette, flash, letterbox, subtitle and fade;
- the flash is warm; ReducedFlashes gives no flash and no light;
- teardown leaves nothing behind;
- contact witness 0.01 / 0.11 studs; no body or lens inside the city.

**Not verified:** Studio's 3D viewport stopped rendering after the Play session (captures are a dark frame with only the letterbox), so the only 317 visual is the Blender previs sheet, which shows every shot from its own camera: [317 previs](Media/Spider%20316/ult). The 316 stills in that folder are superseded. Play is untested.
<!-- /spider-317-ult -->

<!-- spider-318-ult -->
## Update 318 (2026-10-20): the T quality pass

Backups: `UltimateBackups/*_pre318` (SpiderData316, SpiderChoreography316, SpiderStage316, SpiderFX316U, SpiderDirector316). SpiderMotion316 and SpiderClips316 were not touched.

**Bugs found and fixed**
- **The grey opening:** the director now preloads `Spider255Assets` (ContentProvider) as soon as the folder exists, and holds a black frame (the sound keeps playing) until the set is placed: at most 0.6 s more for textures, at most 2.5 s if the set never arrives. It then fades up over 0.25 s. Verified in Edit.
- **"He curves around a building randomly":** the kicked target used to fly a Bézier spline. It now flies one ballistic arc out over the canyon, clear of the deck edge (the old arc clipped it at 4.7 s). Spidey's leap of faith goes after him: he catches him on a tow web from the right hand at 6.40, and tows him through the chase like a weight on a leash (below and behind, a damped swing, never whipping over his head). At 15.00 he slings him up into the web-bomb net.
- **"He swings from under a building":** anchors used to be placed at a fixed height and could land below a roofline or on a set-back face. Every web is now raycast-validated against the real city mesh:
  - it is on a vertical face;
  - it is at least 20 studs (four body heights) above his hand, with a clear line from the hand;
  - each swing is picked by simulating it (about 0.8 s on the rope, the street pace, height under the rooflines, alternating walls, no stall on the rope);
  - where the blocks are too low he dives until an honest web exists.
- **Lens and blocking:** the tow put the target in front of the chase camera. The tether now rides beside and above him with headroom for the web, and keeps 10 studs from the target.

**Checks** (`sp_anim316.py` bake):
- 7 swings, release to release 1.0–1.4 s, 40–89 studs/s; arrives at the web-bomb at z −109 (goal −110);
- no body or lens inside the city; contact witness 0.01 / 0.11;
- camera rotation ≤ 7° per frame except an 8° whip at the kick (3.5 s);
- 10 joint steps over 30° (all deliberate snaps: the yank, the kick, the throw).

**Animation fixes from the review:**
- C6 keeps the kicked target's arc in frame;
- the S8 fall falls with them (both at body size), and the street net eases in at the end;
- the slingshot hold builds (he sinks back, and the strain speeds up and grows).

**Reference per shot.** All of these are from memory, and the timestamps are approximate; only the SM2 reveal frames in `Compare/` were traced from footage.

| Shot | Reference |
|---|---|
| S1 freeze and dodge | *Spider-Man* (2002), the school-hallway fight with Flash, a slow-motion spider-sense dodge (~0:38) |
| S2 thwip, yank, double kick | *Spider-Man 2* (2004), the train fight: a web yank into a two-foot kick (~1:23); the Insomniac PS4 E3 2016 reveal for the yank-kick rhythm |
| S2–S3 kicked arc, then the tow catch | *Spider-Man 2*, the bank fight: a thrown civilian caught on one web line mid-fall (~0:58) |
| S3 leap of faith | *Into the Spider-Verse*, "What's Up Danger" (~1:27): the upside-down camera and the city rising |
| S4 chase | the *Spider-Man* (2002) closing swing (~1:57); the PS4 E3 2016 opening swing (dive, then catch a web at the bottom); Miles' final swing in *Into the Spider-Verse* (~1:50) for the camera riding beside him |
| S4 hero shot | the low pass under the camera at the end of *Spider-Man* (2002) |
| S5 web-bomb pin | *The Spectacular Spider-Man*, villains webbed to walls; the web bomb is a PS4 gadget |
| S5 zip and three-point landing | the PS4 E3 2016 reveal |
| S6 slingshot hold | no single source (the brief's idea); the strain beat is timed after the *Spider-Man 2* train-stop (~1:28) |
| S7 release | Miles' final swing in *Into the Spider-Verse* (the lens rides behind him) |
| S8 kick and fall | the *Spider-Man 2* train fight (a kick into a wall); the *Spider-Man* (2002) falling-catch staging |
| S9 upside-down hang | the *Spider-Man* (2002) upside-down hang (~1:40) |

**Review:** every shot was rendered at normal-speed sampling (6–8 frames per shot, from its own camera) in Blender over the real city mesh, then fixed and rendered again. The strips are in [Media/Spider 316/ult](Media/Spider%20316/ult), as `318 review 1-4`. Studio's viewport still renders dark, so there are no Studio stills.

**Verified in Edit (harness):**
- a full 0–32 s run, director alive the whole way, no errors;
- the opening holds black until 0.6 s, then fades up;
- the warm flash only at the kick and the contact;
- teardown leaves nothing.

**Not verified:** Play. The new tow line uses the shared SpiderWebs316 (`yank` at 6.40, `release` at 15.00).
<!-- /spider-318-ult -->

<!-- spider-317-kit -->
## Update 317 (2026-10-20): owner feedback after Play

Backups: `UltimateBackups/*_pre317` (SpiderWebs316, SpiderMotion316, SpiderClips316, VFX181, SpiderClient, SpiderVC218FX, SpiderG215FX; the lead made SpiderFX316_pre317).
- **Modelled webs (dropped):** the owner withdrew the request. A test FBX and preview are in `Blender/Spider316/kit/out/Spider316Webs*`, unused. Nothing was installed.
- **Opaque webs:** SpiderWebs316 now uses an opaque strand texture (`80963139231692`) in off-white #F2F2EE, LightEmission .04, LightInfluence .9, default width .3. This covers lines, nets and cocoons, so the cutscene gets it too.
- **C, V and G restored** to their pre-316 visuals and animations:
  - SpiderVC218FX and SpiderG215FX are back to their `_pre316` source.
  - SpiderFX316 no longer handles SpiderVC218, SpiderG215, WebMiss or WebPull.
  - SpiderClient draws the V miss again.
  - SpiderMotion316 no longer maps SpiderWebTornado216, SpiderWebSlam216, SpiderTornadoSling or WebPull, so the old SpiderVC218Clips and SpiderG215Clip play.
  - `VFX181.OWN` is back to Sukuna and Gojo only.
- **No comic effects:**
  - No onomatopoeia cards, halftone freezes, comic stars or Ben-Day puffs on hits. Regular hits come from VFX181 again; the M4 finisher adds a small shock ring, dust and a light shake.
  - The X and ZipLand ground pulses are a plain soft ring.
  - Checked by code: a 4th-hit M1 creates no BillboardGui, TextLabel or screen UI.
- **Feral run re-authored:**
  - Legs, hips and torso are the approved regular run (Loco190 Run190, `BlenderClips178.SpiderMan.Run`): world leg swing −95° back / +56° forward, identical to the regular run. The old feral run swung −17°/−24° back and +44°/+74° forward.
  - The menace is in the upper body: head low and locked forward, arms clawing opposite the legs (slow reach, fast rake back, claws turned out), and a stride roll.
  - Plants are those of the regular run. Playback rate = speed / 20.75 studs/s (the sole speed measured at contact).
  - The feral idle has more breathing, sway and claw flex.
- **Stills:** [317 run](Media/Spider%20316/317%20run) are Blender renders of the baked rows at 4 phases, regular vs feral. Studio's viewport capture came back blank this pass. The feral run still needs the lead's Play check.
<!-- /spider-317-kit -->
- 2026-10-20 (318): owner, "make the arms more normal when he's running in arachnid mode".
  - Spider316_FeralRun's arms now use the regular run's own arm pump (opposite arm to leg), with at most 6° of extra forward reach at the front of each swing. World arm swing is +98°/−98°; the regular run is +92°/−98°.
  - The raised claws and the rake are gone. The menace stays in the hunched torso, the low locked head and the stride roll.
  - The feral idle's arms hang loose with a small sway; the claw flex is gone.
  - Backup: `UltimateBackups/SpiderClips316_pre318`.
  - Renders: [318 run](Media/Spider%20316/318%20run).
  - The veins were removed by the lead (heartbeat code untouched here).

<!-- spider-319-ult -->
## Update 319 (2026-10-21): the T rebuilt from a clean sheet

The owner rejected the 316–318 cutscene outright ("Just rework the entire spiderman cutscene. COMPLETELY NEW"). v319 is a new 26 s cinematic, planned shot by shot from traced references before it was built: [the plan and the as-built notes](../../01%20Cutscenes/Production%20Guides/Spider-Man%20makeover%20-%20director%20prompt.md), "Part B v319".

**Story.**
1. Spider-Man perches on the tall east tower and spots the target on a rooftop far down the avenue.
2. He dives, and four swings carry him down the avenue.
3. He zip-kicks the target, wins a short brawl (a sway, jab, cross and spinning heel kick), launches him with a rising kick and web-whips him over his head onto the roof edge.
4. A web-yank flying kick (the ONE damage event, 16.30) sends the target in one straight arc across the canyon into a billboard.
5. Three pin shots stick him to it. Spidey zips across, falls backward off the top edge and hangs upside down beside him for "That should hold. Nice view, though."

**References per shot.** "Traced" means drawn from frames in the vault: the Insomniac *Marvel's Spider-Man 2* gameplay reveal (2023) and the Marvel Rivals *Friendly Neighborhood* trailer (2024), extracted at 10 fps. The film and show references are from memory with approximate timestamps.

| Shot | Reference |
|---|---|
| S1 perch | traced, SM2 reveal 120 s |
| S2 the target | adapted from SM2 reveal 75–92 s (the yard wide) |
| S3 dive | memory, *Into the Spider-Verse* "What's Up Danger" (~1:27) |
| S4 swing (chase camera) | traced, Rivals 18.3–18.8 s |
| S5 release | traced, Rivals 18.9–19.3 s |
| S6 down the canyon | traced, Rivals 19.3–20.8 s |
| S7 zip strike | traced, SM2 reveal 80 s (pounce), 558–562 s (slide), 566 s (knockback) |
| S8 brawl | traced, Rivals 14.8–15.3 s; memory, *Spider-Man 2* (2004) train fight (~1:23) |
| S9 launch and web-whip | traced, Rivals 15.5–15.9 s; memory, *Marvel's Spider-Man* (2018) web throw |
| S10 yank kick | traced, Rivals 26.4–26.7 s |
| S11 across the canyon | memory, *The Spectacular Spider-Man* (Rhino) |
| S12 pinned | memory, PS4 wall-stick |
| S13 zip across | high crane, closest to Rivals 19.3–20.8 s |
| S14 the hang | traced, Rivals 34.4–35.9 s; SM2 reveal 615 s (two heads) |

**Geography check** (`check319.py`, automated, final data): 0 failures.
- Every web is on a real surface. Swing webs are 19–35 studs above the hand, with 0 blocked samples.
- Both launches are pure ballistic arcs (sideways acceleration ≤ 0.01).
- Nobody and no lens is under or inside a building; every shot's subject is visible.
- No jumps or screen flips at cuts; planted feet slide ≤ 0.068.

**Fixes from the reviews.** The as-built notes in the brief list every fix per shot, from the Blender per-shot strips and 10 fps filmstrips. The main ones:
- the S2 POV was blocked by a tower;
- the S8 fighters were too close;
- the hand on the anchor's side now swings;
- the hang is in front of the board;
- the contact beats are snapped to frames.

**Studio (Edit only):**
- New modules: `SpiderData319` (+12 row modules), `SpiderChoreography319`, `SpiderStage319`, `SpiderFX319U` and `SpiderDirector319`; the harness is `ServerStorage.SpiderUltPreview319`.
- `UltimateClient101`: V132 SpiderMan = 319, then 316, then 255.
- `UltimateConfig101`: 26 s, DamageAt 16.3, no Staging.
- `CinemaCues264`: `Q.Spider319`, with the owner's three recorded lines.
- Backups: `UltimateBackups/*_pre319` (UltimateConfig101, UltimateClient101, CinemaCues264).
- Lead's 318 note, "the opening sat on a blurry sky": the placed city parts are MeshParts that download on first use. `Stage:Ready()` now waits until every city mesh is fetched, and the opening holds black (sound plays) until then, at most 3 s. The haze is lighter.
- Lead's note on the look-alike target: the target's double gets a cool rim light and Spider-Man a warm key (PointLights ≤ 1), and the roof shots keep them on opposite sides of the frame.
- Head z-fight: the double's classic Head stays hidden under the mask (re-asserted on the double).

**Verified in Edit (harness):**
- a full 0–26 s run with no errors and no web-system warnings;
- subtitles only while the lines play;
- the warm flash only at the zip kick, the slam and the damage kick; ReducedFlashes gives no flash and no light;
- the hit light peaks at 2 and fades in 0.3 s;
- teardown leaves nothing.

**Not verified:** Play (the lead's check), the opening hold on a cold client, and the look in Studio. The viewport still renders dark, so the stills are the Blender previs: [Media/Spider 319](Media/Spider%20319).
<!-- /spider-319-ult -->

<!-- spider-320-ult -->
## Update 320 (2026-10-21): the billboard pin holds

The lead's Play test of 319 found two problems in the pin shot. The pin strands vanished about a second after the shots, and the dark crack decal read as black strands.

**What changed in `SpiderFX319U`** (backup `UltimateBackups/SpiderFX319U_pre320`):
- The crack decal is gone; the crash into the billboard is sparks, a ring and dust.
- Each pin shot now leaves real strands from his limbs to the billboard, with splats at the board ends: two from each arm (web1, web2) and one from each leg (web3).
- A cocoon wrap goes across his chest at web3 + 0.18 s.
- All the strands are opaque off-white from the shared web system. There are 6 lines plus the cocoon, under its 16-line cap, and none is released before the scene ends.

**Verified in Edit:** 6 pin lines and the cocoon stay alive at 18.6, 19.5 (the crane), 20.5, 21.5, 23.0 and 25.4 s, with no warnings and nothing left after teardown.

**Subtitle:** "Little too slow!" at 18.10 s is the intended beat (right after the second pin shot) and runs to 20.14 s.
<!-- /spider-320-ult -->

<!-- spider-323-ult -->
## Update 323 (2026-10-23): "The Last Train", the new T cutscene (installed, not yet played)

Built from the 323 prompt: [05 Build sheet](Spider-Man%20Ultimate%20323/05%20Build%20sheet.md), with every step recorded in [06 Build log](Spider-Man%20Ultimate%20323/06%20Build%20log.md).

- **What it is.** WEB OF MANHATTAN, 28.5 s, with one damage event at 17.00 (the web-yank flying kick). Beats: the perch, the leap of faith, one web swing onto a moving monorail, a rooftop fight with hit-stops (60 fps), the slow-motion spider-sense, the vault, the finisher, the runaway train and the web brake (the stop), ending on the web over Manhattan.
- **Modules.** `RS.SpiderCombat`: `SpiderChoreography323` (composer), `SpiderStage323`, `SpiderFX323U` and `SpiderDirector323`. `SS.OnDemand310`: `SpiderData323` (plus 6 children) and `Spider323Assets` (136 copied x1.6 Monorail188 parts). `SS.SpiderUltPreview323` is the Edit harness and probes.
- **Edits.**
  - `UltimateConfig101` (the 323 block), `UltimateClient101` (SpiderDirector323 first), `CinemaCues264` (`Q.Spider323`) and `AssetStreaming310` (Spider323Assets and SpiderData323).
  - The attributes `SpiderVO_DLG01` and `SpiderVO_DLG04` were added.
  - Backups: `UltimateBackups/*_pre324d`, plus disk copies in `RobloxGames/StudioBackups323s`.
- **Kill switch.** Set the attribute `Spider323 = false` on `RS.SpiderCombat.UltimateConfig101` (servers started afterwards) and the 319 cut plays unchanged.
- **Voice.** The five lines are the existing owner-made ElevenLabs speech (C2PA `trainedAlgorithmicMedia`), not microphone recordings. They are ids already in the place; nothing was uploaded.
- **Status.** Edit-verified only: the contract, the validator, camera cuts and steps, contact distances, interrupts, the lease and frame-rate independence. Remaining pops and foot drift are listed in the build log. It needs the owner's Play sessions. Ctrl+S, then Publish.
<!-- /spider-323-ult -->

<!-- studio-mastery-session003 -->
Research route (not a moveset change): [Character identity must change the action plan](../../01%20Cutscenes/Studio%20Mastery/Visual%20Evidence%20and%20Character%20Studies/16%20Character%20identity%20must%20change%20the%20action%20plan.md) proposes distinct performances for the same obstacle. Current dated owner rules and verified live code override historical behavior in this note. No new animation implemented by this research session.

## 332 Web Slam precision (2026-10-26, owner)
- "make the web slam less aimbot, it should be something more precise and from less further." Removed the 324ae soft lock-on and Acquire for V (CombatAssist088.Adjust exempts SpiderMan Pull); range 24 studs (was 50); the web must pass within 0.9 studs of the body centre line (1.8 when closer than 7) or hit the body. Verified in Play with the real request (see Timeline 332). The client aim outline (AimHighlight) can still outline a target for V; it is display only.

## 332 Web Tornado cobweb clumps (2026-10-26, owner)
- Owner: "Create distracting cobweb clumps UI with an outline and put them on the enemy when using web tornado." SpiderVC218Server.Tornado fires FX `WebClumps332` to each caught player: 2 on the first catch and 3 more on the burst. `StarterPlayerScripts.WebClumps332` (local only) pops comic web balls onto that player screen (ink-outlined art, [Web clumps 332](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Media/WebClumps332/INDEX.md)). They fly in from the nearest edge with an overshoot and a splat squash, wobble while they cling, then droop and fade after 2.1-2.9 s. At most 6 show at once, sized 30-44% of the short screen side, kept off the crosshair, and cleared on respawn. Play-tested: a dummy Spider-Man cast Web Tornado on the player and the clumps appeared. Backup SpiderVC218Server_pre332.

## 332 Haymaker v5 installed (2026-10-26)
**Owner's ask:** "completely scrap everything and rework the animation, its just terrible really terrible work, deploy the pro subagents. Use obsidian vault and make it perfect". Earlier: from further away, a higher jump, launch forward more, lots of exaggeration.

**Pipeline** (`Blender/Spider325X/v5/`)
- A blueprint of 27 key poses and 21 criteria.
- An animator agent (rigid-R6 constraints, contact ledger).
- An independent reviewer with its own measurement scripts: r1 FAIL 6.0, r2 FAIL 7.3, r3 **ACCEPT 8.6** (offline body animation, criteria 1–13; `review/REVIEW_r3.md`).
- Approved blueprint amendments:
  - A: the toe pivot and knee drive;
  - B: a planned idle hand-off step;
  - C: the left arm leads early at P04;
  - D: a horizontal cocked load at the apex.

**Installed**
- `RS.SpiderCombat.SpiderClips325X` = v5. The path and victimOffset come from the clips.
- `SSS.SpiderX325`: `X.T` END 2.30, VICTIM 1.42, FIST (1.714, −1.121, −1.019).
- `SpiderXFX325` windows: the fist trail turns on at 0.30 and off at the 0.88 hit-stop; the charge swirl ends at 0.30.
- Backups: `*_pre332`.

**Play test** (on a pad against a dressed dummy, through the real request)
- High leap with the fist trail, the pin, then a release that launches the dummy 34 studs.
- 29 damage, no stun or knockdown (G-only control denial kept), caster control returned.
- No server or client errors.
- I inspected the gameplay-camera take frame by frame (GIF, 30 fps) and three live captures.

**Still open**
- The owner has not watched it at normal speed.
- The step dust at 1.93 and 2.15 isn't added.
- The reviewer's polish item (f16–18 launch push) is not done.
- Effects-on render review.
