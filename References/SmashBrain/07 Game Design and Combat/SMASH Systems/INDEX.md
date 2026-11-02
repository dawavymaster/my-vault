---
title: Game overview
tags: [game, index]
date: 2026-10-11
---
# Game overview

**Smash Universe**: a Roblox superhero fighting game (place 123183928199368, creator EgoHawkguy), edited live in Roblox Studio by Claude.

- Code: `ReplicatedStorage.SpiderCombat` (modules), `ServerScriptService` (UniverseRounds runs matches, UltimateService101 runs ultimates), `StarterPlayerScripts` (UltimateClient101, UniverseMenu, CityShoulderCamera).
- Flow: lobby (Hall of Justice), then vote, then the map. All maps are pre-placed in the world 6000 studs apart, so there is no load wait.
- Working files: `C:\Users\hayks\OneDrive\Documents\RobloxGames\Blender`, one folder per build (Metro186, HoJ187, Ult188, Cine189...).

## Systems

- [Public release](Public%20release.md): what the public can use vs staff (owner + chick291947), faster joining
- [Match flow](Match%20flow.md)
- [MVP cutscene](../../01%20Cutscenes/SMASH%20Production/MVP%20cutscene.md)
- [Ultimates and cutscenes system](../../01%20Cutscenes/SMASH%20Production/Ultimates%20and%20cutscenes%20system.md)
- [Camera and controls](Camera%20and%20controls.md)
- [Q dash](Q%20dash.md): every hero's special (no RMB abilities)
- [Menus and UI](../../11%20UI%20and%20UX/SMASH%20Production/Menus%20and%20UI.md)
- [Loading screen](../../11%20UI%20and%20UX/SMASH%20Production/Loading%20screen.md)
- [Economy shop and skins](Economy%20shop%20and%20skins.md)
- [Daily shop and character packs](Daily%20shop%20and%20character%20packs.md): revolving shop, packs, hero unlocks, credit coin
- [Leaderboards](Leaderboards.md)
- [Duels](Duels.md)
- [SMASH Ricochet](SMASH%20Ricochet.md): bouncing hero-ball duel mode (Ricochet300), isolated lobby, 25 heroes
- [SMASH Backstretch](SMASH%20Backstretch.md): 12-car straight-line racing mode (Racing301), 40 hero cars with one ability each, Backstretch Battles pitting/blowovers/drafting
- [Campaign](Campaign.md)
- [Zombies survival](Zombies%20survival.md)
- [Destruction](Destruction.md)
- [VFX pipeline](../../03%20VFX/SMASH%20Production/VFX%20pipeline.md)
- [Hero looks and costumes](../../05%20Models%20and%20Materials/SMASH%20Production/Hero%20looks%20and%20costumes.md)
- [Movement and speed tiers](Movement%20and%20speed%20tiers.md)
- [Animations 323](../../02%20R6%20Animation/SMASH%20Production/Animations%20323.md): purchased hit, combat and movement packs (hit reactions, weapon M1s, dashes, hands-back runs)
- [Training AI](Training%20AI.md)
- [Admin tools](../../08%20Scripting%20and%20APIs/SMASH%20Production/Admin%20tools.md)
- [Data and persistence](../../09%20Physics%20and%20Networking/SMASH%20Production/Data%20and%20persistence.md)
- [Remotes and events](../../09%20Physics%20and%20Networking/SMASH%20Production/Remotes%20and%20events.md)
- [Code map](../../08%20Scripting%20and%20APIs/SMASH%20Production/Code%20map.md)

- [Daily and weekly quests](Daily%20and%20weekly%20quests.md): rotating goals, saved rewards and Rare+ Mega Packs

- [Arena AI](Arena%20AI.md): independent FFA filler bots, human replacement and rare hero rolls
- [Tutorial](Tutorial.md): new-player tutorial in the Training Grounds (punch, moves, combo, parry, dash, ultimate), then the PLAY arrow (321)

Related: [Maps](../../06%20Maps%20and%20Worlds/SMASH%20Maps/INDEX.md), [Heroes](../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/INDEX.md)


## Combat balance — 2026-10-11 (197)
- Owner requested 10% less ability damage. SpiderCombat.Hit applies a single 0.9 multiplier to final ability damage, including cinematic ultimates. Basic punches, guns, bow shots and legacy sword M1s keep their damage. An explicit seventh basicAttack197 argument separates the damage category from parryability/block type.
- ExpansionRuntime089 forwards Punch/ArrowRelease133 as basics and all other contexts as abilities. NewHeroes084 and embedded Deathstroke/Naruto/Batman helpers explicitly distinguish basic hits; GunsServer135 marks its M1 bullets. SpiderAerial uppercut and summoned attacks are abilities. Existing contact-only probes still deal zero damage.
- [Duels](Duels.md) has its own matching reduction for abilities, counters, DOT and Supers. Healing, maximum HP, cooldowns, movement and ordinary attack damage are unchanged. Rewards/assists use actual damage dealt.
- Seventeen native damage checks passed, including melee specials, ranged basics, bow, ultimate, guard, contact-only and duel counter cases. Backups: ten scripts under UltimateBackups.*_preSmoothBalance197_20261011. Single-client Studio verified; owner save/publish pending.

- 2026-10-12: Hero gameplay voice lines: `StarterPlayerScripts.HeroVoice200` (local-only, occasional) for Aquaman, Bane, Batman, Blue Beetle, Captain America, Cyborg, Deathstroke, Green Arrow, Green Lantern, Harley Quinn, Joker, Lex Luthor, Superman. Triggers: Spawn (new round), Kill (RoundKOs), Hit (knocked down or a single hit of 18+ damage), Ability1 (C slot, CooldownTornado), Ability2 (V slot, CooldownPull). Ids in `SpiderCombat` attributes `HeroVO_<HeroId>_<Kind>`. Spider-Man stays on SpiderVoice197. Source files `12 Audio and Voice/References/hero-vo/`.
- [Hero voice lines](../../12%20Audio%20and%20Voice/SMASH%20Production/Hero%20voice%20lines.md): every hero gameplay voice line, its trigger and ability key

## Arena fighter research archive — 2026-10-14

The owner describes SMASH Universe as an **arena/battlegrounds fighter with character movesets**, comparable in broad genre to **Jujutsu Shenanigans**. Evaluate quality through repeated player exchanges as well as ultimates: responsive movement, move identity, readable attacks, defensive choices, counterplay, recoveries, clear hit feedback and multiplayer fairness. This is genre direction and research, not permission to change current combat rules.

- [Battlegrounds curriculum](../../90%20Research%20Archive/Campaigns/Deep%20Archive/Studies/Battlegrounds%20combat%20curriculum%20INDEX.md)
- [Observed showcase frames](../../90%20Research%20Archive/Campaigns/Deep%20Archive/Studies/Battlegrounds%20showcase%20visual%20observations.md)
- [Advanced combat and production studies](../../90%20Research%20Archive/Campaigns/Deep%20Archive/Studies/INDEX.md)

Preserve only-G stun/knockdown, approved locomotion, existing movesets and current UI unless a future request specifically authorizes changes. Historical references do not establish current game mechanics.

## M1 feel pass 311 — 2026-10-20 (RS.SpiderCombat.M1Motion310)

Authored procedurally in the format the game plays (the M1Motion310 key generator on RosterMotion). Eclipse Animator was not driven: there is no verified code route into the installed editor ([Plugin Training](../../13%20Tools%20and%20Plugins/Plugin%20Training/INDEX.md)), so no Eclipse or Forge round trip is claimed. Backup: `ServerStorage.UltimateBackups.M1Motion310_pre311`. Kill switch: `M1Motion310.Enabled`. Gameplay is untouched: contact seconds, damage, hitboxes, hitstun and limbs are unchanged.

- **Timing, in seconds per family (FEEL table):**
  - Anticipation travels into the load, then holds it as a chamber.
  - The strike snaps in 4-8 frames at 60 fps (it was about 0.24 × contact, often 2-3 frames).
  - An impact hold follows: 0.03 s for speedsters up to 0.075 s for Hulk; finishers 0.065-0.12 s. It overlaps the client's existing 0.028/0.045 s VisualHitStop087 on landed hits rather than adding to it.
  - Then a brake follow-through and a weight settle.
  - Finishers load longer, snap harder, hold longer and sink into the blow. Finisher power rose from 1.4 to 1.5.
- **Feet:** grounded strikes now pin both soles to their stance spots (plant2), and the legs tuck into the torso as the hips drop.
  - The mean worst sole travel fell from 1.02 to 0.17 studs. No sole goes below the floor.
  - The hop-and-slam finishers (`smash`, `slam2`, `thunder`) and the brute `hammer2` land on their spots at contact. Before, the rear leg stuck out horizontally and the feet skated.
- **Pops:** `clearArm` now always pushes the arm outward in 3° steps. Its old push axis flipped sign when a two-handed swing crossed the chest, which caused about 100° jumps in a single frame. Clips with arm turns above 60° per frame fell from 13 to 2; the remaining two fall inside the client's entry blend.
- **Kicks:** the 310 kick schedule is kept, with a 3-frame strike floor. The front kick's counter-lean went from 16° to 21°. All 28 planted kicks pass the owner's rule of at least 15° body change before contact, with 0.000 support drift.
- **Signatures:**
  - Batman: straight, hook, low kick, spin, with smaller preparation.
  - Superman: overhand haymaker, hook, flying fist, with a bigger wind-up and a longer hold.
  - Hulk: longest holds and deepest settle.
  - Wolverine (new): claw stab, lateral rake, rising rake, X cross-cut.
  - Sukuna (new, Starter Pack exclusive): open-hand chop, backhand, clinch knee, then a sweeping slash. In the slash the left leg sweeps low while the held-out left hand cuts through the target line (63° → 0° → −35°).
- **VFX:** unchanged. VFX181 already plays non-mesh impact, finisher and swing layers through Forge.
- **Self-check:** `M1Motion310.Check` now also asserts key order and that a contact key exists. Result: 61 heroes, 230 clips, 0 errors.
- **Not verified:** live playtest. Preview stills are not motion review.

Reference receipts (sampled stills only; no continuous playback or audio review):
- Owner M1_v5 preview stills (Animation177/M1_v5_preview.mp4.jpg, 12 stills): staggered fore/aft stance, punching arm level, off arm across the chest, torso leaning into each hit -> guard roles and torso drive kept.
- Boxing coach 7CH782gvC_g 39.800-40.500 s (Real Motion frames): jab extends in ~4 frames at 30 fps while the other hand stays at the chin; on the cross the hips turn and the rear heel lifts -> 4-8 frame snaps; both soles planted, rear foot rises instead of sliding.
- Kukkiwon Lt917gacJho 116-122 s: chamber, extension, re-fold, replacement step, arms open -> 310 kick schedule kept; strike floor of 3 frames at 60 fps.
- Kazuya 10-hit R6 combo 2a3lHhcy0sU, 0-2 s at 12 fps and 2.8-4 s at 15 fps (frames extracted this session): level changes, torso pitched into every punch, short contact holds, crouch-and-rise launcher -> impact holds and deeper finisher load. Its sideways leg splay was rejected (owner crouch standard).
- "Insane punch" AfrMsZp7XqU 0-6 s at 6 fps (extracted): long held load before a single release -> finisher holds its chamber longer, within the fixed contact second.
- Injustice 2 Flash XUjNuGvtyz8 52-55.5 s sheet: low forward lean, tiny contact flash -> speedster gets the shortest hold (0.03 s) and least anticipation.
- slam_heavy_v2 side-view stills (Animation177): overhead load, torso near horizontal held at impact -> heavy and brute families hold longer and sink into the blow.
- Owner crouch screenshot (91 Shared References/Reference Collections/owner-screenshots/r6-crouch-tucked-leg-20261017.png): leg tops sink into the torso, feet under the body -> sink() and the planted-leg tuck.
- Tekken 8 Steve Fox Zc-yMi05vBA 37.5-40.7 s at 8 fps (extracted): deep staggered lunge with the rear leg long, low body shots, guard hand up, rising finisher after a low load -> brawler finisher rises from a lowered chamber; front leg tucks, rear foot planted behind.
- Wolverine sheet wUsWBsuNITg 33-36.5 s (Character Direction frames): low forward crouch, rising claw arc overhead, low sweeping claw -> Wolverine signature: a direct claw stab, a lateral rake, a rising rake, then an X cross-cut. The Logan profile rejects "both arms repeatedly take the same mirrored path", so there is no mirrored rake pair.
- Batman v Superman warehouse 35jogvD4tcQ 126-129.3 s (Intensive Research sheet): compact central silhouette, short straight drives with the body behind them -> Batman opens with a short straight and lower anticipation.
- Superman, Injustice 2 trailer 8uMh88xLKqA 62-65.5 s (Character Direction sheet): at 64.0 s a looping right haymaker with the whole body behind it into an armored foe -> Superman opens with an overhand haymaker, then a hook and the flying fist, with a bigger wind-up and a longer hold.
- Hulk, Marvel Rivals DA4iVv4MARE 29-32.5 s (Character Direction sheet): hunched broad back, a wide arm swing, then both fists overhead at 30.5-31 s -> Hulk keeps hook, backhand, uppercut and the two-fist smash, with the longest hold in the roster (0.075 s, finisher 0.12 s) and the deepest settle.
- Wonder Woman ujkhtNNiI3Y 112-156 s (profile targeted sheet): a raised bracer deflect at 120 s and a low shield-forward advance at 132-136 s -> she keeps straight, shield bash, uppercut and the crossed-bracer smash, with a shield-family hold of 0.055 s and a finisher hold of 0.09 s.
- Captain America a49DJ2bj9Gs 62-73 s (profile targeted sheet): wide shield arcs and a forward shield presentation -> he keeps straight, shield bash, side kick and the spin finisher, with a shield-family hold.
- Naruto/Sasuke qi2rByJed-E 48.0-50.4 s (combat-study sheet): a straight with the shoulder behind it, and a face contact held across three samples (48.65-48.97 s) -> the impact hold is a held pose, not slow motion; ninja holds stay short (0.04 s) because the family is quick.
- Sukuna: JJK S3 Naoya clip nMImSlX845A (whole clip at 2 fps, extracted) shows open-hand thrusts with the arm fully extended, the body leaning in behind it, and stillness that breaks into sudden displacement. "Jujutsu Sparring Match" R6 clip 0CKOoDy3Ols by Thundey (whole clip at 2 fps, extracted) shows low R6 palm strikes, a held load before the release, and a clinch-style knee. Taken: almost no preparation, then a hard release and a long hold; palm chop, backhand, clinch knee, and a flat sweeping slash that stays out as a gesture. Vault Sukuna dossier: "predatory ease".
- Character profiles (Batman, Wolverine, Wonder Woman, Spider-Man, Black Panther, Captain America) and Character Direction notes (Flash, Superman, Hulk).

<!-- voice-draft-25-20261020 -->
- [Voice lines for the remaining 25 characters](../../12%20Audio%20and%20Voice/SMASH%20Production/Voice%20lines%20remaining%2025%20draft.md): 125 written cues with X/C ability mappings and recording directions. Draft, not installed audio.
<!-- /voice-draft-25-20261020 -->
- [Place cleanup 2026-10-25](../../10%20Optimization%20and%20QA/SMASH%20Production/Place%20cleanup%202026-10-25.md): removed 1,094 dead backups/unreferenced items and duplicate Forge caches; before/after counts

<!-- vault-reorg-20261025 -->
## Added since the systems list (2026-10-20 to 2026-10-25)

- [Portals 322](Portals%20322.md): the 3D non-mesh energy portals between the lobby and the Batcave training grounds
- [MVP cutscene](../../01%20Cutscenes/SMASH%20Production/MVP%20cutscene.md#update-330-2026-10-25-5-variations-new-arena): **MVP 330** (2026-10-25), five celebration variations and a new layered arena; media and receipts in `07 Game Design and Combat/SMASH Systems/Media/MVP 330/` ([anim README](Media/MVP%20330/anim/README.md), [stage README](Media/MVP%20330/stage/README.md))
- [Animations 323](../../02%20R6%20Animation/SMASH%20Production/Animations%20323.md), [Tutorial](Tutorial.md), [Place cleanup 2026-10-25](../../10%20Optimization%20and%20QA/SMASH%20Production/Place%20cleanup%202026-10-25.md)
- New maps: [Pumpkin Hollow H328](../../06%20Maps%20and%20Worlds/SMASH%20Maps/Pumpkin%20Hollow/00%20Pumpkin%20Hollow%20H328%20-%20master%20brief.md) (integrated, staff-tested, added to Release192 on 2026-10-25) and [Avengers Tower Christmas X329](../../06%20Maps%20and%20Worlds/SMASH%20Maps/Avengers%20Tower%20Christmas/00%20Avengers%20Tower%20Christmas%20-%20master%20brief.md) (brief only)

Combat rules that override older lines here (cooldown scale, M1 stun, post-combo pause, grab caps): [Rules at a glance](../../99%20Vault%20Administration/Rules/Rules%20at%20a%20glance.md#combat). Entry point: [00 START HERE](../../00%20START%20HERE.md).
<!-- /vault-reorg-20261025 -->
- [Web clumps 332](Media/WebClumps332/INDEX.md): Web Tornado screen cobweb clumps (2026-10-26), images and asset ids
