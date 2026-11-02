---
title: "Animations 323: purchased hit, combat and movement packs"
tags: [game, animation, combat, update-323]
date: 2026-10-22
status: passes 1-3 implemented in Edit mode; passes 4-6 staged offline in RobloxGames/Pending323/animation (not applied)
---

# Animations 323: purchased hit, combat and movement packs

> Owner: "add some of these animations, keep the current walking one we have, and then adjust some of them according to stylistic features of hands running back, keep vaders animation, keep the flying animations, use fitting animations provided from all of these packs. Add the getting hit animations totally."
> Owner (later the same day): "add the fighting anims from the combat pack".

Three purchased packs now play through the game's own pose pipeline:

- **Getting Hit Animations Pack** (Skater Studios).
- **Tactical Combat Ultimate Animation Pack V1.2** (BZ1 Studios).
- **Movement System R6**.

No Animation asset was uploaded. The keyframes are baked into data modules (licence: in-game use only, never upload or redistribute). Status: built and checked in Edit mode; **not Play-tested yet**.

## Where it lives

| Instance | What |
|---|---|
| `ReplicatedStorage.SpiderCombat.Anim323` | Decoder, reaction layers, combat-pack M1 / guard / stance, dashes, fall / land, hands-back hook. Kill switches are attributes on it. |
| `SpiderCombat.HitPack323` | All 12 hit-pack clips (70 KB of base64, loaded on first use). |
| `SpiderCombat.TacPack323` | 12 tactical clips: block hold, block hit/break, 2 stances, 5 slashes, 3 knife slashes. |
| `SpiderCombat.MovePack323` | 5 movement clips: forward roll, side-steps L/R, fall loop, hard landing. |
| `SpiderCombat.RosterMotion` | One line: installs Anim323 last (after SpiderMotion316). |
| `SpiderCombat.LocomotionMotion178` | One line: hands-back hook on the Run / Sprint gait samples. |
| `StarterPlayerScripts.CityDirectionalAnimation` | Three hooks: reaction layers (`Anim323.Frame`), KO holds (`Anim323.Dead`), exact (unsmoothed) pack poses (`e.snap323`). |

- **No new network traffic.** The hit reactions use what the server already sends: the FX remote's `Hit` (target, attacker, damage), `Block`, `Parry`, `Slam` and `KO310` events, plus the replicated `StunnedUntil`, `KnockdownUntil` and `Blocking` attributes.
- **Bots are covered.** Arena bots are tagged `CityTrainingAI`, so the same client animates them like players.
- **Server values unchanged.** Stun times, damage, hitboxes, knockback, ragdolls, grabs, duels and cinematics are untouched.

## What was added

### Hit reactions (all 12 clips of the hit pack)

| Event | Clip |
|---|---|
| Light hit (under 14 damage, e.g. a plain M1 = 12) | `[#3] Hit Reaction1/2` (clip 1 = blow from the victim's right; also used for blows from behind, since it lurches forward) |
| Medium hit (14-25 damage, e.g. a boosted M1 = 18) | `[#1] Hit Reaction1/2` by side |
| Heavy hit (26+ damage, the 5th-hit slam, a parried attacker) | `[#2] Hit Reaction1/2` by side; `Middle Hit` when dead-centre in front |
| Any stun that no hit clip covers (ability stuns, parry stun, M1 stun tails) | `Stunned` loop (its star-spinner prop keys are dropped) |
| Knockdown on the ground | `Downed`, time-fitted to `KnockdownUntil` plus the 0.25 s get-up |
| Knockdown while launched (airborne or rising at the hit) | `Getting Hit Downed` (on the back), then `Getting Up`, compressed into the get-up window |
| Guard break (guard drops in the same instant a new stun starts) | Tactical `Block Hit/Break` (all heroes) |
| KO with a Shock or Disintegrate hold (Ragdoll216 keeps the body upright 1.1-1.35 s) | `Died` |
| Physical KO | unchanged: ragdoll at once (owner choice 2026-10-12) |

**Who owns the body.** Nothing plays while a cinematic owns the body (`CinematicUntil`), in a duel (`Duel158`), during `PlatformStand`, while admin-frozen, for `FlashHeld` / `ForceChoked`, or while the character runs its own authored action, e.g. casting.

**Moving victims.** When the victim is still moving and not stunned, the hit plays on the upper body only.

### Combat pack (the six generic weapon heroes)

**Which heroes.** These are the released heroes whose M1 comes from M1Motion310's family generator (no signature set) and who hold a weapon. Every other hero keeps its current M1.

**Timing.** Each pack strike is time-warped so that its measured impact frame lands on the server's existing contact second (HeroCatalog084 `m1.contacts`, scaled to the live pose length). Hit timing, damage and hitboxes are unchanged.

**Kicks.** The pack has no kicks, so kick hits keep their 310 kick. Left-hand hits play the mirrored clip, so the MeleeStyle limb and trails still match.

| Hero | M1 1 | M1 2 | M1 3 | M1 4 (finisher) | Guard hold / block impact | Post-fight stance |
|---|---|---|---|---|---|---|
| George Washington | Slash 3 | Slash 4 | kick kept | Slash 1 (lunge) | Blocking Idle / Block Hit | Stylized Melee Idle 1 |
| Joker (crowbar) | Slash 5 | Slash 2 | kick kept | Slash 1 | Blocking Idle / Block Hit | Stylized Melee Idle 1 |
| Dexter Morgan (knife) | Knife Slash1, mirrored | Knife Slash2 | kick kept | Knife Slash3 | Blocking Idle / Block Hit | Knife Idle |
| Sung Jinwoo (daggers) | Knife Slash1 | Knife Slash2, mirrored | Knife Slash3 | Slash 1 | Blocking Idle / Block Hit | Knife Idle |
| Battle Beast (axe) | Slash 2 | Slash 5 | Slash 3 | Slash 1 | Blocking Idle / Block Hit | Stylized Melee Idle 1 |
| Harley Quinn (mallet) | Slash 5 | Slash 2 | Slash 4 | Slash 1 | Blocking Idle / Block Hit | Stylized Melee Idle 1 |

- **Guard hold.** The pack's guard arms and neck sit on top of the hero's guard root and footwork.
- **Block impact.** The first half of `Block Hit/Break` plays on a blocked hit.
- **Stance.** Plays only while standing still within 4 s of a fight, then fades back to the owner-approved 310 relaxed idle.

### Movement System R6

| Game action | Clip |
|---|---|
| Plain Q-dash forward (`Dash191F`, heroes without their own dash) | FrontDash (forward roll), fitted to the 0.38 s dash |
| Plain Q-dash left / right | LeftDash / RightDash (side lunges) |
| A fall longer than 0.25 s at more than 22 studs/s | Fall loop |
| Hard landing (landing power 0.6 or more, nearly standing still) | Land (one-arm-out landing crouch) |

- **Excluded from the fall / landing layers:** fliers, hover heroes, Darth Vader, Shadow and wall-clinging.
- **Dash rules unchanged:** hover heroes still never play a dash pose.

### Hands swept back while running

**Already arms-back on the BZ1 pack run since 322, unchanged:**
- Ninja family: Naruto, Minato, Obito, Madara and Pain.
- Kakashi, Itachi and Sasuke.
- Sonic's Run.

**Added (`Anim323.ArmsBackHeroes`):**
- **Sung Jinwoo**, on Run and Sprint. It is his anime shadow sprint, and he holds daggers.
- **Sonic's Sprint.** His top-speed run was only 22° back. It is the iconic Sonic run.

**How.** The pack run's own shoulder swing is kept at 12 % as sway, under arms swept about 80° behind in the world. Legs, torso and timing stay the exact BZ1 run.

**Not given it:** Flash, Reverse-Flash and A-Train pump their arms in the source material, so they keep the pumping sprint.

## Second pass 323b (2026-10-22): more of the packs in the game

> Owner (via the lead): "add animations": more pack clips actually in the game, broadly but tastefully.

| Game moment | Clip | Who |
|---|---|---|
| Every jump | Movement `Jump`, from its spring frame (0.17 s), so it matches the instant physics jump | Every non-flier except Darth Vader (locomotion kept), Shadow (skate) and Sonic (signature spin jump) |
| Jumping at 22+ studs/s (sprint) | `Leap`, from its Velocity marker (0.05 s) | Same group |
| Plain Q-dash started in the air (forward / left / right) | `Boost` (twisting air boost) | Plain-dash heroes; not fliers, not Vader |
| Forward plain Q-dash of a heavy | Tactical `Bash Open Door` (shoulder charge with a step) | Bane, Battle Beast, Bowser |
| Wall cling crawl (Arachnid Mode) | `Climb`, advanced by crawl speed, reversed going down, held when still | Spider-Man (and Kakashi copying him). It replaces the old generic procedural crawl; his web swing, zip and perch are untouched |
| Jumping off a wall | `WallJumpOff`, from its push-off frame (0.12 s) | Same |
| Standing idle under 25 % health | Tactical `Hurt Idle` | All non-fliers except Vader and Shadow |
| Guard raise | Tactical `Blocking Start`, then the Blocking Idle guard | The six weapon heroes |
| Post-fight stance | Alternates fight by fight: Stylized Melee Idle 1 (Knife Idle for knives) and Stylized Melee Idle 2 | The six weapon heroes |
| Spawn / round start (leaving the lobby) | `Melee Equip 1` / `Melee Equip 2` (alternating) or `Knife Equip` | George Washington, Joker, Battle Beast, Harley (blades); Dexter, Sung Jinwoo (knives) |
| `MovementState` Crouch | `Crouch` / `Crouch_Walk` | Everyone (the input is unbound today) |
| `MovementState` Slide | `Slide Start`, then `Slide Looped`, then `Slide Cancel` | Everyone but Vader (the input is unbound today) |

**Corrections to pass 1**
- **Darth Vader's Q-dash.** It had picked up the pack roll; it now keeps his own dash look again.
- **Double jump.** Inventory pass 1 said "no double jump", which was wrong: the game has one. But only Spider-Man (and Kakashi copying him) can double-jump, and it plays his authored `WebJump` (SpiderMotion316). So `DoubleJump1/2` stay unused: giving other heroes a double jump would be a gameplay change, not animation. Say the word if the owner wants that.

**Unarmed guards stay as they are.** The pack's Blocking Start / Blocking Idle hold a blade. Without one, the arm hangs low across the body, which does not read as a fist guard (checked on renders).

**Not used, and why**
- **`WallJump`.** It is a vertical flip, while the game's wall jump pushes away from the wall. Its start pose is also about 180° from the climb pose, so blending into it flipped the arms.
- **`BackDash`** (as before).

**Verification**
- All 47 baked clips are within 0.021° of Roblox's own playback, and every keyed authored pose is within 0.025°.
- A frame-by-frame simulation of every new moment found no pops beyond the clips' own speed. Hand-offs between very different poses (wall → wall jump, slide → slide cancel) cross-fade once from the last shown pose.

## Third pass 323c (2026-10-22): Run2, fist M1s, the Tactical pack broadly

> Owner: "incorporate the M1 fist animations, getting hit animations, and the run2 from Custom Movement System Pack", then "incorporate the tactical combat animation pack".

### The sprint-key run is now Movement System R6 "Run2"

**What changed**
- `LocoPack322` gets Run2: a deeper-lean sprint with pumping arms.
- It is baked exactly like the BZ1 runs: 33 authored keys, 1/60 s apart, a 0.55 s cycle at 1.0x (1.82 cycles/s), starting at the right foot's contact so it cross-fades from the walk.
- It is the sprint-key gait for every walking hero.

**Unchanged**
- Walk, strafes and backpedal.
- The speed-boost gait (36+), which keeps BZ1 Stylized Run 2: it stays a distinct top gear, so the boost still reads as a change.
- Darth Vader keeps the BZ1 run.
- Fliers, hover heroes and Shadow are untouched.
- Spider-Man's Arachnid feral run still uses its BZ1 legs.

**Stylised heroes**
- Their upper-body style is layered onto Run2 the same way as before.
- The ninjas keep their arms-back run on Run2 (Naruto's arms are about 83° back in the world).
- Sung Jinwoo's and Sonic's sprint arms now take the torso's lean out, so they stay about 80° back on Run2's deeper lean.

**Kill switch:** attribute `Run2` on `LocoPack322` (false = BZ1 Stylized Run 1 at once).

### Fist M1s (combat-pack strikes as punches)

**Which heroes.** Unarmed released heroes whose M1 is M1Motion310's family generator. Every signature chain is kept.

**The strikes**

| Pack clip | Fist strike |
|---|---|
| Slash 5 | jab / straight |
| Slash 2 | hook |
| Slash 3 | backhand |
| Slash 4 | rising uppercut |
| Slash 1 | lunging finisher |
| Bash Open Door | shoulder-barge finisher |

**Rules**
- Left-hand hits play the mirrored clip.
- Kicks and headbutts keep their 310 strike.
- Each impact frame is retimed onto the server's existing contact second, so damage, hitboxes and timing are unchanged.
- R6 arms have no hand joints, so there is no grip to close; the pack's blade prop is simply not used.

| Style | Heroes | Arm hits | Finisher |
|---|---|---|---|
| crisp | Saitama, Garou, Luffy, Black Panther, Reverse-Flash, Lex Luthor (Cristiano Ronaldo and Sonic are listed, but their chains are all kicks and headbutts, so nothing changes) | jab, backhand, uppercut | lunge |
| brawler | Ant-Man, Ash Ketchum, Cyborg, Cyclops, SpongeBob | jab, hook, uppercut | shoulder barge |
| big | Thanos, Doomsday, Bane, Venom | hook, backhand, uppercut | shoulder barge |
| air (fliers: neck and arms only, over their own M1 body) | Blue Beetle, Invincible, Iron Man, Martian Manhunter, Supergirl, Thragg, Sentry | jab, hook, uppercut | lunge |

**Not given fists**
- Casters (Doctor Strange, Scarlet Witch, Magneto): magic palms.
- Ghost Rider: chain.
- Gaara: sand.
- Sasuke, Hades, Zeus, Doctor Octopus: they hold props.
- The weapon heroes and gun heroes.

**Kill switch:** attribute `Fists`.

### Tactical Combat pack, broadly (kill switch `Tactical`)

| Moment | Clip | Who |
|---|---|---|
| Each gun M1 shot (the shared procedural gun aim, Motion135A `Gun135*`) | The pack's shot kick on the arms, over the live aim (aim pitch and legs unchanged) | Rifles (AK-12 Shoot, a 14°/9° kick; 323d2 replaced AKM Fire, whose authored kick is only 2-4°): Punisher, Stormtrooper, Boba Fett. Pistols (Pistol Fire 1, 13°): Red Hood, John Wick. Shotgun (Shotgun Fire, 11°): Terminator |
| After a burst of 2+ shots, once the gun pose ends and the hero stands still (at most once per 6 s) | AK-47 Chamber / Beretta Equip 2 (slide rack) / Shotgun Pump | Same heroes |
| Spawn / round start | AK-47 Equip / Pistol Equip / Shotgun Pump; **Tactical Mask Equip** for Deathstroke and Red Hood | Gun heroes; masked heroes |
| Standing idle outside fights | Melee Idle 1 (George Washington, Joker, Harley) / Melee Idle 2 (Battle Beast, Dexter, Sung Jinwoo), arms | The six weapon heroes |

**Left alone (authored or no generic moment)**
- **Rick Grimes's shots and reload:** his shots are an authored Blender clip over the aim, and his revolver reload is hand-keyed.
- **Deathstroke's DS236 shots and reload:** authored.
- **Gun idles, gun-carry runs and magazine reloads:** the heroes hold their own gun props with authored grip arms, and these clips would re-aim those guns.
- **RPG clips:** no hero carries an RPG.
- **Grenade, bomb and detonator clips:** every throw or explosive ability is the hero's own authored move (Punisher Frag Out, Stormtrooper Thermal Detonator, Rick Incendiary Bottle, Harley Cartwheel Bombs, Thor Mjolnir Throw...).
- **Healing (Bandage, Medkit), pickups (Pick Up / Loot), carry and doors:** the game has no such moment (no heal ability, health pickup, loot pickup or generic carry).

### Getting hit: coverage check

**Who gets reactions.** Every character the client animates gets them: all players' heroes, including the fist, weapon and gun heroes, plus every arena bot. ArenaBotService tags bots `CityTrainingAI`, which CityDirectionalAnimation registers. Reactions come from the FX `Hit` / `Block` / `Parry` / `Slam` / `KO310` events that `Combat.Hit`, the only damage path, sends for every damaging hit.

**Excluded**
- Duels (`Duel158`).
- Cinematics (`CinematicUntil`).
- Grabs and holds (FlashHeld, ForceChoked and any other hold pose).
- Physics knockdowns (`PlatformStand`).
- Admin freeze.
- One deliberate extra: while the victim is running their own authored action (casting an ability, which the server does not interrupt), that animation keeps playing.

**New in this pass:** airborne victims take the hit on the upper body only, so their legs no longer snap to a standing pose.

The OwnerSandbox216 "OPEN/GUARD DUMMY" rigs are static and never react; don't use them for tests.

**Verification.** 55 baked clips match Roblox's own playback within 0.022°. The exceptions are AK-47 Chamber and AK-47 Equip, which have keys less than 1 ms apart: 0.5° at those instants. Run2 is within 0.003° of its keys.

## Passes 4 to 6 (323g, 323h, 323i): staged offline, NOT applied yet

The owner's account was moderated on 2026-10-22 at 21:45, and Studio closed the place.

- **How it was built:** these three passes were built offline from the 21:45 recovery save and staged in `RobloxGames/Pending323/animation`.
- **What is staged:** 15 files, the `apply_animation.lua` installer (backups, base and compile checks, Edit-mode self-tests) and a README with the install steps.
- **Status:** nothing is in the game until the installer runs. Every source parses and lints clean. Runtime behaviour is unproven until the installer's tests and a Play test.

### Pass 4 (323g): running backwards, sideways and diagonally

> Owner: "FOR THE RUNNING you forgot to add the running backwards, diagonal, sideways animations".

**What it is.** An 8-way blend space for each pack gait: walk, run (Run2) and the speed-boost sprint (BZ1 Stylized Run 2).

- **Forward:** the clips the game already has.
- **Back (`Run_B`, `Sprint_B`):** the forward run played backwards.
  - The torso is brought upright about the pelvis, so legs and feet keep their angles.
  - A calmer Run2 arm pump.
  - Eyes level.
- **Left / right (`Run_L/R`, `Sprint_L/R`):** a side-shuffle, not a crossover. With rigid R6 legs a crossover step drives one leg through the other.
  - Built from BZ1 Walk Left / Right, retimed to the run's cycle.
  - Bigger side steps (×1.55 run, ×1.7 sprint) and sway (×1.3).
  - The run's flight bounce, Run2's arm pump and a light forward lean (12° / 15°).
- **Walk directions:** the walk reversed and BZ1's strafes. They are re-phased at load.
- **Blending:**
  - Every clip starts at the forward clip's right-foot contact, so all eight directions share one foot phase. The phase never runs backwards.
  - Neighbouring clips blend linearly by the travel angle (45° = half and half).
  - The angle eases at 12/s and is capped at 12 rad/s, so turns and reversals sweep instead of popping.
  - The hips put the lowest sole where the two blended clips put theirs. A plain blend of two stances sank up to 0.3 studs.
- **Where it lives:** `LocoPack322` (clips, per-hero styled versions in `ForHero`) and `LocomotionMotion178` (`dirSample`).

**Who.** Every pack hero.

- Hero styles carry over: head and arm carriage come from each hero's own gait, and held-prop arms stay.
- The hands-back runs (Sung Jinwoo, Sonic) layer on the new legs.
- Not directional:
  - Darth Vader keeps his locomotion.
  - Fliers and hover heroes keep hover and flight.
  - Shadow skates.
  - Superboy-Prime has his own actions.
  - Michael Jackson's moonwalk stays his backward gait. His sides and diagonals are directional.

**How a player gets each direction.** Arenas default to camera lock (CTRL toggles it). The hero then faces the camera and WASD moves relative to it.

- **Keys:**
  - **W:** forward (unchanged).
  - **S:** backwards.
  - **A / D:** side-shuffle left / right.
  - **W+A / W+D:** forward diagonals.
  - **S+A / S+D:** back diagonals.
  - **Gamepad stick:** any angle, blended continuously.
- **Speed picks the gait:**
  - Walking (16) gives the walk set.
  - SHIFT (sprint toggle, 26) gives the run set.
  - 36+ (Sonic's sprint, Flash, boosts) gives the sprint set.
- **Without camera lock:** the hero turns to face travel, so the side clips only show during the turn.
- **Others:**
  - Arena bots, training AIs, the tutorial NPCs (they face their target) and duel fighters (they face each other) show the side and back runs on their own.

**Kill switch:** attribute `Directional` on `LocoPack322`. The old backpedal and strafe overlays return at once. The switch cross-fades like the pack switch.

**Checked offline:**
- **Floor:** with the floor correction, no diagonal sinks below the cardinals' floor.
- **Sweeps:** in 360° sweeps (180 and 360°/s) no joint steps beyond the clips' own speed. The torso turns up to about 5°/frame on a full reversal.
- **Kill switch:** `Directional=false` reproduces the old code. The installer test checks this again in Studio.

### Pass 5 (323h): pack M1s and moves for the heroes that should have them

> Owner: "add all the m1 animations, and the cool animation packs to every character". Corrected: "eveyr character that SHOULD have it".

**What was given:**
- **Fists:** 16 more unarmed heroes strike with the pack. The shared-library and three-key strikes were generic. Exact per-hit maps; kicks are kept.
- **Signature sets:** eight keep their signature, and only their plain punches take the pack strike.
  - Batman, Superman, Flash, Hulk, Goku, Naruto, Captain America, Wonder Woman.
  - Kicks, finishers, the shield and the bracers stay.
- **Blades:** eight heroes slash with the pack.
  - Vader, Kratos, Luke, Sasuke, Deadpool, Leonardo, Napoleon, Nightwing.
  - Vader's saber and Kratos' axe are held forward out of the fist through the swing. Kratos' edge faces down, inferred from his own authored swings.
  - The new blade heroes also get the stance, guard raise, blade guard, block impact and weapon draw.
- **Fly-only heroes:** Gaara and Sebastian get jump / leap / fall / land / dash / hurt idle while not flying.
- **Shoulder charge:** Optimus Prime shoulder-charges on the plain dash.
- **Fliers:** the pass-3 "air" fist heroes now strike only when not in flight. Their flight strikes stay theirs.

**What was kept, and why:**
- Spider-Man, Doc Ock, Ghost Rider, Gaara, Doctor Strange, Scarlet Witch, Magneto, Cristiano Ronaldo and Sonic (owner rule).
- Every authored per-key Motion135 kit.
- Prop-driven and non-human kits: Grievous, Godzilla, Bowser, Chainsaw Man, the ball and pan heroes.
- Darth Maul: one-blade slashes would drive his second blade through his body.
- Tridents: the pack has no polearm strike.
- Non-fighters: Light, Trump.
- Every hover flier's flight strikes.

**Every clip is used:** all nine M1 clips (Slash 1-5, Knife 1-3, Bash) are used.

**Kill switches and opt-out:** `SigFists`, `Blades`, `FlierGround` (plus `Fists`, `Combat`, `Moves`). `A.OPTOUT[hero] = true` turns every 323h / 323i change off for that hero; it is empty by default.

### Pass 6 (323i)

**a) Doctor Doom's and Doctor Octopus' dashes**

> Owner: "some of the weird dashes are buggy, like dr dooms, dr ocks".

The pack dash never played on them: Q runs their own move. Their own moves were the bug.

- **Doom's Thruster Dash:**
  - It flew 28 studs against the shared 16-stud Q-move cap, so he stalled at 16 or snapped back 12 studs.
  - When the landing was blocked, he spent the dash standing still.
  - His cape hung dead, because the move zeroes the velocity the cape reads.
- **Ock's Mechanical Stride:**
  - The cap measured from the key press, so walking during the plant trimmed the end of the vault.
  - The cap then held him on the 16-stud ring until the move's busy time + 0.25 s after landing.
- **Fix:**
  - The cap measures a scripted move from where it starts and lets go once it ends.
  - Doom travels 16 studs and tries shorter hops when the landing is blocked.
  - Every cape follows scripted moves (was Vader only).
  - Both are excluded from the pack dash fallback.
  - The stall at the start and the hitch at the end were left over. Pass 6e (below) fixes them.

**b) The Tactical pack, broadly**

> Owner: "Add the gun animations, the grenade throwings. Look through the entire tactical combat ones."

- **Gun holds:**
  - **Heroes:** Punisher (rifle), Stormtrooper and Boba Fett (blasters), John Wick, Rick Grimes and Megamind (pistols), Red Hood (twin pistols, akimbo), Terminator (shotgun), and Deathstroke's pistol.
  - **Ready:** combat-ready within 4 s of a fight.
  - **Low:** rifles are lowered outside fights.
  - **Running:** the gun is carried across the body.
- **Reloads and racks:** a reload after an emptied gun ability or every second burst; the rack otherwise.
- **Fidgets:** the rifle inspection after 9 s idle, and the selector flick in fights.
- **Shot kicks:** they alternate between the pack's fire clips.
- **Round-start draws:** John Wick and the Terminator draw their guns at round start.
- **The Terminator:** the scoped-pistol ADS, the Terminator's shell-by-shell reload, and his shotgun put away when he swaps to the plasma rifle.
- **Prop alignment:**
  - The pack's prop motion was extracted as a seventh channel: the gun in right-arm space, barrel -Y / top -Z / grip origin, the same convention as the game's guns. The right hand and the support hand sit on the hero's own gun.
  - Heroes whose gun rides a Weapon joint take it exactly.
  - Welded guns take the arms; the pack barrel and the welded barrel differ by 5-17°, and the support hand stays on the gun.
- **Throws and gadgets:**
  - **Grenade throw:** Pull Pin and Throw plays on the grenade-type throws. Its release is aligned on each ability's own release second.
    - Punisher Frag Out, Red Hood's charge, Stormtrooper's thermal detonator, Deathstroke's stun grenade, Rick's molotov, Joker's gas, Walter's flask and mercury, Link's bomb.
  - **Held grenade:** while a throw arc is aimed, the local player's hero takes the grenade out and holds it (Grenade Equip / Idle).
  - **Detonator:** Bomb Detonation is Walter's key-fob press.
  - **Mask Equip:** Mask Equip is Walter's Heisenberg hat, and nine more masked heroes put their mask or helmet on at round start.
- **Every Tactical clip is used or has a concrete reason:** see `su323anim/inventory.md`.
  - No shoulder launcher (RPG).
  - No first-aid, consumable, door, carry or pickup moment.
  - Some clips are duplicates of the ones used.
- **Kill switches:** `GunHold`, `Throws`.

**c) Deathstroke's sniper**

> Owner: "fix the holding for sniper".

- **Cause:** the rifle was welded up the arm. The barrel pointed back over his shoulder (`Angles(+pi/2)`), one hand held it, and it floated to his left. The left arm reached for a rifle that used to sit on the torso.
- **Fix, server side:**
  - The rifle is at 0.7 scale on a grip motor in the right fist (`DSSniperGrip323`): barrel out, scope up.
  - The tracer and casing come from the shouldered rifle.
- **Fix, client side:** Anim323 seats it in the pack's two-handed rifle poses, with the stock to the shoulder and the left hand on the handguard:
  - lowered idle and combat-ready;
  - walking and running;
  - scope, which aims with the camera for the local player;
  - shot kick;
  - bolt rack on every reload pose (AK-47 Chamber);
  - the V switch (AKS-74 Equip).
- **Kill switch:** `Sniper`.

**d) Darth Maul's dashing Saber Spin**

> Owner: "Make mauls saber spin a dashing spin. Like in battlefront 2."

- **Sequence:**
  1. A low coil (0.2 s).
  2. He dashes 22 studs along the aim in 0.66 s, through enemies, with three full body turns. The double saber is locked flat across the waist, so both blades sweep one disc.
  3. A skid-stop and a settle.
- **Hits:** five ticks along the swept path (5 damage each; stun 0.4 on the first four, the last knocks back). The per-hit numbers are unchanged, an enemy is hit at most once per tick, and the cooldown stays 11.
- **Effects:**
  - Blade flare and hum.
  - A red arc on each blade, off by default under `SaberTrailPolicy133` (no saber trails). `MaulSpinArcs323 = true` on `Cues135H` shows them.
  - Dust and floor sparks along the path.
  - Skid dust.
- **Duel version:** the duel keeps the old stalk (`MAUL135Spin`).

**e) Doctor Doom's and Doctor Octopus' Q moves, flown by the player (6e)**

> Coordinator: port Doom's and Ock's Q moves to the client-predicted path that `DashMotion310` uses for plain dashes, so the start and end stutter goes away.

- **Cause:** both moves took the root on the server (`SetNetworkOwner(nil)`) and dragged it along a CFrame path.
  - The hero froze for about a ping when the server took the root.
  - He hitched again when the root was handed back.
  - `DashMotion310` had already removed this from plain dashes.
- **Fix (`DashMotion310` owner moves):** the player's own client now flies the move on its own root, starting on the key press.
  - It uses the same wind-up (Doom 0.12 s, Ock 0.2 s), path, easing, arc (1.8 / 6.5), wall stop and landing rule as the server path.
  - Doom keeps the 16 / 12 / 8 hops. Ock vaults 16 studs and stays over the floor.
  - The SpiderClient Q press passes the aim, so the move goes the same way as the server's.
- **What the server still does:**
  - It validates the cast, as before.
  - It picks and checks the landing and publishes it (`QMove323To`). The client always steers to it; its own landing only gets the move going before the server's arrives.
  - It keeps `NewHeroMoving` up while the owner flies the move. The 16-stud cap measures the trip from there, with 4 studs of slack (`OwnerMove323`) because the server sees the move a ping late.
  - It keeps every pose, cooldown, cue, the trail and any hit.
- **Unchanged:** bots keep the server path (the server owns them anyway). The 6a distances, cap fix and cape fix stay.
- **Kill switch:** `OwnerMoves323 = false` on `SpiderCombat.DashMotion310` puts both moves back on the server path.
- **Offline check:** a timing model of 300 cases. Pings 30-400 ms, interpolation delay 50-150 ms, standing, walking or sprinting in any direction during the wind-up, predicted and unpredicted. Results:
  - The cap never clamped. The worst trip the server saw was 16.04 studs, against a limit of 20.
  - The hero landed within about 1 stud of the server's landing.
  - A predicted move's server window always closed on the landing.

### Hero by hero (pass 5 decision, reason, other pack systems)

| Hero | Released | M1 decision | Reason | Other pack systems |
|---|---|---|---|---|
| ATrain | - | keep | authored per-key, character-specific M1 (Motion135 kit, Blender re-bake) | 8-way directional runs (323g) |
| Aang | - | keep | authored per-key, character-specific M1 (Motion135 kit, Blender re-bake) | 8-way directional runs (323g) |
| Aizen | - | keep | authored per-key, character-specific M1 (Motion135 kit, Blender re-bake) | 8-way directional runs (323g) |
| AntMan | yes | pack fists (pass 3) | generator strikes; brawler profile | 8-way directional runs (323g) |
| Aquaman | yes | keep | two-handed trident thrusts: the pack has no polearm strike | 8-way directional runs (323g) |
| ArmanTsarukyan | - | GIVE pack fists (crisp) | MMA jab-cross from the shared strike library; kicks kept | 8-way directional runs (323g) |
| AshKetchum | yes | pack fists (pass 3) | generator strikes; brawler profile | 8-way directional runs (323g) |
| Atrocitus | - | keep | authored per-key, character-specific M1 (Motion135 kit, Blender re-bake); hover flier | - |
| Bane | yes | pack fists (pass 3) | generator strikes; big profile | 8-way directional runs (323g) |
| Batman | yes | GIVE plain punches only | straight and hook take the pack; low kick and tornado kick stay | round-start mask / helmet; 8-way directional runs (323g) |
| BattleBeast | yes | pack weapon M1 (pass 3) | pass 3 weapon chain | 8-way directional runs (323g) |
| BeastBoy | - | keep | authored per-key, character-specific M1 (Motion135 kit, Blender re-bake) | 8-way directional runs (323g) |
| Ben10 | - | keep | authored per-key, character-specific M1 (Motion135 kit, Blender re-bake) | 8-way directional runs (323g) |
| BlackAdam | - | keep | authored per-key, character-specific M1 (Motion135 kit, Blender re-bake); hover flier | - |
| BlackPanther | yes | pack fists (pass 3) | generator strikes; crisp profile | 8-way directional runs (323g) |
| BlueBeetle | yes | pack fists (pass 3), now only when not in flight | generator strikes; arms over its own flight body | - |
| BobaFett | - | gun M1 kept (hold-to-fire) | no melee M1; pack kick on shots (variants) | gun hold / carry / reload / fidgets: rifle (welded blaster: arms); round-start mask / helmet |
| Bowser | - | keep | non-human kit (claws, headbutt, shell) | 8-way directional runs (323g) |
| CaptainAmerica | yes | GIVE plain punches only | the straight takes the pack; shield bash and kicks stay | 8-way directional runs (323g) |
| Carnage | - | keep | symbiote blade-arms, authored per key | 8-way directional runs (323g) |
| ChainsawMan | - | keep | prop-driven: arm and head saws | 8-way directional runs (323g) |
| Constantine | - | keep | authored per-key, character-specific M1 (Motion135 kit, Blender re-bake) | 8-way directional runs (323g) |
| CristianoRonaldo | yes | keep | kick specialist (owner rule) | 8-way directional runs (323g) |
| Cyborg | yes | pack fists (pass 3) | generator strikes; brawler profile | 8-way directional runs (323g) |
| Cyclops | yes | pack fists (pass 3) | generator strikes; brawler profile | 8-way directional runs (323g) |
| Daredevil | - | keep | authored per-key, character-specific M1 (Motion135 kit, Blender re-bake) | round-start mask / helmet; 8-way directional runs (323g) |
| Darkseid | - | GIVE pack fists (big) | shared-library haymaker / backhand / shoulder charge / uppercut; kicks kept | 8-way directional runs (323g) |
| DarthMaul | - | keep | authored double-saber twirls (Motion135H): one-blade machete slashes would drive his second blade through his body | Saber Spin is now a dashing spin (323i); 8-way directional runs (323g) |
| DarthVader | yes | GIVE pack slashes | Saber1-3 take Slash 2 / 3 / 1; the saber is held forward out of the fist through the swing (VaderGrip) | - |
| Deadpool | - | GIVE pack slashes | twin katanas: right / left (mirrored) Slash 2, roundhouse kept, Slash 1 finisher | round-start mask / helmet; blade stance, guard raise, blade guard, block impact, weapon draw; 8-way directional runs (323g) |
| Deathstroke | yes | gun M1 kept (hold-to-fire) | no melee M1; pack kick on shots | gun hold / carry / reload / fidgets: pistol (welded) + two-handed sniper (grip motor); throws: Stun Grenade (+ held grenade while aiming); 8-way directional runs (323g) |
| DexterMorgan | yes | pack weapon M1 (pass 3) | pass 3 knife chain | 8-way directional runs (323g) |
| DoctorDoom | - | GIVE pack fists (brawler) | shared-library palm / backhand / two-palm; kicks kept | never the pack dash (own Q move fixed in 323i); 8-way directional runs (323g) |
| DoctorOctopus | yes | keep | tentacle signature (owner rule) | never the pack dash (own Q move fixed in 323i); 8-way directional runs (323g) |
| DoctorStrange | yes | keep | caster gestures (owner rule) | - |
| Doomsday | yes | pack fists (pass 3) | generator strikes; big profile | 8-way directional runs (323g) |
| ElonMusk | - | GIVE pack fists (brawler) | shared-library jab-cross-haymaker; kicks kept | 8-way directional runs (323g) |
| Eren | - | keep | authored per-key, character-specific M1 (Motion135 kit, Blender re-bake) | 8-way directional runs (323g) |
| Flash | yes | GIVE plain punches only | two straights take the pack; side kick stays | 8-way directional runs (323g) |
| Gaara | yes | keep | sand signature (owner rule) | jump / leap / fall / land / dash / hurt idle while not flying |
| Garou | yes | pack fists (pass 3) | generator strikes; crisp profile | 8-way directional runs (323g) |
| GeneralGrievous | - | keep | non-human kit: four sabers on four arms | 8-way directional runs (323g) |
| GeorgeWashington | yes | pack weapon M1 (pass 3) | pass 3 weapon chain | 8-way directional runs (323g) |
| GhostRider | yes | keep | chain signature (owner rule) | 8-way directional runs (323g) |
| Godzilla | - | keep | non-human kit (rakes, bite, tail) | 8-way directional runs (323g) |
| Gojo | - | keep | his own authored kit (GojoMotion315) | 8-way directional runs (323g) |
| Goku | yes | GIVE plain punches only | straight and hook take the pack arms (not in flight); round kick and dragon fist stay | - |
| GordonRamsay | - | keep | prop-driven: frying pan | 8-way directional runs (323g) |
| GreenArrow | yes | GIVE pack fists (crisp) | M1Motion310 family generator (ranged) punches; kicks kept | 8-way directional runs (323g) |
| GreenLantern | yes | keep | ring-construct signature set (5th-hit construct sword) | - |
| Hades | yes | keep | regal spell gestures (caster-like) | 8-way directional runs (323g) |
| HarleyQuinn | yes | pack weapon M1 (pass 3) | pass 3 weapon chain | 8-way directional runs (323g) |
| HarryPotter | yes | keep | wand caster (hold-to-fire spell), no melee M1 | 8-way directional runs (323g) |
| Homelander | - | GIVE pack fists (air), arms only, not in flight | shared-library cross / backhand / double hammer; kicks kept | - |
| Hulk | yes | GIVE plain punches only | hook, backhand, uppercut take the pack; the smash stays | 8-way directional runs (323g) |
| Ichigo | - | keep | authored per-key, character-specific M1 (Motion135 kit, Blender re-bake) | 8-way directional runs (323g) |
| Invincible | yes | pack fists (pass 3), now only when not in flight | generator strikes; arms over its own flight body | - |
| IronMan | yes | pack fists (pass 3), now only when not in flight | generator strikes; arms over its own flight body | - |
| Isagi | - | keep | kick specialist: soccer strikes | 8-way directional runs (323g) |
| Itachi | - | GIVE pack fists (crisp) | three-key authored strikes; kicks kept | 8-way directional runs (323g) |
| JohnWick | - | gun M1 kept (hold-to-fire) | no melee M1; pack kick on shots (variants) | gun hold / carry / reload / fidgets: pistol (Weapon joint); 8-way directional runs (323g) |
| JohnnyLawrence | - | GIVE pack fists (crisp) | three-key authored strikes (stiff); kicks kept | 8-way directional runs (323g) |
| Joker | yes | pack weapon M1 (pass 3) | pass 3 weapon chain | throws: Laughing Gas (+ held canister while aiming); 8-way directional runs (323g) |
| Kakashi | - | GIVE pack fists (crisp) | three-key authored strikes; kicks kept | 8-way directional runs (323g) |
| Knuckles | - | keep | authored per-key, character-specific M1 (Motion135 kit, Blender re-bake) | 8-way directional runs (323g) |
| Kratos | yes | GIVE pack slashes | KratosAxe1-3 take Slash 2 / 3 / 1; the axe is held forward, edge down, through the swing (KratosGrip) | 8-way directional runs (323g) |
| Kunigami | - | keep | kick specialist: soccer strikes and header | 8-way directional runs (323g) |
| LebronJames | - | keep | prop-driven: basketball | 8-way directional runs (323g) |
| Leonardo | - | GIVE pack slashes | twin katanas: right / left (mirrored) Slash 2, roundhouse kept, Slash 1 finisher | blade stance, guard raise, blade guard, block impact, weapon draw; 8-way directional runs (323g) |
| Levi | - | keep | authored per-key, character-specific M1 (Motion135 kit, Blender re-bake) | 8-way directional runs (323g) |
| LexLuthor | yes | pack fists (pass 3) | generator strikes; crisp profile | 8-way directional runs (323g) |
| LightYagami | - | keep | non-fighter: palm, backhand and notebook swat are his character | 8-way directional runs (323g) |
| Link | - | keep | authored per-key, character-specific M1 (Motion135 kit, Blender re-bake) | throws: Remote Bomb; 8-way directional runs (323g) |
| Loki | - | keep | authored per-key, character-specific M1 (Motion135 kit, Blender re-bake) | 8-way directional runs (323g) |
| Luffy | yes | pack fists (pass 3) | generator strikes; crisp profile | 8-way directional runs (323g) |
| LukeSkywalker | - | GIVE pack slashes | four authored cuts become Slash 3 / 4 / 2 / 1 (the brief named him; saber welded, follows the arm) | blade stance, guard raise, blade guard, block impact, weapon draw; 8-way directional runs (323g) |
| Madara | - | keep | authored per-key, character-specific M1 (Motion135 kit, Blender re-bake) | 8-way directional runs (323g) |
| Magneto | yes | keep | caster gestures (owner rule) | - |
| Mario | - | keep | authored per-key, character-specific M1 (Motion135 kit, Blender re-bake) | 8-way directional runs (323g) |
| MartianManhunter | yes | pack fists (pass 3), now only when not in flight | generator strikes; arms over its own flight body | - |
| Megamind | - | gun M1 kept (hold-to-fire) | no melee M1; pack kick on shots (variants) | gun hold / carry / reload / fidgets: ray gun as a pistol (Weapon joint, no reloads); 8-way directional runs (323g) |
| MichaelJackson | - | keep | dance-move signature strikes | 8-way directional runs (323g) |
| MichaelJordan | - | keep | prop-driven: basketball | 8-way directional runs (323g) |
| Minato | - | keep | authored per-key, character-specific M1 (Motion135 kit, Blender re-bake) | 8-way directional runs (323g) |
| MinecraftSteve | - | keep | blocky stiff-limb signature | throws: held TNT while aiming; 8-way directional runs (323g) |
| MoonKnight | - | keep | authored per-key, character-specific M1 (Motion135 kit, Blender re-bake) | round-start mask / helmet; 8-way directional runs (323g) |
| MrBeast | - | GIVE pack fists (brawler) | semi-procedural Motion134C strikes; kicks kept | 8-way directional runs (323g) |
| NapoleonBonaparte | - | GIVE pack slashes | sabre sweep / rise / thrust from the shared library: Slash 2 / 4 / 1, front kick kept | blade stance, guard raise, blade guard, block impact, weapon draw; 8-way directional runs (323g) |
| Naruto | yes | GIVE plain punches only | straight and hook take the pack; both kicks stay | 8-way directional runs (323g) |
| Nightwing | - | GIVE pack slashes | escrima sticks, three-key authored strikes: Slash 5 / 5 (mirrored) / 1, kick kept | blade stance, guard raise, blade guard, block impact, weapon draw; 8-way directional runs (323g) |
| Obito | - | GIVE pack fists (crisp) | three-key authored strikes; kicks kept | 8-way directional runs (323g) |
| OliverAiku | - | GIVE pack fists (crisp) | semi-authored punches; kicks kept | 8-way directional runs (323g) |
| OptimusPrime | - | GIVE pack fists (big) | shared-library haymaker / backhand / double hammer; kicks kept | shoulder-charge dash; 8-way directional runs (323g) |
| Pain | - | keep | authored per-key, character-specific M1 (Motion135 kit, Blender re-bake) | 8-way directional runs (323g) |
| Pennywise | - | keep | non-human claws and bite | 8-way directional runs (323g) |
| PoisonIvy | - | keep | authored per-key, character-specific M1 (Motion135 kit, Blender re-bake) | 8-way directional runs (323g) |
| Poseidon | yes | keep | two-handed trident thrusts: the pack has no polearm strike | 8-way directional runs (323g) |
| Predator | - | keep | authored per-key, character-specific M1 (Motion135 kit, Blender re-bake) | round-start mask / helmet; 8-way directional runs (323g) |
| Punisher | yes | gun M1 kept (hold-to-fire) | no melee M1; pack kick on shots (variants) | gun hold / carry / reload / fidgets: rifle (Weapon joint: pack prop motion); throws: Frag Out; 8-way directional runs (323g) |
| RaidenMK | - | keep | authored per-key, character-specific M1 (Motion135 kit, Blender re-bake) | 8-way directional runs (323g) |
| Raven | - | keep | authored per-key, character-specific M1 (Motion135 kit, Blender re-bake); hover flier | - |
| RedHood | - | gun M1 kept (hold-to-fire) | no melee M1; pack kick on shots (variants) | gun hold / carry / reload / fidgets: twin pistols akimbo (Weapon + ExtraLeft joints); throws: Concussion Charge; 8-way directional runs (323g) |
| ReverseFlash | yes | pack fists (pass 3) | generator strikes; crisp profile | 8-way directional runs (323g) |
| RickGrimes | yes | gun M1 kept (hold-to-fire) | no melee M1; pack kick on shots | gun hold / carry / reload / fidgets: revolver (welded: arms); throws: Incendiary Bottle; 8-way directional runs (323g) |
| Saitama | yes | pack fists (pass 3) | generator strikes; crisp profile | 8-way directional runs (323g) |
| Sasuke | yes | GIVE pack slashes | the generator threw unarmed moves while holding the chokuto: now Slash 5 / 2 / 3 / 1 | blade stance, guard raise, blade guard, block impact, weapon draw; 8-way directional runs (323g) |
| ScarletWitch | yes | keep | caster gestures (owner rule) | - |
| Scorpion | - | keep | authored per-key, character-specific M1 (Motion135 kit, Blender re-bake) | round-start mask / helmet; 8-way directional runs (323g) |
| Sebastian | - | GIVE pack fists (crisp) | shared-library boxing combination; kicks kept | jump / leap / fall / land / dash / hurt idle while not flying |
| Sentry | yes | pack fists (pass 3), now only when not in flight | generator strikes; arms over its own flight body | - |
| Shadow | - | keep | authored per-key, character-specific M1 (Motion135 kit, Blender re-bake) | - |
| Shazam | - | keep | authored per-key, character-specific M1 (Motion135 kit, Blender re-bake); hover flier | - |
| SilverSurfer | - | keep | board sweep signature, hover flier | - |
| Sinestro | - | keep | authored per-key, character-specific M1 (Motion135 kit, Blender re-bake); hover flier | - |
| SoldierBoy | - | GIVE pack fists (brawler) | shared-library boxing; kicks kept | 8-way directional runs (323g) |
| Sonic | yes | keep | kick specialist (owner rule) | 8-way directional runs (323g) |
| SpiderMan | yes | keep | signature web-assisted kicks and flips (SpiderMotion316) | 8-way directional runs (323g) |
| SpongeBob | yes | pack fists (pass 3) | generator strikes; brawler profile | 8-way directional runs (323g) |
| Starfire | - | keep | authored per-key, character-specific M1 (Motion135 kit, Blender re-bake); hover flier | - |
| Storm | - | keep | authored per-key, character-specific M1 (Motion135 kit, Blender re-bake); hover flier | - |
| Stormtrooper | - | gun M1 kept (hold-to-fire) | no melee M1; pack kick on shots (variants) | gun hold / carry / reload / fidgets: rifle (welded blaster: arms); throws: Thermal Detonator (+ held grenade while aiming); round-start mask / helmet; 8-way directional runs (323g) |
| SubZero | - | keep | authored per-key, character-specific M1 (Motion135 kit, Blender re-bake) | round-start mask / helmet; 8-way directional runs (323g) |
| Sukuna | yes | keep | Starter Pack exclusive signature set | 8-way directional runs (323g) |
| SungJinwoo | yes | pack weapon M1 (pass 3) | pass 3 knife chain | 8-way directional runs (323g) |
| SuperboyPrime | - | keep | his own Blender actions | - |
| Supergirl | yes | pack fists (pass 3), now only when not in flight | generator strikes; arms over its own flight body | - |
| Superman | yes | GIVE plain punches only | overhand and hook take the pack arms (not in flight); the flying fist stays | - |
| Tatsumaki | - | keep | authored per-key, character-specific M1 (Motion135 kit, Blender re-bake); hover flier | - |
| Terminator | - | gun M1 kept (hold-to-fire) | no melee M1; pack kick on shots (variants) | gun hold / carry / reload / fidgets: shotgun (Weapon joint); 8-way directional runs (323g) |
| Thanos | yes | pack fists (pass 3) | generator strikes; big profile | 8-way directional runs (323g) |
| Thor | yes | keep | Mjolnir signature set (thunder slam) | - |
| Thragg | yes | pack fists (pass 3), now only when not in flight | generator strikes; arms over its own flight body | - |
| Trump | - | keep | non-fighter comedic slaps | 8-way directional runs (323g) |
| Ultron | - | keep | hover flier: flight strikes stay; blade-hand chops | - |
| Vegeta | - | keep | authored per-key, character-specific M1 (Motion135 kit, Blender re-bake); hover flier | - |
| Venom | yes | pack fists (pass 3) | generator strikes; big profile | 8-way directional runs (323g) |
| WalterWhite | - | GIVE pack fists (brawler) | shared-library jab-cross-haymaker; kicks kept | throws: flask, fulminated mercury, key-fob detonator, Heisenberg hat; 8-way directional runs (323g) |
| Wolverine | yes | keep | claw paths authored as a signature (Logan profile) | 8-way directional runs (323g) |
| WonderWoman | yes | GIVE plain punches only | sword thrust and rising cut take the pack slashes; shield bash and bracers stay | 8-way directional runs (323g) |
| Yoda | - | keep | authored per-key, character-specific M1 (Motion135 kit, Blender re-bake) | 8-way directional runs (323g) |
| Zeus | yes | keep | regal lightning gestures (caster-like) | 8-way directional runs (323g) |

### Found while working, not fixed (outside the brief)

- **Batman's grapple claw** (owner: leave as is (2026-10-22)):
  - In `ServerScriptService.SpiderCombat`, a comment swallows `local wall=workspace:Raycast(...)` (line ~1772 of the 21:45 source, ~1790 in the staged file).
  - The claw therefore never stops at walls. The staged file keeps that line unchanged.
- **Other scripted moves:** every other `K.move` / `travel()` user, including Maul's 6d spin dash, still takes the root on the server, with the same stall and hitch. Pass 6e ported only Doom and Ock.

### Play-test checklist (passes 4 to 6)

**12. Directional runs (camera lock on)**
- **Back and sides.** As Batman, hold S, then A, then D, at walk (16) and with SHIFT (26).
  - Expect: upright back-run with a calm arm pump; side-shuffles with the run's bounce. The feet stay on the floor.
- **Diagonals and turning.** Hold W+A and S+D.
  - Expect: diagonals in between.
  - Expect: turning the camera while running sweeps smoothly.
- **Sprint set.** Run at 36+ as Sonic (SHIFT) or Flash.
  - Expect: the sprint set.
- **Unchanged.** Vader, Superman hovering, and Michael Jackson moonwalking backwards.
- **Kill switch.** Flip `LocoPack322.Directional` off mid-run.
  - Expect: the old look back, with no pop.

**13. Pass 5**
- **New fists.** M1 chains as Elon Musk, Darkseid, Optimus Prime and Green Arrow.
  - Expect: pack strikes, kicks unchanged.
- **Signature sets.** As Batman: the straight and hook are new, the low kick and tornado kick are his.
  - Superman in flight: his own strikes.
- **Vader.** Saber1-3.
  - Expect: forehand, backhand and lunge, the saber forward out of the fist.
- **Kratos.** Axe swings.
  - Expect: the axe edge leads.
- **Gaara and Sebastian.** Jump, land and dash on the ground.

**14. Pass 6**
- **Doom.** Q forward, standing and while sprinting.
  - Expect: a 16-stud dash with no stall or snap-back; the cape swings.
  - Expect (6e): no freeze when it starts and no hitch when it lands; the camera stays smooth.
- **Doom, blocked landing.** Q at a wall or a ledge.
  - Expect: he stops at the wall, or takes a shorter hop (12 or 8).
- **Doc Ock.** Q, then walk on at once after landing.
  - Expect: not held back.
  - Expect (6e): the vault starts on the plant with no freeze and lands with no hitch; the tentacles land where he lands.
- **A second player watching (6e).** Watch Doom and Ock dash from another client.
  - Expect: a smooth arc, with no teleport at the end.
- **Bots (6e).** An arena bot Doom or Ock dashes as before (server path).
- **Hit mid-move (6e).** Stun or knock Doom down during the dash.
  - Expect: the dash stops and the knockback carries him.
- **Kill switch (6e).** `OwnerMoves323 = false` on `DashMotion310`.
  - Expect: the server flies both moves again (the 6a version).
- **Punisher.** Stand idle.
  - Expect: rifle lowered. Fight, and it is shouldered.
- **Punisher, running.** Run.
  - Expect: carried.
- **Punisher, reloads.** Fire bursts.
  - Expect: bolt rack, and every second time a magazine change.
- **Red Hood.** Expect: akimbo pistols.
- **Grenades.** Frag Out, Red Hood's charge, the stun grenade.
  - Expect: pin and throw, the release on the hit.
- **Held throw.** Hold Deathstroke's grenade key.
  - Expect: the grenade held ready.
- **Deathstroke, sniper.** Switch to the sniper (V).
  - Expect: equip, two-handed hold, the stock at the shoulder.
- **Deathstroke, scope and shoot.** RMB scope, aim up and down, and shoot.
  - Expect: rifle kick, then a bolt rack.
  - Expect: the tracer from the muzzle.
- **Maul.** X.
  - Expect: coil, a 22-stud spinning dash through a bot (up to five hits), the skid-stop.
  - Expect: the cooldown is 11.
- **Kill switches.** Flip `GunHold`, `Throws`, `Sniper` and `OwnerMoves323` off, and `MaulSpinArcs323` on (it is off by default).
  - Expect: each turns its part off (or the arcs on) at once.

## Pass 324c (2026-10-23): applied in Studio (Edit, not saved)

Studio was back. The coordinator ran `apply_animation.lua`: all 15 files went in, with backups `*_pre323g/h/i`. Everything below was then done live in Edit mode. Nothing was saved, published or uploaded.

### 1. Directional reversal pop (pass 4 test failure)

- **Failure:** `323g directional locomotion`, 10 checks. The first was `SungJinwoo run F>B: joint 3 steps 5.9 deg/frame (steady 2.9)`.
- **Cause, 4 checks (a real pop):** on a forward-to-back or forward-right-to-back-left reversal, the travel angle swept at up to 12 rad/s.
  - The torso lean flips between the forward and the back run.
  - The hands-swept-back arms (Sung Jinwoo's run, Sonic's sprint) are held at a world angle, so they copy that lean flip in about two frames.
  - **Fix (`LocomotionMotion178`):** the angle now sweeps at most 9 rad/s. A full reversal blends through the side run in about 0.35 s. The 360°/s sweep tests are unaffected.
  - **Margins:** Sung Jinwoo run 0.8 °/frame, Sonic sprint 0.5 °/frame. Every other hero has more.
- **Cause, the other 6 checks (wrong expectations in the test, not in the game):**
  - **Batman / Superman "Directional=false differs from the old code by 0.056":** the same build run twice also gives 0.056. `ToAxisAngle`'s acos reads 0.056° on two identical rotations. The test now compares the axis vectors.
  - **"Sung Jinwoo run 0°: right arm -24°":** one frame (180) sits at the front of the arm swing. The old code gives the same -24. The test now uses the mean over two strides: -33° at 0°, -60° at 180°.
  - **"kill switch flip: legs 19.7 / 36.6 °/frame":** the old strafe run itself steps 37-39 °/frame, which is the pop pass 4 replaced. The flip now only may not exceed the worse of the two modes.
- **Result:** the test passes. The staged `Pending323` copy of `LocomotionMotion178` and the tests carry the same fix.

### 2. The two new packs (kill switches `FistStyles`, `RpgCombat` on `Anim323`)

> Owner: "Include animations from these two packs i sent".

- **Packs:**
  - *RPG Combat Animation Pack R6* (`.rbxl`).
  - *5+ Fists Styles Animations & Models* (Skater Studios, `.zip`).
- **Handling:**
  - Each was copied or extracted into its own new folder: `su323anim/in_rpg`, `su323anim/in_fists`.
  - They were read with `python -I` only. Neither place holds a script.
  - The bundled Moon Animator plugin was not installed. Nothing from either file was inserted into the game.
  - **Licence (Skater Studios):** use inside Roblox projects only; no resale, redistribution or leaks. Nothing was uploaded.
- **Baking:**
  - The clips were baked into `SpiderCombat.FistPack324` (23 clips) and `SpiderCombat.RpgPack324a` / `RpgPack324b` (47 clips, split to stay under 195,000 characters).
  - They are keyframe sampled, since every clip is Linear eased.
  - Every strike entry carries its measured contact second (`Contact`), the striking limb, and the author's own hit marker where the pack has one.
    - The RPG `HitFrame` keyframes agree with the measurement within 0.02 s on every melee clip.

**Fist styles (unarmed pack-fist heroes):**
- **How it works:**
  - A hit keeps its role and hand from the hero's map: straight, hook, backhand, uppercut or finisher (a barge takes the finisher).
  - It plays that style's clip, mirrored for the other hand.
  - Generator heroes' kicks take the style's kicks. Kicks an exact map keeps stay theirs.
  - Fliers use their style only on the ground, as before; in flight their own strikes play.
- **Signature sets (`A.SIG`) are unchanged.** Sonic and Cristiano Ronaldo stay kick specialists (owner rule).

| Style | What it looks like | Heroes | Why |
|---|---|---|---|
| 1 brawler | wide haymakers, overhand, shoulder turn | Ant-Man, Ash Ketchum, SpongeBob, Elon Musk, Walter White, MrBeast, Invincible, Sentry, Homelander, Thragg | untrained or raw-power fighters who throw from the shoulder |
| 2 boxer | cross, left and right hooks, side kick | Saitama, Lex Luthor, Cyclops, Arman Tsarukyan, Sebastian, Soldier Boy, Green Arrow, Martian Manhunter, Supergirl | trained, compact punchers. Saitama's punches are plain straights. Arman and Sebastian box. |
| 3 martial artist | lunging jab and cross, high kick, spinning back kick | Garou, Johnny Lawrence, Itachi, Kakashi, Obito, Reverse-Flash, Oliver Aiku, Black Panther | martial arts, karate and taijutsu, plus precise speedster strikes |
| 4 heavy (gauntlets) | planted power straight, heavy hooks | Cyborg, Doomsday, Bane, Darkseid, Optimus Prime, Doctor Doom, Blue Beetle, Iron Man | armoured or giant: the gauntlet style's weight |
| 5 kicker | snap kicks, roundhouse, sweep, one downward punch | Luffy | his whip kicks (M2 / M3 are kicks) |
| 6 feral | low, fast lunges and kicks | Venom | the symbiote's lunging swipes |

- **Not used:**
  - Style 1 `M1 4`: a 1.08 s three-punch flurry, longer than any M1 hit.
  - Style 1 `M1 2` (hook): the guard hand drifts out past the hooking fist, so its contact reads ambiguously. The overhand plays the hook role.
  - Style 6 `M3`: it starts already extended, so it has no wind-up to time.
  - Each style's Idle, Walk, Block, Skill1 and Skill2:
    - the BZ1 walk stays (owner);
    - idles stay the relaxed family idles;
    - Skill loops have no matching ability.
  - The pack's "Getting Hit" set: the same clips as the hit pack already in the game.

**RPG weapon sets (weapon and melee heroes):**
- **What each hero gets:** M1s from the set's five-hit combo. Their kicks stay theirs.
- **Guard and idle:** heroes with a pack stance also guard with the set's Block, and use its weapon idle where the set has one.
- **Thanos** takes the Gauntlet set instead of a fist style.

| Set | Heroes | Why |
|---|---|---|
| Katana | Sasuke, Luke Skywalker | Sasuke's chokuto; Luke's two-handed saber cuts |
| Dual Sword | Deadpool, Leonardo, Nightwing | twin katanas; Nightwing's twin escrima sticks |
| Dagger | Dexter Morgan, Sung Jinwoo, Joker | knife; daggers; Joker's one-handed crowbar |
| Rapier | Napoleon Bonaparte, George Washington | sabre / officer's sword: fencing cuts and thrusts |
| ~~Greatsword~~ | ~~Harley Quinn, Battle Beast~~ | dropped in 324h: the poses put their fist-fixed weapons through their bodies (see 324h) |
| Spear | Aquaman, Poseidon | tridents. Pass 5 kept them only because no pack had a polearm. |
| Gauntlet | Thanos | the Infinity Gauntlet's heavy punches |

- **Kept as they were:**
  - Vader (saber rules).
  - Kratos (axe grip).
  - Darth Maul (double saber).
  - Wonder Woman (signature set).
  - Ichigo, Levi and Link (authored signature kits).
- **Not used:**
  - Scythe: nobody in the roster carries one.
  - Bow: Green Arrow's M1 is punches; his bow is his abilities.
  - Dual Guns: the gun heroes' M1 is hold-to-fire, which the gun holds own.
  - Critical: a 1-1.5 s heavy attack with no ability slot to match.
  - Grip / GripVictim: a paired grab that needs victim sync.
  - Parry / ParryHit / BlockReact: the combat agent owns the parry event.
  - The Movement set (dashes, climbs, double jump, carries, weapon sprints): Movement System R6 already covers dashes and climbs, and the game has no double jump or carry.
  - The weapon sprints: weapon heroes keep their held-weapon arms over the BZ1 legs.

### 3. Timing contract (`CombatTiming324`, switch `Timing324` on `Anim323`)

> Owner: hits register before the strike visibly lands. Contract: every M1's contact pose (fist, foot or blade at full extension) lands at `age == entry.windup` for a pose of length `entry.duration`.

- **Contact = measured.** The contact is the striking hand or foot at its farthest reach toward the target (forward of the root):
  - the first frame within 0.05 studs of full extension (a held kick plateaus);
  - after a wind-up, not in the first 15 % of the pose, nor in the recovery after 90 %;
  - the striking limb is the one that ends farthest out, with at least a stud gained.
  - Tools: `su323anim/tools/contact324.py` (pack clips) and the same rule in Lua inside `Anim323` (the heroes' own clips).
- **Pack strikes** (TacPack, fist styles, RPG sets) land their measured contact on the entry's windup.
  - TacPack contacts were re-measured with this rule. `Slash1` went from 0.392 to 0.683: the old frame was the fastest one, not the farthest. That is why Vader's Saber3 and Kratos' Axe3 landed late.
- **The heroes' own clips** are retimed, not edited. A piecewise-linear time warp moves each clip's own measured contact onto its windup.
  - The contact is measured once per pose at two sampling rates. If the rates disagree (two near-equal peaks), the clip plays as authored.
- **Result over every hero's M1 chain** (544 poses: 520 strikes, 24 gun or beam M1s left alone):
  - 505 strikes land within 35 ms of the windup. Before, with `Timing324` off, 95 were off by more than 35 ms, 77 of them late.
  - The coordinator's late list now lands on the windup:
    - Goku M4 0.278 / 0.28; Saitama M4 0.367 / 0.36.
    - Batman Punch4 0.251 / 0.25; Superman Punch3 0.253 / 0.25.
    - Vader Saber3 0.163 / 0.16; Kratos Axe3 0.242 / 0.24.
    - Wolverine Punch1 0.181 / 0.17 and Punch3 0.241 / 0.24.
    - Thor M1 0.262 / 0.27, M2 0.297 / 0.29, M3 0.321 / 0.32.
  - 12 poses have no clear contact and play as authored: Aizen M4, Bowser M3, Chainsaw Man M4, Daredevil M1, Grievous M3, Godzilla M3, Kunigami M4, Mario M1, Tatsumaki M1 / M3, Vegeta M1, Zeus Punch1.
  - 3 still read off by the composite measurement: John Wick M3, Tatsumaki M2, Terminator M4. Each has two near-equal reach peaks. The full table is `su323anim/work/contacts324_report.txt`.
- **Finishers:** dedicated 4th swings were built from the new packs. `Clip_<pose> = true` is set on `CombatTiming324`. Each contact lands on its windup:

| Pose | Clip |
|---|---|
| `SupermanPunch4` | style 1 overhand, ground only |
| `Saber4` | Katana 5 with the saber grip |
| `KratosAxe4` | Greatsword 5 with the axe grip |
| `Punch4`, Spider-Man | style 5 roundhouse |
| `Punch4`, Gojo | style 2 cross |
| `Punch4`, any other basic hero | style 3 cross |

### Backups and tests

- **Backups** (`ServerStorage.UltimateBackups`):
  - `LocomotionMotion178_pre324c`, `Anim323_pre324c`.
  - The new modules `FistPack324`, `RpgPack324a` and `RpgPack324b` can simply be deleted.
  - Disk copies are in `su323anim/backups/pre324c`. The new sources are in `su323anim/out324` (rebuilt by `tools/make324.py`).
- **Tests (Edit mode, fresh clones), all passing:**
  - 323g directional;
  - 323h/i Anim323;
  - 6e owner moves;
  - 324c (37 fist-style and 15 RPG heroes switch cleanly; the contract over 80 strikes, worst miss 0.025 s).
- **Side note:** the installer tests cloned `GameClock150`. Each clone left a Heartbeat loop that errors once a second ("GameClock150:26 attempt to index nil") until Studio restarts. The tests now use a stub clock. The loops already running go away when Studio restarts.

### 324g: twitchy side runs

> Owner: "fix the side view running animations. , theyre really twitchy."

- **Cause:** the side run and sprint clips that pass 4 built (`LocoPack322` `Run_L/R`, `Sprint_L/R`) had a jagged hip height.
  - Their hip height was "lowest sole on the floor" plus the forward run's flight lift.
  - With rigid R6 legs, the lowest sole corner jumps between feet and corners. The forward clip's lift has kinks at a different phase, so the two never cancel.
  - Result: the hips jumped up to 0.31 studs between two frames, several times a stride. The forward run moves at most 0.05.
  - The leg and arm rotations were fine.
  - Velocity noise around ±90° flips the blend partner (forward vs back run) about 12 times a second, but that barely moves the pose (+0.3 °/frame). Camera turning added nothing of its own.
- **Fix:**
  - **Smooth hip loop:** the side clips' hip height is now a smooth loop: its first three harmonics, lifted back wherever a sole would sink more than 0.06 studs (`tools/dirbuild.py` `smooth_hips`).
  - **Narrower side steps:** the side run steps are narrower (leg scale 1.55 → 1.2). The widest steps dropped the hips 0.77 studs a stride.
  - **Hip rate limit:** in directional mode the hips may move at most 5.4 studs/s (`LocomotionMotion178`). Switching blends (A↔D, W+A→A) can no longer step them. Every steady gait moves slower than the limit, so steady running is unchanged; forward travel still matches the old run exactly.
- **Measured in Studio** (Batman, max hip step per frame, before → after):

| Case | Run | Sprint |
|---|---|---|
| D held | 0.314 → 0.080 | 0.187 → 0.064 |
| D with 4° velocity noise | 0.315 → 0.088 | 0.189 → 0.090 |
| D with the camera turning | 0.313 → 0.090 | 0.185 → 0.090 |
| A↔D every 0.6 s | 0.316 → 0.095 | 0.247 → 0.090 |
| W+A → A | 0.316 → 0.091 | 0.190 → 0.090 |

  - Walk was already smooth (0.04).
  - Forward run (0.048) and the backpedal clips are unchanged.
- **Backups:** `LocoPack322_pre324g`, `LocomotionMotion178_pre324g`.
- **Tests:** the directional test (including the reversal fix) and the other three test groups pass.

### 324h: Battle Beast's mace and Harley's mallet

> Owner: "battle beast still holds it wrong, make the idle pose normal and not carrying on one side"; "same with harley, fix the idle holding anim".

- **Shared cause:** both had the RPG Greatsword set (324c). Every Greatsword pose assumes a two-handed sword raised over the shoulder.
  - Their own weapons are fixed to the right fist at their own angle:
    - Battle Beast's welded mace (`Wardrobe134B`) sits forward-up 30° out of the fist.
    - Harley's mallet (`Wardrobe157`) runs straight on along the forearm.
  - The pack has no prop channel that could re-seat them.
- **Measured** with each weapon's real line through the poses:
  - **Greatsword idle:** Battle Beast's mace behind his back every frame (screenshot 2); Harley's mallet head up beside her head.
  - **Guards:** the Greatsword guard puts the mace 11 samples into his left arm. The TacPack crossed-arm Blocking Idle runs it through his head (screenshot 1).
  - **Greatsword M1s:** they clip both heroes' left arms and swing Harley's mallet behind her.
  - **TacPack Stylized Idle 1:** slings both weapons behind.
  - **Battle Beast extras:** his old TacPack M1 chain and draws clip; his run sends the mace through his torso and head in a third of the frames.
- **Fix, once for the set:**
  - The Greatsword set is dropped; they were its only heroes. Its data stays for Kratos' 4th swing.
  - Both keep their own M1s (timed by `CombatTiming324`), their abilities and the charge dash; all measured clear.
  - **Ready idles, measured clear of the body:**
    - Battle Beast: Melee Idle 2 out of fights (the mace upright in front), Stylized Idle 2 in them, his own guard and no sword draw.
    - Harley: Melee Idle 1 in and out of fights (the mallet low in front), and the TacPack guard (clear).
  - **Running:** Battle Beast's weapon arm swings 60 % as far (`A.CARRY324`), which clears the mace from his head and torso at run, sprint and strafe.
- **Leftover:** Harley's own Q pose (`HQN135Spring`) touches her right leg with the mallet; it is her authored clip and was not changed.
- **Backup:** `Anim323_pre324h`.

### 324l: front-flip dash (kill switch `GroundDash` on `Anim323`)

> Owner: "some of the characters do a frontflip dash, dont have that as the dash, some characters can keep it but some dont need that".

- **Source:** pass 1 layered the Movement System's `FrontDash` (`MovePack323 DashF`, a 346° forward roll) on every plain forward Q dash (`Dash191F`).
  - No other dash source flips. Measured torso turn through the dash: back 10°, sides 18°, the heroes' own forward clip 32°.
- **Who got it:** the 33 plain-dash heroes on the ground that are not heavies or Vader / Doc Ock / Doom.
  - Spider-Man, Nightwing, Sonic, Luffy and Deadpool never use the plain dash: their Q is a swing, speed move or their own move.
- **New forward dash:**
  - The kept heroes still roll.
  - Everyone else plays their own grounded forward dash (`DashClips191`): a 32° lean-in burst, the forward dash the game had before pass 1.
  - Heavies shoulder-charge (TacPack Bash Open Door).
  - Side dashes keep the Movement System side lunges; the back dash is unchanged.
  - Checked and not used:
    - the RPG pack's `WDash` ends lying flat forward;
    - its `SDash` hops and twists;
    - its side dashes duplicate the side lunges already in.
- **Animation only:** `DashMotion310` motion, timing, distance, i-frames, `CombatTiming324` and `SpiderCombat` are untouched.

| Hero(es) | Forward dash | Why |
|---|---|---|
| Black Panther, Kakashi, Obito, Darth Maul | keep the roll | acrobats and ninja; Maul's Sith acrobatics |
| Bane, Battle Beast, Bowser, Optimus Prime | shoulder charge (as before) | heavies |
| Kratos | shoulder charge (new) | a heavy warrior; a roll does not read as Kratos |
| Arman Tsarukyan, Johnny Lawrence | grounded burst | grounded fighters (MMA, karate) |
| Cristiano Ronaldo, Isagi, Oliver Aiku, LeBron James, Michael Jordan | grounded burst | athletes sprint, they don't roll |
| John Wick, Deathstroke, Dexter Morgan, Green Arrow, Cyclops, Napoleon Bonaparte | grounded burst | trained fighters and soldiers |
| Gojo, Sukuna, Zeus, Gaara (on the ground), Sebastian (on the ground) | grounded burst | composed or godly; they don't tumble |
| Predator, Chainsaw Man | grounded burst | a low hunter's lunge reads better than a roll |
| Ash Ketchum, Ben 10, SpongeBob, Gordon Ramsay, Light Yagami, Michael Jackson, Trump, Walter White | grounded burst | non-fighters and everyday characters |
| Vader, Doc Ock, Doom | their own dash (unchanged) | their own rules |
| Hover fliers | no dash pose (unchanged) | they keep their flight pose |

- **Backup:** `Anim323_pre324l`.

### 324q: the run-to-idle stop (kill switch `SoftStop` on `LocomotionMotion178`)

> Owner: "Can you make the transition to running to idle not as fast, its almost isntant and looks weird".

- **Cause, measured on the whole motion stack** (Locomotion, `Anim323.Frame`, the motor smoothing) with a stop from 2 s of running:
  - A pack hero's stride was gone in 133 ms. The stride weight eased at rate 20, and the gait weights snapped to the walk at the same rate.
  - The first stop frame stepped a joint up to 60° and the hips 0.36 studs, because the exact pack runs play unsmoothed.
  - The planted foot slid 0.45 (walk) to 0.7 (sprint) studs. Weapon-idle heroes slid 1.3 studs more as their stance faded in.
  - Speed-only layers switched in the stop frame:
    - gun carries: a 50-74° arm pop;
    - Deathstroke's sniper;
    - Spider-Man's and Gojo's own idles: 99° and 61°.
- **Now a stop settles** (movement speed and stopping are unchanged; only the pose):
  - **Length:** 0.22 s from a walk, 0.34 s from a run, 0.45 s from a sprint, on a smoothstep so the first frames barely move.
  - **Stride:** the gait mix the stop began in holds and the stride stops where it is. The root has already stopped, so a still-cycling stride would drag the planted foot.
  - **Feet:** the free foot steps in first, then the planted foot.
    - Each moves in the root's space, where the floor is, and stays above the floor in a small arc until it arrives.
    - The planted foot stays pinned until its turn. In a sprint's mid-air moment it only settles straight down.
  - **Torso:** the lean comes back past upright and settles, pivoting at the hips: 20 % of the run's lean, at most 4°.
  - **Arms** ease out of the run swing with the stride.
  - **Stances:** the feet land in the stance shown afterwards:
    - the idle;
    - Spider-Man's or Gojo's own idle;
    - the weapon stance `Anim323` lays over it (`A.IdleGoal`: the combat stance within 4 s of a fight, else the Melee / RPG weapon idle).
    - While the feet step, that layer leaves the root and legs to the stop, then holds them at full weight.
  - **Gun carries** and the sniper carry settle with the legs. The sniper stays raised out of the run and lowers on its own ease.
  - **Fidgets:** the rifle inspection and reloads wait until the stop has settled.
  - **Starting again** cancels the stop at once (a 0.12 s hand-back of the legs), so starts stay as quick as before.
- **Excluded:** Vader keeps his own stop; hover fliers never take this branch.
- **Numbers** (Batman, `SoftStop` off then on; "settled" = within 2° of standing):

| Stop from | stride gone | settled | worst joint step / frame | hips / frame | planted-foot slide |
|---|---|---|---|---|---|
| walk 16 | 133 -> 183 ms | 167 -> 233 ms | 5.7 -> 5.7° | 0.027 -> 0.016 | 0.45 -> 0.12 studs |
| run 26 | 133 -> 283 ms | 150 -> 367 ms | 59.8 -> 13.1° | 0.361 -> 0.068 | 0.58 -> 0.02 studs |
| sprint 40 | 133 -> 383 ms | 167 -> 467 ms | 28.8 -> 6.4° | 0.331 -> 0.048 | 0.69 -> 0.04 studs |

  - Every walking hero in the roster sweep, run stop: about 13-14° worst step and 0.02-0.08 studs of slide (was 30-74° and 0.4-1.4).
  - Weapon idles: Sung Jinwoo / Joker / Dexter 1.34 -> 0.03-0.08; George Washington / Napoleon 1.36 -> 0.03; Deadpool / Leonardo / Nightwing 0.88 -> 0.03.
  - Gun heroes' first stop frame: 50-74° -> 13-22°. Spider-Man 99 -> 11°, Gojo 61 -> 13°.
  - The start from standing still reaches the stride in 100 ms (unchanged).
- **Changed live:**
  - `LocomotionMotion178` (`tools/patch323g.py`, the 324q block; also staged in Pending323);
  - `Anim323` (`tools/patch324q_anim.py`, chained in `make324.py`);
  - `SpiderMotion316` and `GojoMotion315` (`tools/patch324q_motion.py`: their idle comes in on the stop's curve).
- **Tuning knob:** `LocomotionMotion178.STOP324` holds the seconds per gait, the lean tail, the overshoot share and the step lift.
- **Kill switch:** `SoftStop=false` on `LocomotionMotion178` gives the old quick ease, and every 324q layer above goes back to its old behaviour.
  - The one exception is the sniper's run-to-ready blend, which stays smooth (that was a pop even when slowing down).
- **Also fixed:** a 324h bug.
  - `A.ArmsBack` read `CARRY_REST` before it was defined, so Battle Beast's run and sprint threw "attempt to index nil with 'Lerp'" every frame.
  - His pose froze and the characters after him missed that frame.
  - It is now `A.CARRY_REST`.
- **Leftovers (not changed):**
  - The rifle inspection's own footwork still slides its feet when it starts (0.27 studs, about 9 s after a fight).
  - Sebastian's own arms still step 24° in the stop frame (his clip).
- **Backups:** `LocomotionMotion178_pre324q`, `Anim323_pre324q` (taken before the CARRY fix), `SpiderMotion316_pre324q`, `GojoMotion315_pre324q`.
- **Tests:**
  - New test 50 (`tests324/50_stop324.lua`) covers nine walking heroes at three speeds, a strafe, a slow-down, Vader, Superman, the kill switch and restarts.
    - It checks the joint step per frame, the hips, the planted-foot slide on the floor and the settle length.
  - Tests 10, 20, 30, 40 and 50 pass.
  - Test 40 now skips heroes whose M1 clips a later layer owns: Invincible's 324p kit in `HeroMotion324J`, which is not this pass.
- **Play-test:**
  - **Batman.** Run, let go of W; then sprint and let go. Expect: one small step with each foot over about a third / half a second, the torso rocking back past upright once, no foot skating.
  - **Walk stop.** Walk, then stop. Expect: a shorter little settle.
  - **Restart.** Tap W again during the settle. Expect: the run picks up at once.
  - **Strafe.** Strafe-run (D) with the camera locked, then stop.
  - **Weapon stances.** As Sung Jinwoo, Joker and Deadpool, stop and stand. Expect: the feet step into the weapon stance and do not slide into it afterwards.
  - **Battle Beast and Harley.** Stop and stand. Also: Battle Beast's run no longer errors in the Output.
  - **Guns.** As Punisher, John Wick and Terminator, stop. Expect: the gun comes down from the run carry instead of snapping.
  - **Sniper.** As Deathstroke with the sniper, stop. Expect: the rifle lowers on its own ease.
  - **Spider-Man and Gojo.** Stop. Expect: their own idles ease in.
  - **Unchanged.** Vader and a hover flier (Superman) keep their stops.
  - **Kill switch.** Flip `SoftStop` off on `LocomotionMotion178`. Expect: the old quick stop on the next stop.

### 324s: Battle Beast's own idle and the mace grip

> Owner: "still, i dont like this idle animation just have it be the older idle one for battlebeast, and the holding position is completely wrong, the tool goes in his body."

- **Root cause 1, the grip.** `Pack135F` re-seats the costume mace in a Motor6D (`MaceGrip135F`, pose key `Weapon`) and took the longest box axis as the shaft.
  - The mesh's shaft actually runs diagonally (Wardrobe134B 311 fit).
  - So the grip sat 0.8 studs off the haft and the haft ran 33° off the arm line: no hand on it.
  - Fix: the motor now keeps the Wardrobe fit's grip in the fist, with the shaft on -Z, which is `Motion135F`'s W convention.
  - Switch: `MaceGrip324s=false` on the mace part. Backup: `Pack135F_pre324s`. It applies on the next equip.
- **Root cause 2, the pack stances.** Stylized Idle 2 in fights and Melee Idle 2 out of them moved his arms but never the Weapon joint, so the mace stayed at the idle's angle with his arms folded.
  - Fix: Battle Beast is out of `A.Stance`, `A.STANCE2` and `A.MeleeIdle`, so he stands in his own idle in and out of fights.
- **Never inside the body.** `Anim323.A.Frame` now checks his mace every frame against his torso, head, arms (the right arm above the hand) and legs.
  - If it is inside, the mace turns about the grip by the smallest clearing tilt, eased.
  - If even the fist is against him, the arm is eased out up to 24°.
  - Calibration: `A.MACE324`. Kill switch: `MaceClear` on `Anim323`.
- **Measured** (frames with any mace sample inside his body):

| | Before | After |
|---|---|---|
| idle, out of fight and in it | 480 / 480 | 0 |
| walk / backpedal | 120 / 120 | 0 |
| run, sprint, strafe, both soft stops (324q) | 0 / 120 | 0 |
| M1 1-4 | 9-24 per hit | 0 |
| abilities (Roar, Pounce, Bloodlust, Skull, Worthy) | 39-91 per ability | 0 |
| guard | 180 / 180 | 0 |

- The "before" column uses the corrected grip geometry. With the old seat, the mace was not in his hand at all.
- **Edit stills (front, side):** the mace is in his right fist, pointing forward-up and clear of his body.
- **Backups:** `Anim323_pre324s`, `Pack135F_pre324s`. The 324q stop and the 324q CARRY fix are kept. Tests 20, 40 and 50 pass.

### 324w: one fixed mace grip, and the 324h mace set back

> Owner: "Make it so that the grip of battlebeastas weapon doesnt change when eh starts sprinting. Add the new animations for his mace back."

- **One grip.** The mace no longer turns in his fist in any state.
  - Its angle in the fist was set by `Motion135F`'s own carry (from the 75° shoulder rest to the -136° run trail as he sprinted), by its moves, and by the 324s tilt solver.
  - The Weapon joint is now always `A.MACE324.hold`: the costume's own fit, shaft forward-up 30° out of the fist.
- **Clipping is fixed with the arm only.** If the held mace would pass through him, his right arm turns about the shoulder by the smallest clearing angle, eased. This replaces the 324s weapon tilt. Kill switch: `MaceClear`.
- **Restored (324h set):**
  - Melee Idle 2 out of fights: the mace upright in front, in both fists;
  - Stylized Idle 2 in fights;
  - his own guard, M1s and abilities as before.
  - Melee Idle 2 is a proper mace idle, so it replaces the 324s "older idle".
- **Measured:**
  - Every state (idle out of fight and in it, walk, run, sprint, strafe, backpedal, idle then sprint, both soft stops, M1 1-4, five abilities, guard): 0 frames inside his body.
  - Grip change in every locomotion state: 0°.
  - Arm correction: up to 20° in Melee Idle 2 and up to 32° going from that idle into a sprint; 0° elsewhere.
- **Edit stills:** front and side of Melee Idle 2, the mace upright in his fists, clear of his body.
- **Backup:** `Anim323_pre324w`. Tests 20, 40 and 50 pass.

### 324ab: friends stop animating after a while

> Owner: "for some reason after playing for a bit i dont see my friends animations".

- **Cause** (`CityDirectionalAnimation`, StreamingEnabled is on):
  - When a friend's character streams out (they move or teleport away), its model or root leaves the DataModel and the loop drops its entry (`cleanup`).
  - Streaming the same model back in fires no `CharacterAdded`, so it was never registered again.
  - Its default `Animate` script had been disabled at registration, so the friend stood stiff until they respawned.
  - Two more weak points:
    - `register()` gave up for good if the root had not streamed in within 10 s;
    - the loop had no pcall, so one character's error ended that frame for every character after it.
- **Reproduced in Edit:** the real script runs against mocked players, real R6 rigs and its `PreSimulation` driven by hand. Animated frames out of 40 per window, before -> after:

| Scenario | A (you) | B (friend) | C (friend) |
|---|---|---|---|
| baseline | 40 -> 40 | 40 -> 40 | 40 -> 40 |
| B streams out and back | 40 -> 40 | 0 -> 40 | 40 -> 40 |
| C's root streams out and back | 40 -> 40 | 0 -> 40 | 0 -> 40 |
| C's motion errors every frame | 40 -> 40 | 0 -> 40 | 0 (error) -> 40 (error, isolated) |

- **Fix:**
  - Each character runs in its own pcall; warnings are throttled to once per 10 s per message.
  - Every 0.5 s a self-heal pass registers any present character with a root and no entry.
  - It also re-registers one whose root or humanoid changed, or that has not been animated for over 1 s.
  - `register()` runs once at a time per character.
- **Backup:** `CityDirectionalAnimation_pre324ab` (disabled copy in `UltimateBackups`). Tool: `tools/patch324ab_cda.py`.
- **Play-test (two players):**
  - Join with a friend and stand together; both animate.
  - The friend runs or teleports far enough to stream out (beyond the streaming radius) and comes back. Expect: they animate again within half a second.
  - Repeat after a respawn and a hero swap.
  - Watch the Output for "CityDirectionalAnimation ..." warnings. Each one names a character whose motion errors, and the others keep animating.

### Play-test checklist (324c)

- **Reversal.** As Sung Jinwoo, run forward then hold S, and diagonal to the opposite diagonal; then the same with Sonic sprinting. Expect: the arms stay swept back with no flick.
- **Fist styles.** Throw M1 chains as Saitama (boxer), Garou (martial artist), Bane (heavy), Luffy (kicks), Venom (feral) and Invincible on the ground. Expect: each hand lands as the hit registers.
- **RPG sets.** Throw M1 chains as Sasuke (Katana), Deadpool (Dual Sword), Dexter (Dagger), Napoleon (Rapier), Harley (Greatsword), Aquaman (Spear) and Thanos (Gauntlet). Expect: the blade or fist is fully out at the hit.
- **Guards and idles.** Block as Sasuke and Joker; then stand idle for a few seconds out of a fight. Expect: the set's guard and its weapon idle.
- **Timing.** Hit a bot with Goku, Batman, Vader, Kratos, Wolverine and Thor. Expect: no damage number before the fist or blade reaches the bot.
- **Finishers.** The 4th swing as Superman (on the ground), Vader, Kratos, Spider-Man and Gojo. Expect: a distinct finishing strike, not pose 1 again.
- **Kill switches.** Flip `FistStyles`, `RpgCombat` and `Timing324` off on `Anim323`, one at a time. Expect: the old strikes, or the authored clip timing, at once.

## What was kept

- The BZ1 walk and runs (LocoPack322), Darth Vader's locomotion and every flier / hover animation.
- Every signature M1: SpiderMan, Batman, Superman, Green Lantern, Flash, Hulk, Thor, Wolverine, Sukuna, Wonder Woman, Vader, Goku, Naruto, Captain America and Kratos.
- All abilities, ultimates and cinematics.
- The 310 idle.
- The owner-approved ragdoll for Physical KOs.
- The Q back dash (`Dash191B`).
- Unarmed heroes' M1s and guards, because the combat pack has no punches, kicks, parries or dodges.

## Not mapped (and why)

- **Hit pack:** nothing left out.
- **Movement pack:**
  - **BackDash** is a 1.3 s back-flip. In the 0.38 s Q-dash it would spin about 90° per frame.
  - **Jump** starts with a crouch wind-up, but the game jumps instantly.
  - **Walk, Run1/2 and Idle1-3:** the current walk, runs and idle are kept, and neither run has the arms-back style.
  - **The rest** (double jumps, leap, boost, slide, vault, climb, wall runs, wall jumps, sit, crouch, crawl, zipline, swing) have no matching action in the game.
- **Tactical pack:**
  - **Gun, reload, grenade, bomb, mask, healing, door, loot and carry clips:** gun heroes have their own aim layers, and the rest has no game action.
  - **Melee Equip 1/2, Knife Equip, Blocking Start, Melee Idle 1/2, Stylized Melee Idle 2 and Hurt Idle:** the game has no equip or low-health state, and the guard raise is already a blend.
- **Full list:** `su323anim/inventory.md` covers all 145 clips.

## Kill switches

Attributes on `ReplicatedStorage.SpiderCombat.Anim323`. They take effect on the next frame.

| Attribute | false turns off |
|---|---|
| `Enabled` | everything from 323 |
| `Hits` | all hit / stun / knockdown / guard-break / KO-hold reactions |
| `Combat` | the six heroes' pack M1s, pack guard, block impact and stance |
| `Moves` | pack dashes, shoulder charge, air-dash Boost, jump / Leap, wall Climb / WallJumpOff, crouch / slide, fall / landing |
| `ArmsBack` | Sung Jinwoo's and Sonic's sprint arms |
| `HurtIdle` | the low-health idle |
| `Fists` | the fist M1s of the unarmed family-generator heroes |
| `Tactical` | gun shot kicks, post-burst racks, gun / mask equips at round start, the weapon heroes' Melee Idle |
| `LocoPack322` attribute `Run2` | the Run2 sprint-key run (false = BZ1 Stylized Run 1) |
| `LocoPack322` attribute `Directional` (323g) | the 8-way directional runs (the old backpedal / strafe overlays return) |
| `SigFists` (323h) | the pack punches inside the signature sets |
| `Blades` (323h) | the blade heroes' pack slashes, stance / guard / draw, the Vader and Kratos grips |
| `FlierGround` (323h) | Gaara's and Sebastian's ground moves while not flying |
| `GunHold` (323i) | gun holds, carries, reloads, fidgets, prop motion, kick variants |
| `Throws` (323i) | grenade throws, the held grenade, the detonator, the hat |
| `Sniper` (323i) | Deathstroke's two-handed sniper hold |
| `Cues135H` attribute `MaulSpinArcs323` (323i) | the red arcs on Maul's dashing spin (false by default, per SaberTrailPolicy133) |
| `DashMotion310` attribute `OwnerMoves323` (323i 6e) | the owner-flown Doom / Ock Q moves (the server flies them again, as in 6a) |
| `FistStyles` (324c) | the fist styles for the unarmed heroes and the fist finishers (the TacPack fists return) |
| `RpgCombat` (324c) | the RPG weapon sets, their guards and idles, Vader's and Kratos' 4th-swing finishers |
| `Timing324` (324c) | the timing contract: pack strikes go back to MeleeStyle's contact, the heroes' own clips play as authored |
| `GroundDash` (324l) | the grounded forward dashes: everyone rolls again |
| `LocomotionMotion178` attribute `SoftStop` (324q) | the settling run-to-idle stop (the old quick ease, the weapon stances fade in as before) |

## How to revert completely

Passes 4 to 6 (once applied): restore the `<Name>_pre323g` / `_pre323h` / `_pre323i` backups that `apply_animation.lua` makes in
`ServerStorage.UltimateBackups` and delete `SpiderCombat.GunPack323b` and `SpiderCombat.ThrowPack323`; the README in
`Pending323/animation` lists every one, and its `base/` folder holds the same sources.

To undo only the owner-flown Doom / Ock moves (6e), set `OwnerMoves323 = false` on `SpiderCombat.DashMotion310`. To remove the
code too, restore `DashMotion310_pre323i` and `Pack135J_pre323i`. `NewHeroes084`, `SpiderCombat` and `SpiderClient` then fall
back to their server paths by themselves: they check for `ServeMove` before calling it. Their own `_pre323i` backups would
also remove 6a / 6b / 6c.

To undo only the second pass, restore `Anim323_pre323b`, `MovePack323_pre323b` and `TacPack323_pre323b` from `ServerStorage.UltimateBackups`.

To undo only the 323d2 rifle-kick / rack fix, restore `Anim323_pre323d2` and `GunPack323_pre323d2`.

To undo only the third pass:
- Restore `Anim323_pre323c`, `TacPack323_pre323c` and `LocoPack322_pre323c`.
- Delete `GunPack323`.

1. Set `Anim323.Enabled` to false (instant), or restore the three scripts from `ServerStorage.UltimateBackups`:
   - `RosterMotion_pre323a`
   - `LocomotionMotion178_pre323a`
   - `CityDirectionalAnimation_pre323a` (cloned with Enabled = false)
2. Then delete `Anim323`, `HitPack323`, `TacPack323` and `MovePack323` from `SpiderCombat`.

Disk copies (before and after) are in `%LOCALAPPDATA%\Temp\su323anim\backups`.

## Verification (Edit mode, no Play)

**Bake vs Roblox's own playback**
- Method: each sequence was rebuilt from the extracted keyframes in Studio (nil-parented, never saved or uploaded), registered with KeyframeSequenceProvider, played through an Animator and sampled at 120 Hz.
- Roblox does not slerp straight across long or sparse key gaps (up to 16° off on `Downed`), so the bake follows the engine.
- Result: max 0.021° and 0.0005 studs. Every keyed authored pose is within 0.023°.

**Luau decoder in Studio vs the engine**
- 25,272 joint samples, max 0.044° (float32 measurement floor).

**Fresh-clone checks**
- **Install chain:** RosterMotion requires fresh, Anim323 installs, and the self-test passes.
- **Contact frames:** at each hero's server contact second the striking arm points forward.
- **Kill switches:** flipping `Combat` and `ArmsBack` reverts the poses.

**Frame-by-frame simulation**
- Sequence: light hit, slam, stun, both knockdowns, guard break, block impact, stance, long fall, hard landing.
- Joint speed: no pops beyond the clips' own speed.
- Fixes made from it: a lying-to-kneel cross-fade was added, and the guard-break and block-impact fade-ins were slowed to 0.08-0.1 s.

**Stills** (offline renders of the exact in-game composite poses): `su323anim/work/stills/review_*.png`.

## Play-test checklist

**1. Hits**
- **Light hits.** M1 a bot as Batman from its front-right and front-left.
  - Expect: the light flinch, mirrored by side.
- **Slam finisher.** Land the 5th hit.
  - Expect: the heavy recoil.
- **Heavy hits.** Hit with abilities of 26+ damage.
  - Expect: the heavy recoil, or `Middle Hit` when dead-centre.
- **From behind.**
  - Expect: the forward lurch.

**2. Stuns**
- **Parry.** Have a bot parry you.
  - Expect: you recoil heavy, then the dazed loop for 0.55 s.
- **Ability stun.** Use a longer ability stun.
  - Expect: the dazed loop, with no static pose popping in.

**3. Knockdowns**
- **On the ground.** Knock down a grounded bot.
  - Expect: it crumples to a knee and is standing by the end of the get-up.
- **Launched.** Use a launching knockdown.
  - Expect: it lies on its back, then gets up.
  - Check that it never stands up while still locked.

**4. Guard**
- **Guard break.** Use an ability that breaks a block.
  - Expect: the guard is knocked open.
- **Block.** Block an M1 as Joker.
  - Expect: the blade guard, and the recoil on impact.

**5. KOs**
- **Shock / Disintegrate.** KO a bot with Thor or Superman heat vision.
  - Expect: it drops to its knees during the shock or ash hold.
- **Physical.** KO with an M1.
  - Expect: the ragdoll, unchanged.

**6. Combat pack M1s**
- **Heroes.** Run the full M1 chain as Joker, George Washington, Dexter, Sung Jinwoo, Battle Beast and Harley.
  - Watch: the slash lands exactly when damage numbers appear.
  - Watch: hit 3 of Joker / George Washington / Dexter is still the kick.
  - Watch: Dexter's hit 1 and Sung Jinwoo's hit 2 swing with the left hand.
- **Stance.** Stand still after fighting.
  - Expect: the weapon stance, which relaxes after about 4 s.

**7. Runs**
- **Sung Jinwoo.** Sprint as him.
  - Expect: the arms swept back.
- **Sonic.** Run at boost speed.
  - Expect: the arms swept back.
- **Naruto.** Check his run.
  - Expect: unchanged.
- **Batman / Vader / Superman.**
  - Expect: unchanged.

**8. Movement**
- **Q-dash.** Q forward, left and right as Joker.
  - Expect: a roll forward, lunges to the side.
  - Q back keeps the old hop.
  - Superman's dash stays a flight pose.
- **Fall and landing.** Fall from a rooftop.
  - Expect: the arms-out fall loop, then the landing crouch if you land without running.

**9. Second pass (323b)**
- **Jump.** As Batman, jump from standing.
  - Expect: the arms-out pack jump from the first frame, with no crouch delay.
- **Leap.** Sprint and jump as Batman.
  - Expect: the long-jump Leap.
- **Shoulder charge.** As Bane or Battle Beast, Q forward.
  - Expect: a shoulder charge, not the roll.
- **Air dash.** As Joker, jump and Q in the air.
  - Expect: the twisting air Boost.
- **Vader dash.** As Darth Vader, Q forward.
  - Expect: his old dash.
- **Low-health idle.** As Batman, drop below 25 % health and stand still.
  - Expect: the hunched Hurt Idle.
  - Superman hovering keeps his hover.
- **Guard raise.** As George Washington, press block.
  - Expect: the Blocking Start raise, then the blade guard.
- **Stances.** As Joker, fight twice with a pause in between.
  - Expect: the stance alternates between the two weapon stances.
- **Weapon draw.** As Dexter, leave the lobby into a round.
  - Expect: the knife draw.
  - Joker / Harley / Battle Beast draw over the shoulder or from the hip.
- **Wall climb.** As Spider-Man (Arachnid Mode X), climb a wall.
  - Expect: the pack Climb, with hands reaching up.
  - Jump off the wall: the back-flip WallJumpOff.
- **Unchanged.** Spider-Man's double jump stays his WebJump. Sonic keeps his spin jump.

**10. Third pass (323c)**
- **Run2.** Sprint as Batman.
  - Expect: the deep forward lean with pumping arms, at a quicker cadence than before.
  - Walk: unchanged.
  - Boost to 36+ (Flash): BZ1 Stylized Run 2.
  - Darth Vader: his old run.
  - Naruto: arms back on the new legs.
  - Sung Jinwoo: arms swept back, not raised.
  - Flip `LocoPack322.Run2` to false: the old run returns at once.
- **Fist M1s.** Run the full M1 chain as each of these. In every case the hit lands as the damage number appears.
  - **Doomsday:** hook, backhand, uppercut, shoulder barge.
  - **Garou:** jab, backhand, uppercut, lunge.
  - **Ant-Man:** jab, hook, a kick (kept), barge.
  - **Iron Man:** jab and hook arms over his own flying-strike body.
  - **Spider-Man and Batman:** unchanged.
- **Gun shots.** Hold M1 as Punisher for at least 0.7 s (guns fire on a 0.6 s grid, so that is 2 shots), release and stand still.
  - Expect: a clear rifle kick on every shot, then the bolt rack about 0.5 s after release, lasting 1.3 s.
  - The rack plays at most once every 6 s.
  - Red Hood: pistol kicks, then a slide rack.
  - Terminator: shotgun kick, then a pump.
- **Round start.** Enter a round.
  - Red Hood or Deathstroke: the mask goes on.
  - Punisher: the rifle comes up.
  - Terminator: pumps the shotgun.
- **Relaxed idle.** As Joker, stand still outside a fight.
  - Expect: the relaxed Melee Idle arms.
  - Fighting switches to the fight stance; it returns to Melee Idle about 4 s after.
- **Hits.** Hit a bot while it is in the air.
  - Expect: an upper-body reaction, with the legs left as they are.
  - In a real match, every bot reacts to hits.

**11. Other**
- **Duels and ultimates.**
  - Expect: no pack reactions on duel fighters or on cinematic victims.
- **Kill switches.** Flip each attribute in Play.
  - Expect: each turns its part off at once.

Then Ctrl+S, then Publish.

Related: [Movement pack 322](../Development%20Studies/Animation%20and%20rigging/Movement%20pack%20322.md) · [Q dash](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Q%20dash.md) · [Movement and speed tiers](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Movement%20and%20speed%20tiers.md) · [Game overview](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/INDEX.md)
