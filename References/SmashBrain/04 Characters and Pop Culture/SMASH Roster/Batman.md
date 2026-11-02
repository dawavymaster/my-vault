---
title: "Batman"
tags: [hero, dc]
aliases: [Batman]
---
# Batman

## Identity
- Franchise: DC
- Internal id: `Batman`
- In-game display name: BATMAN
- Role/title text: GADGET MARTIAL ARTIST (from DuelCatalog158)
- Colour: RGB 217, 211, 190
- Duel mode style (DuelCatalog158): Batarang pokes and gel traps establish a batclaw punish.

## Stats
- Health: 220 (base HP; +100 on 2026-10-11)
- Speed tier: standard (walk 16, sprint 26, SpeedPolicy135)
- Base punch (M1) damage: unknown

## Movement
- Flight: no flight toggle in the catalog (legacy hero; unknown).
- Speed: walk 16, sprint 26.

## Moves
| Key | Move | Description | Damage | Cooldown (s) |
|---|---|---|---|---|
| X | Batarangs | unknown | unknown | 11 |
| C | Explosive Gel | unknown | unknown | 15 |
| V | Batclaw Strike | unknown | unknown | 18 |
| G | Aerial Takedown | unknown | unknown | 28 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

Duel mode kit (DuelCatalog158, 2D duel mode; damage is on the duel health scale, not the arena scale):

| Key | Move | Description | Duel damage | Duel cooldown (s) |
|---|---|---|---|---|
| X | Batarangs | Fire 3 lane projectiles for 83 total damage. 27-stud reach; jump or guard the approach. | 83 | 7 |
| C | Explosive Gel | Mark a 4.5-stud zone within 17 studs; after a visible warning it deals 92 total damage in 2 hits. | 92 | 8 |
| V | Batclaw Strike | Catch within 21 studs, draw the opponent closer, then strike for 87 total damage. Guard prevents a free approach. | 87 | 9 |
| G | Aerial Takedown | Bring the attack down within 10 studs for 177 total damage over 1 impact. The windup gives time to move. | 177 | 20 |
| Q | Grapple Gun | Advance 15 studs through the lane and strike once for 30 total damage. A miss leaves recovery. | 30 | 6 |

## Special
- Special key move: unknown (legacy hero, not in the shared catalog).

## Ultimate
**Current (2026-10-16): v257 "THE DARK KNIGHT" (remake, 40 s, DC "Gotham Belongs to Me" brief)**: 100 damage at 30.50 s (Batmobile deflector contact, full speed). Source: [CONTRACT.md](../../../Blender/Batman257/CONTRACT.md).
- Beats: rooftop ledge beside the gargoyle under the bat-signal in the rain, step-off drop, cape-glide drop kick 5.4 ("I saw you coming."), close combat 7.5-13.5 (block, counters, joint lock + throw, pipe disarm 11.85, sweep, hammer fist), batarang volley 15.8-16.2, smoke 17.4, grapnel yank 19.0 + zip swing kick 20.2, explosive gel 22.0 -> boom 23.0 ("Right on time."), Batmobile appears 23.4 and charges down the street (rolling wheels, suspension, spray), Batman leaps aside 29.98, contact 30.5, foe lands in the lay-by 31.28, walk-in 33.0 ("You're done here."), grapnel up 35.55, perch 38.36, cover 39.5.
- Modules: BatmanChoreography257 / BatmanStage257 (rainy night Gotham from Batman257Assets.Gotham + warm sodium spotlight) / BatmanFX257 (Batmobile body/deflector/lamps/wheels driven by the car track, headlight, seam spray, cape hang/glide, grapnel + cable, pipe, rain sheets, hit flashes/splashes, batarangs, smoke, gel line + blast, bat-signal beam) / BatmanDirector257 + Batman257Data. Config retime override 40 s / 30.5; client V132.Batman = BatmanDirector257. Backups *_pre256. Preview checked: rooftop + bat-signal, street combat, Batmobile contact (fixes: brighter night exposure, charcoal cape). QAUlt188 OK.

**Previous (replaced 2026-10-16)**
- Name: THE DARK KNIGHT
- Duration: 34.8 s
- Damage: 100 at 34.45 s (impact at 22.85 s)
- Config: UltimateConfig101

**Beats:**
- 1.3-2.95 smoke batarang thrown at 2.2, bursts at 2.95.
- 3.25 cut to a rain-soaked street at night.
- 6.0-7.4 steps out of the smoke: taser, pull, knee ("KRAK!").
- 8.2-10.7 body blow, elbow, catch, back elbow, grapnel at 10.15, slam at 10.7.
- 12.25 explosive batarang; detonates 13.35.
- 14.05-15.15 hologram "TARGET LOCKED", intercept, "CONFIRMED".
- 21.35 vaults the car; slow motion 21.55-22.65; car impact 22.85 ("BOOM!").
- 23.8 crater; lands 24.45.
- 27.9-29.35 click, beeps, second device detonates.
- 30.4-34.0 canopy rises, lightning 31.7, "STAY DOWN." 32.7, black 34.0.

**Effects:** Bat-shaped batarang, grapnel gun with claw and braided cable, rolling smoke volumes, lobed fireball, thick shockwave rings, a crater that erupts over 0.22 s, asphalt debris, one branched lightning bolt.

**Modules/director:** BatmanDirector132, BatmanChoreography118, BatmanStage132, BatmanFX118 (patched), ComicSpeech118, CinematicActors104, CinematicMath101.

## Skins
- Yellow Lantern Batman: cosmetic variant. Source: Skin089.
- Batman Who Laughs: cosmetic variant. Source: Skin089.
- Batman Beyond (Legendary, 1250 price): Terry's black and crimson future suit: sculpted cowl, white lenses, red crest and articulated gauntlet fins. Source: Skin133.
- Flashpoint Batman (Legendary, 1250 price): Thomas Wayne's gray and crimson suit, sculpted short-eared cowl and red lenses. Source: Skin133.
- New 52 Batman (Epic, 900 price): Armored charcoal suit, sculpted modern cowl and silver chest insignia. Source: Skin134.
- Animated Batman (Epic, 850 price): The long-eared animated-series cowl with a clean charcoal and gray uniform. Source: Skin134.
- Bronze Age Batman (Epic, 950 price): Blue cowl, gray bodysuit and the classic oval chest emblem. Source: Skin134.
- Armored Knight (Legendary, 1150 price): Broad short-eared cowl and the textured dark-gray movie-inspired uniform. Source: Skin134.
- Origins Batman (Legendary, 1150 price): A winter-gray tactical batsuit with layered armor printed into the cloth. Source: Skin134.

## Status
- Ultimate: Smoke may block the camera too much (transparency starts at 0.56). The G2 install notes (undated) say none of the October 2026 rework has been run in Roblox Studio yet. If the importer adds a SurfaceAppearance, energy meshes may look flat.
- Legacy hero: kit comes from CopyCatalog133 and its own server script, not from HeroCatalog084, so descriptions, role text and per-move damage are unknown here.
- Other known issues: none recorded in the sources.
- Defined or referenced in: CopyCatalog133, Duel170H01

Related: [Heroes index](INDEX.md), [DC heroes](DC.md)

## 238 V + G rework (2026-10-13, owner)
- V Batclaw Strike: the claw (now a Blender three-prong head on the cable) catches the enemy, then the enemy is reeled in fast while Batman leaps into a flying knee (20 dmg, launch + 0.6 s stun; the old finish's knockdown is gone, only G knocks down).
- G: front kick (6) -> spinning roundhouse (8) that blasts them ~14 studs away (wall-safe) -> grapple them back into a straight (8) -> front-flip vault over their back planting two sticky bombs (welded to the torso, blinking amber) -> land, bombs explode (15) with knockdown, Blender fireball + shock ring, smoke, city damage. 37 total (old 37). Victim is server-pinned between beats (pin(): PulledUntil, PlatformStand, CFrame each Heartbeat, released before the knockdown).
- Blender (`Blender/Batman238/bm238.py`): Claw, StickyBomb, Blast -> ServerStorage.BM238Assets (Offset238). Clips (`bm238_anim.py` -> ReplicatedStorage.SpiderCombat.BM238Clips via SpiderG215Motion): BM238ClawFire, BM238FlyingKnee, BM238Kick1, BM238Kick2, BM238GrappleYank, BM238Punch, BM238Vault, BM238Land.
- Code: SpiderCombat Combat.Batman, patch blocks `Blender/Batman238/bm238_patch.lua` (old code kept unreachable inside `if false then`). Backup ServerStorage.SpiderCombat_pre238. Not yet playtested.
- 2026-10-13 (239-240, owner: slower, more visible, rules of animation, satisfying knee): clips re-authored with anticipation, squash/stretch, overshoot and follow-through (ClawFire .5, FlyingKnee .9 with keys bunched toward contact = slow-in, Kick1 .45, Kick2 .55 with counter-turn, Yank .55, Punch .45, Vault .8, Land .55) + liveliness pass. Server: claw fires after a .17 s coil, claw speed 95; knee = .15 s brace/jerk then a .57 s glide with ease-out (both slow into the hit) and an .08 s hit-stop (VisualHitStopUntil087); G beats stretched ~1.4x with holds, vault arc 6, bombs blink .7 s; BusyUntil G 4.8, V 1.7. Backup ServerStorage.SpiderCombat_pre239.
- 2026-10-13 (241): V is now claw cast -> Batman pulled in -> double-foot dropkick (replaces the flying knee).


## Research references — 2026-10-15

[Character identity and signature staging](../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/Studies/Character%20identity%20and%20signature%20staging.md) adds sampled footage and original production guidance. This is research, not a current Studio audit or an approved moveset/animation change.

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/Batman.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->

- 2026-10-16 fluidity re-author: one retime map (slowed drop-kick wind-up, first combo, hip throw, pipe fight, batarangs, grapnel/swing kick, vault; compressed rooftop opening, foe writhing, smoke, Batmobile approach), cuts moved off contacts (wrist catch, pipe swing, batarang, gel blast; final contact now holds ~9 frames before the cut), 2-frame hit-stop added at 30.50, foe reactions ease in, 7 Hz hit kicks and 9-17 Hz buzz removed, steps land where the pose says. Joint steps >30 deg 106/61 -> 42/15; sliding feet 113/239 -> 88/112. Remaining: lift-off/touchdown leg pops, crowded first combo. Old data ServerStorage.Batman257Data_prefluid.

<!-- motion-atlas-character-research -->
## Current research route — 2026-10-17

[Version-specific combat profile](../Motion%20Atlas/Character%20Combat%20Profiles/Batman%20-%20economical%20gadget%20combat.md) · [Related production exercise](../../14%20Studio%20Production/Motion%20Atlas/Production%20Bridges/06%20Claude%20must%20earn%20animation%20approval%20with%20evidence.md) · [Current owner R6 standard](../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)

These are sampled-reference studies and proposals, not a new live-game audit or moveset change. Current G-only control-denial and non-mesh VFX rules take precedence over conflicting historical descriptions above.
<!-- /motion-atlas-character-research -->

<!-- directed-production-20261019 -->
## 2026-10-19 — Character direction study

[New reference study and original scene exercise](../Directed%20Production/Character%20Direction/01%20Batman%20-%20direct%20the%20approach%20before%20the%20gadget.md). Sampled visual evidence and production proposals only; no moveset, roster or live-animation change.
<!-- /directed-production-20261019 -->

## 324u X + G rework (2026-10-24, owner)
> "Improve batmans batarangs, make him throw 5 batarangs, improve batmans G move, it sucks in animation, make him do a punching combo, then activates a taser on both hands and tases the enemy and then a final spin kick"
- **X Batarangs:** crossed-arm wind-up, both arms whip out (`BM324uFan`, release .10-.14 s), 5 returning batarangs in an 8-degree fan. Blender blade (`ServerStorage.BM324uAssets.Batarang`), flat spin, steel ribbon trail + bright core trail. 4 per blade, capped at 18 per target (old: 2 x 9 = 18).
- **G (Aerial key):** lock-on lunge (.12 s lead, one re-lock step if they strafe) -> jab, cross, hook, uppercut (4/4/4/5) with victim flinch clips -> both gauntlet tasers arm (Blender `Taser` nodes, sparks, arcing bolts, flicker light) -> both palms tase the target (held convulsion clip, 3 ticks x 3, bolts over the body) -> spinning roundhouse 11, launch + the only knockdown. 37 total (old 37). ~2.5 s. Batman is anchored and the target pinned during the string; no cutscene is involved (the ultimate THE DARK KNIGHT is separate and untouched).
- **Code:** `ServerScriptService.Batman324u` (kill switch: attribute `Enabled`; false = old X/G at once), hooked from Combat.Batman.Cast in SpiderCombat. Clips appended to `ReplicatedStorage.SpiderCombat.BM238Clips` (BM324u*). Backups `UltimateBackups.SpiderCombat_pre324u`, `BM238Clips_pre324u`.
- **Sources:** `Blender/Heroes324/Batman/` (src/build_props.py, src/bm324u_anim.py, src/harness324u.lua, out/sheet.png). Edit-harness tested (damage, timing, strafing target); not Play-tested yet.
- **324u2 (owner after Play: "the tornado kick should knock enemy down in batmans G, the ability button wasnt renamed"):** Batman's melee `hit(...,true)` counts as an M1 in Combat.Hit (0.43 s stun + MeleeHitStun099 pose + push), and the old knock() only set the attribute after the pin had already stood the target back up. The kick (and punches 2-4) are now ability hits, and the kick uses the SpiderAerial G recipe: KnockdownUntil (Config 1.2 s) + `Knockdown` pose + PlatformStand set while still pinned, launch on release, get-up when it ends. KnockdownGuard206 keeps it (the caster's last key is G). The jab stays parryable but its M1 stun is cleared. HUD names: CopyCatalog133 Batman X = "Batarang Fan", G = "Taser Takedown" while the CopyCatalog133 attribute `Batman324u` is on (Batman324u mirrors its Enabled switch there at server start). Backups `*_pre324u2`.

## Cape glide 326g (2026-10-24)
- After a Q grapple let-go with 14+ studs of air, Batman spreads his cape into bat wings and glides: he sinks at about -9 studs/s at 42 studs/s, steers with the camera, banks and can dive. It ends on landing (plant), Space, Q, 6 s, a wall, a hit or an action.
- Modules: Glide326, Glide326Motion, BM326GlideClips (patches to Swing310 client/server, SpiderCombat, RosterMotion). Kill switch: `Glide326=false`.
- The wing mesh (`Blender/Batman326Glide/out/BM326_GlideWing.fbx`) still needs importing; until then the normal cape is used. Not Play-tested.
