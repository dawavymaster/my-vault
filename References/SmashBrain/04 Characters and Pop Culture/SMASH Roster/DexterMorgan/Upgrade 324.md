---
title: "Dexter Morgan upgrade 324: Kill Room G, Blender props, non-mesh VFX"
tags: [hero, dexter, upgrade-324, g-ability, vfx, props, animation]
date: 2026-10-24
status: installed in Studio Edit mode 2026-10-24 (not saved); owner Play-test pending
---

# Dexter Morgan upgrade 324 (324k)

> Owner: "Dexter too, i want better cooler G and cooler better models and vfx"

Related: [Dexter Morgan](../Dexter%20Morgan.md) · [Animations 323](../../../02%20R6%20Animation/SMASH%20Production/Animations%20323.md) · [VFX pipeline](../../../03%20VFX/SMASH%20Production/VFX%20pipeline.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) · [Reference-first workflow](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)

## Status

| Stage | State |
|---|---|
| Kit map, G design, balance | done (this note) |
| Blender props, FBX | done: 6 FBX, 15 MeshParts, previews below |
| Animation data (G + whiff) | done offline: generated keys, FK contact sheets, pop screen |
| Effects + server code | done offline: patches parse clean (StyLua), selene adds no errors or new warnings |
| Studio install, Edit-mode tests | **done** (Edit, not saved): see section 9 |
| Owner Play-test | not started |

## 1. The kit today (live code map, dump 2026-10-22 21:45)

| Key | Action | Move | Server (Pack135A) | Cue (Cues135A) | Pose (Motion135A) |
|---|---|---|---|---|---|
| Q | Zip | Quiet Step: fade, +25 % speed 3 s, attacking reveals | `DM.Zip` | `DM.quiet` (old: afterimage copy) | `DM135Quiet` |
| X | Arachnid | Sedative Jab: 10, slow ×0.5 for 3 s, sets `Sedated135Until` | `DM.Arachnid` | `DM.sedate` | `DM135Jab` |
| C | Tornado | Precision Cuts: 2 × 12 (18 if sedated), stun 0.3 | `DM.Tornado` | `DM.cut` | `DM135Cuts` |
| V | Pull | Tracking Mark: 8 s mark, ×1.15 from Dexter, seen through walls | `DM.Pull` | `DM.mark` | `DM135Mark` |
| G | Aerial | Dark Passenger: grab 8, 3 squeezes × 4, stab 26 + knockdown | `DM.Aerial` | `DM.grab`, `DM.finish` | `DM135Passenger` |
| M1 | | RPG Dagger set (324c), timed by `CombatTiming324`; hit 3 is a kick | Anim323 / SpiderCombat | `M.M1.DexterMorgan`, `M.Hit.DexterMorgan` | Anim323 |

- Catalog: `Catalog135A` (`K.DexterMorgan`, G cooldown 26 → 35.9 s after CooldownScale214 ×1.38).
- Held props: `Pack133A.Equip` welds part-built `KnifeGrip133`, `KnifeBlade133` (a wedge) and `Syringe133` (a cylinder). Wardrobe133A drops the costume's own syringe accessory.
- Balance: HeroPower323 `DexterMorgan={hp=195,dmg=1.006,ult=.949,card=8}`. G raw 46 (live 41.6). Dexter is the lowest-output hero (14.7), inside the cap.
- Old G problems: a 1.2 s standing choke with three muted squeezes; the "Dark Passenger" was only grey smoke. The finisher used `F.pop` / `fx166.spk` neon parts, which are geometry effects, and Q used an avatar copy.

## 2. The new G: "Dark Passenger: Kill Room"

Card text: *Lunge and snap plastic wrap round the enemy in front of you. Plastic sheets drop around you both, four quick knife cuts land, then a finishing thrust blasts them out through the sheeting.*

The fiction is his ritual, not injury: plastic wrap, the plastic-sheet room and the hanging work lamp, knife flourishes, and the Dark Passenger as black smoke and dull red eyes. There is no blood or gore. The cuts shed pale plastic flecks and steel sparks. Red is used only in his eyes and on the finisher's ground ring.

### Beat sheet (server seconds from the cast; `DexterG324.T`)

| t (s) | Beat | Server | Dexter's pose (DM324Kill) | Victim |
|---|---|---|---|---|
| 0.00–0.12 | **Coil**: the Passenger wakes | cue `DM.krStart` | weight back, turned 35° right, knife low behind, left hand reaching | free |
| 0.10–0.26 | **Lunge** up to 7 studs; stops on bodies or walls | `K.move` | 4-frame snap into a deep lunge | free |
| 0.28 | **Snare**: 6 dmg, 6.5-stud and 55° arc | `K.arc`; miss → `DM324Whiff` (0.55 s) and busy ends early | left hand clamps | `WebBound` struggle clip, held 2.6 studs in front, facing him |
| 0.28–0.50 | **Wrap**: the left arm makes two passes around the victim | `DM.krSnare` | left arm around, then across | cocoon winds on from the waist |
| 0.50–0.58 | **Room drops**: 6 sheets slam down, floor film spreads, lamp flickers on | `DM.krRoom` | stands tall, blade out to the side, eyes on the target | held |
| 0.70 / 0.86 / 1.02 / 1.18 | **Four cuts**, 4 dmg each: backhand, forehand, rising, chop | `K.hit` + `DM.krCut` | each strike 0.12–0.14 s (4 frames at 30 fps), short brake, torso yaw ±30° (from the Dagger pack) | struggle reacts |
| 1.24–1.37 | **Knife twirl** + thrust load | client spin on `DM324_KnifeMotor` | knife arm swings wide; eyes follow the blade, then weight back | held |
| 1.50 | **Finisher thrust**: 24 dmg + knockdown (G-only), knock 30 / lift 9, 1.1 s | `K.hit` + `DM.krFinish` | 4-frame lunge, arm straight | released 0.03 s before; launched through the sheeting |
| 1.50–2.10 | **Recovery**: flicks the blade clean, straightens his collar | | the room collapses and fades | knockdown |

- **Totals:** pose 2.1 s, busy 2.0 s (old: 2.0). The control hold runs from 0.28 to 1.47 (1.19 s; old 1.2 s), so it is no longer than before.
- **Cancels:**
  - Every wait aborts if Dexter is stunned or knocked down, or if the target dies.
  - A deferred `DM.krClear` fades everything that was spawned.
  - The plant and the control are released through `R.Defer`.

### Balance (HeroPower323 unchanged)

| | Old G | New G |
|---|---|---|
| Hits | grab 8, squeeze 4 ×3, stab 26 | snare 6, cut 4 ×4, thrust 24 |
| Raw total | 46 | **46** |
| Live (×0.9 abilities, ×1.006 dmg) | 41.6 | 41.6 |
| Cooldown | 26 (35.9 s) | 26 (35.9 s) |
| Knockdown | the stab | the thrust (G-only rule kept) |

- The kit normalisation in `Pending323/stats/proposal.md` therefore does not move. The ×1.15 Tracking Mark bonus and block rules apply per hit as before.

## 3. Props (Blender 4.4, headless; flat colours, no textures, so nothing but meshes uploads)

Folder: `RobloxGames/Blender/Heroes324/DexterMorgan/`. Script: `src/build_props.py`; `src/DexterMorgan324_props.blend`; `truth.json` (centre + true size in Roblox axes); previews in `preview/`.

| FBX | MeshParts (tris) | Use |
|---|---|---|
| `DM324_Knife.fbx` | `DM324_KnifeBlade` (542; steel, drop point with curved belly, guard, pommel), `DM324_KnifeGrip` (796; finger-grooved rubber) | held knife on a Motor6D |
| `DM324_Syringe.fbx` | `DM324_SyringeBarrel` (192), `DM324_SyringeFluid` (80, teal), `DM324_SyringePlunger` (336), `DM324_SyringeNeedle` (40) | held in the left hand |
| `DM324_Wrap.fbx` | `DM324_WrapFilm` (9,656; helical overlapping film strips over an R6 torso+arms+legs), `DM324_WrapTape` (960; 3 duct-tape bands) | G cocoon |
| `DM324_Sheet.fbx` | `DM324_SheetFilm` (9,536; 7×9 hanging sheet curved to the 6.5-stud ring, drape folds, ragged hem, solidified), `DM324_SheetRail` (752; pipe + 13 clips) | ×6 kill-room walls |
| `DM324_Floor.fbx` | `DM324_FloorFilm` (4,032; 15-stud crinkled floor sheet) | room floor |
| `DM324_Lamp.fbx` | `DM324_LampCord`, `DM324_LampShade`, `DM324_LampBulb`, `DM324_LampCage` | hanging work lamp |

- **Checks:**
  - every object is under 10k tris;
  - shade smooth by angle;
  - Smart UV;
  - normals recalculated;
  - thin sheets solidified, so they render from both sides.
- **Origins:** knife = grip centre; syringe = finger flange; wrap = victim HRP; sheet = top centre (the concave side faces −Z); floor = centre; lamp = top of the cord.
- **Import:** the importer's 180° yaw is undone in code (`DexterG324` attribute `ImportYaw`, default π). The sizes come from `truth.json` at install time.

![Kill room](../Media/Dexter%20324/set_wide.png)
![Wrap](../Media/Dexter%20324/wrap_close.png)
![Knife and syringe](../Media/Dexter%20324/knife_syringe_side.png)

## 4. VFX layers (non-mesh; owner rule 2026-10-17)

| Layer | Carrier | Origin / direction | Phase |
|---|---|---|---|
| Dark Passenger smoke | ParticleEmitter, **VFX_smoke_flip4x4 flipbook** (OneShot), black, LightInfluence 0 | feet (burst), torso + arms (locked wisps) | coil to finisher |
| Eyes | 2 locked glow emitters on Head attachments, dull red | eyes | whole G (replaces the old neon eye parts) |
| Film streams | 3 Beams (VFX_wind_strip, FaceCamera, curved) from the left hand to an orbiting attachment | spiral round the victim, −1.9 → +0.8 studs | 0.28–0.58 |
| Plastic glints | star particles | cocoon | snare |
| Swing arcs | `F.slash` Beam arcs, cold steel + white core, 125° | Dexter's chest plane, tilted per cut | 0.07 s before each contact |
| Knife trail | Trail on the blade's own attachments (base → tip) | blade | each cut, the twirl and the thrust |
| Confirmed hit | flare_x + spark streaks along the cut + sparks; pale plastic flecks | victim chest | only on a server hit |
| Room landing | dust ring, 10 black flipbook puffs on the 6.2-stud ring, FOV +3, vignette | floor ring | 0.58 |
| Lamp | PointLight 2.6 (cap 3), warm, double flicker; pendulum swing | lamp | 0.58 → |
| Finisher | streaks along the thrust; ring facing the thrust; flat red-rim ground ring (VelocityPerpendicular particle); black puff; 24 flecks; shake | victim | 1.50 |
| Room exit | the sheet in the thrust's path blows out (−65° and out 7 studs), the others drop and fade, the lamp dies, the cocoon bursts | room | 1.50–2.0 |

- **Readability:**
  - the sheets are 55 % see-through;
  - the sheet between a viewer's camera and the fight fades to 90 % for that viewer only;
  - nothing white or blinding;
  - all of the room is gone 0.5 s after the finisher.

**Rest of the kit** (switch `KitFX`):
- **Q Quiet Step:** a black flipbook puff, a dark torso Trail and wisps. The avatar copy is gone (owner: no avatar copies on dashes).
- **X Sedative Jab:** a teal glint at the real needle tip and a drowsy swirl, on top of the 166 look.
- **C Precision Cuts:** the knife-blade trail on both cuts.
- **V Tracking Mark:** a thin crimson investigator's string Beam from his hand to the target (0.45 s), then the reticle.
- **M1:** the trail rides the real blade, and the hits are particle-only steel sparks. The old `fx166.spk` neon needles are gone. Hit 3 (the kick) keeps the old look.

## 5. Animation

- **Source:** `Pending324/DexterMorgan/anim/dm324_anim.py`. It generates `Motion135A_DM324.lua` (tracks `DM324Kill` 2.1 s and `DM324Whiff` 0.55 s) and FK contact sheets in Motion135A's exact convention (gq grounding, Euler XYZ, default neck counter-rotation).
- **Victim:** reuses RosterMotion's shared `WebBound` struggle clip.
- **Pop screen (60 fps):**
  - root peaks at 14.5°/frame on the cut 1 snap;
  - the knife arm peaks at 38°/frame on the twirl wind-out;
  - the legs stay under 6°/frame (planted lunge, no foot pops).
  - The neck whip found at 1.317 s (57° in 0.07 s) was fixed by pinning the neck on the thrust load.
- **Strike spacing:** cuts were retimed from 0.06 s to 0.12–0.14 s windup-to-contact after the first sheet showed 2-frame smears.
- **Kept:** M1s (Anim323 / CombatTiming324, untouched), the voice lines and every other pose.

![G keys](../Media/Dexter%20324/G%20pose%20keys.png)

### Reference receipt

| Source | Mode | Observed | Adapted |
|---|---|---|---|
| `su323anim/work/sheets324/Dagger_Animations.png` (in-game RPG Dagger pack, LightAttack1–5, 0.12 s samples) | contact sheet, full view | deep low stance; 45–70° torso yaw into each cut; knife arm near horizontal at contact; lunging thrust (LightAttack4/5 at 0.42 s) | yaw ±30° per cut, horizontal backhand/forehand, deep lunge thrust |
| `RpgPack324a.lua` Dagger1–5 decoded (`anim/decode_dagger.py`): windup, contact and follow poses | numeric | contact at 0.42 of 0.72 s; root z −0.2 to −0.58 on thrusts | thrust root z −0.6; follow keys 0.03–0.08 s after contact |
| `su323anim/work/stills/poses_m1_DexterMorgan.png` | still | Dexter's current M1 silhouettes | the G starts and ends on his own `ready` stance |
| `03 VFX/References/vfx-reference-hunt-20261014/nonmesh_studies/geri_red_slash_sheet.jpg` | 8 sampled frames | one dominant crescent with a bright leading edge, fast dissipating residue | steel crescent + white core, 0.15 s life; red kept off the cuts (no blood read) |
| `.../gabriel_smoke_sheet.jpg` | 8 sampled frames | layered puffs with darker torn edges, ring residue | black flipbook puffs and the room-edge smoke ring |
| [Slash silhouette versus confirmed impact](../../../14%20Studio%20Production/Knowledge/Comparisons/Slash%20silhouette%20versus%20confirmed%20impact.md) | note | swing cue ≠ hit cue | swing arcs are scheduled on the pose; sparks and flecks only on a server hit |

- **Limits:** these are stills and sampled frames, so no continuous playback was reviewed. Normal-speed motion review happens in Studio (Phase 2).

## 6. Code and kill switches

- **New:** `ReplicatedStorage.SpiderCombat.DexterG324`: timings, damage, ranges, card text, Blender truth and `Piece()`.
- **Kill-switch attributes:**

| Attribute | false gives |
|---|---|
| `Enabled` | the 135A Dark Passenger (`passenger135`), on the very next G. The card text changes at the next server start. |
| `KitFX` | the old Q/X/C/V/M1 effects |
| `Props` | the old part knife and syringe, on the next spawn |
| `ImportYaw` | the mesh yaw fix (default π) |

**Patched:** `Pack135A`, `Catalog135A`, `Motion135A`, `Cues135A`, `Pack133A` and `AssetStreaming310` (one line: `DexterMorgan={"Dexter324Assets"}`).
- **Untouched:** Anim323, the packs, LocoPack322, LocomotionMotion178, SpiderCombat, SpiderClient, CombatTiming324 and HeroPower323.

**Install tools:** `Pending324/DexterMorgan/apply324k.py` (anchor-checked patcher; re-run on the live sources) and `install324k.lua` (Edit-mode only):
1. backups `<Name>_pre324k`;
2. props into `ServerStorage.OnDemand310.Dexter324Assets`, with sizes and materials;
3. push each source with a loadstring check and `UpdateSourceAsync`.

## 7. Phase 2 test plan (Edit mode only; Play is the owner's)

1. Re-read the live sources, re-run `apply324k.py`, and diff against the dump-based output.
2. Install. Then, on fresh clones:
   - `DexterG324` timings and the damage sum (46);
   - catalog entry `DM324Kill` with duration 2.1;
   - Motion135A samples `DM324Kill` at every key without NaN.
3. Spawn two dummy R6 rigs in Edit mode and run the client cue functions directly against them (`DM.krStart` → `krFinish`) with a stub F clock.
4. Capture stills at 0.3, 0.58, 0.86, 1.5 and 1.8 s from the caster's, the opponent's and an oblique view.
5. Check:
   - prop yaw (the knife edge, the sheet's concave side facing in);
   - sheet fade;
   - cleanup leaves 0 parts in `workspace.FX135`.
6. Kill switches: Enabled / KitFX / Props false, then the old paths.

## 8. Owner Play-test checklist (after install)

1. Pick Dexter. The knife and syringe are the new meshes, the knife sits in the right hand, the blade points along the arm.
2. **G on a bot, close:** lunge, then plastic wraps round them, the sheets drop (a "whump"), and a warm lamp flickers on. Then four quick cuts with steel sparks and plastic flecks, a knife twirl, and a thrust that throws them out through a sheet. The room is gone half a second later. No red splashes anywhere.
3. **G on nothing:** a short lunge and recover, no room, and you can act again after about 0.5 s.
4. **G while being hit:** if you get stunned mid-G, the room and wrap fade at once.
5. **Damage:** about 41-42 in total on a bot (6 + 4×4 + 24, ×0.9 ×1.006). Knockdown only on the thrust.
6. **Camera:** the sheet between your camera and the fight is nearly clear, and you can see the fight from every side.
7. **Q / X / C / V / M1:** black smoke and a trail on Q (no ghost copy), a teal glint on X, a blade trail on C, a red string on V, blade trails on the M1s.
8. **Kill switch:** select `ReplicatedStorage.SpiderCombat.DexterG324` and untick `Enabled`. The next G is the old choke.
9. Afterwards press Ctrl+S, then Publish.

## 9. Phase 2 results (Studio, Edit mode, 2026-10-24)

**Installed:**
- Backups `ServerStorage.UltimateBackups.{Pack135A, Pack133A, Catalog135A, Motion135A, Cues135A, AssetStreaming310}_pre324k`.
- New `RS.SpiderCombat.DexterG324` with `Enabled`, `KitFX` and `Props` all true.
- 15 MeshParts in `ServerStorage.OnDemand310.Dexter324Assets`. They were moved out of main's Import 3D models, the 100x import sizes reset to `truth.json`, and the materials and colours set. The Workspace import models were removed.
- The live sources equalled the dump, except AssetStreaming310 (it had the Spider-Man 323 entries); the patch merged.

**Tests:**

| Test | Method | Result |
|---|---|---|
| Server G logic | the exact installed Pack135A snippet on stub K/R and a virtual clock | **pass**: hit = 46 dmg on 0.28/0.70/0.86/1.02/1.18/1.50, knockdown only on the thrust, control 0.28-1.47; miss → whiff pose, no room; stunned at 0.9 s → `DM.krClear`; `Enabled=false` → the old G |
| Pose data | Motion135A clone (stub clock) sampled by the real StrikeMotion116 sampler at 60 Hz | no NaN; the worst joint step is 25°/frame (right arm, cut 1 snap). The first run found 47°/frame on the twirl, which was re-keyed (twirl 1.30, load 1.38). The old G's worst is 14°/frame. |
| Client cues | FX135 + Cues135A clones on a temporary stage at (3000,1500,0), two box rigs | every G cue and Q/X/C/V/Hit/M1 cue runs without error; the effects expire and the stage is removed |
| Props | the same harness with the real meshes | the knife sits in the right hand, blade along the arm; the syringe is in the left hand, needle down; the cocoon fits the R6 torso, arms and legs; six sheets make a clean ring (concave sides in); the lamp hangs at the centre; floor film. Stills: caster, oblique, both prop profiles. |

- **Fixes from the stills:** the floor film was too white, so the cue now uses 0.62 transparency (was 0.45).
- **Kept:** the import yaw (the knife profile showed the authored orientation).

**Not verified (Play only):**
- normal-speed motion on the real animator;
- network ownership of the held victim;
- the knife twirl on a real character;
- the per-viewer sheet fade while moving;
- sound mix.

## Rework 324n: the whole kit as gameplay (2026-10-24)

> Owner: "REwork the movesets of Dexter and Rick please. Make them better, same with Harley."

Direction: **the methodical hunter**. Every move feeds one plan: sedate, read, close in, then the Kill Room. The kit runs on **Sedation** (M99) stacks and the **evidence read**, both kept as attributes on the target, so every client can draw them. Kill switch `Kit324n` on `DexterG324`: false gives the 324k kit back (X Sedative Jab, C Precision Cuts, V Tracking Mark, plain Q, no stacks).

### The two shared mechanics

- **Sedation (M99), 1-3 stacks, 5 s.** Each new stack resets the timer. Slow per stack: ×0.85, ×0.70, ×0.55. At 3 stacks the target is **Drowsy**: a teal halo and drowsy bubbles, and the victim's own screen tints. The next Dexter ability hit (X or C) **puts them under**: a 0.5 s stun that spends the stacks. Stacks never add damage.
- **Read (evidence), 6-8 s.** Only the Dexter who read you sees your outline, through walls. A read target, or one with 2+ Sedation, is hunted by the G: the G lunges at them from up to 12 studs, with an 8-stud, 80° snare (normally 7 studs ahead, 6.5 studs, 55°).

### Moves: role, numbers, why it's better

| Key | Move | Role | What it does (base cd, ×1.38 in game) | Why it's better than 324k |
|---|---|---|---|---|
| M1 | Dagger string (RPG pack, unchanged timing) | pressure | **The 4th hit adds 1 Sedation.** The first hit out of Stalk also adds 1 (Ambush). | The string now feeds the kit instead of ending in a knock and nothing |
| Q | **Stalk** (the Q dash) | mobility / stalk | The same 2 s dash, but every 9 s it also fades Dexter into shadow for 1.6 s (black flipbook smoke, a dark trail). Attacking reveals him; his first hit gets the Ambush stack. No damage (owner Q rule). | The old Quiet Step was dead code (Dexter's Q was a plain dash). Now Q has a hunter's identity and an opener. |
| X | **M99 Jab** (9 s) | combo starter / extender | 0.12 s lunge-jab (4 frames), 3-stud lunge, 6.5-stud arc. **10 dmg, stun 0.35, +2 Sedation.** On a Drowsy target: put under (0.5 s stun). | It links off M1 1-3 (the stun covers the M1 restart), and two of them make anyone Drowsy. The old jab was a slow 0.28 s poke with a 3 s slow. |
| C | **Evidence Slide** (10 s) | ranged / zoning | A glass evidence slide (Blender mesh) flicked at 150 studs/s, 75-stud range, soft aim-assist. **13 dmg, stun 0.2, read 8 s.** On a miss it lies on the floor for 5 s: the first enemy within 4.5 studs is read and slowed ×0.6 for 1.2 s. | Dexter had no ranged tool at all. It follows the M1 4th-hit knockback, punishes runners, and a missed slide still controls space. |
| V | **The Code** (14 s) | counter → G setup | 0.6 s counter stance (readable side-on guard, a cold ring on the floor). Hit from the front: the hit is cancelled. **If the attacker is within 12 studs, Dexter slips in and wraps them in plastic: stun 0.35, 8 dmg, +2 Sedation, read 6 s.** A ranged attacker is only read. A whiff leaves him punishable for 0.35 s. | The old V was a mark with no play. Now it's the "The Code" fantasy (punish whoever swings at him), and it sets up the G (read + 2 stacks means the G hunts them). |
| G | **Dark Passenger: Kill Room** (26 s) | finisher | Unchanged 324k beats and damage (46) and knockdown. New: it hunts a read or sedated target (see above). | Every other move now leads into it |

### Combos the kit is built for

- M1 ×3 → **X** (stun 0.35) → M1 ×4 (4th: +1 stack, 3 = Drowsy) → **C** at the knocked-back target (put under 0.5 s + read) → **G** (it hunts the read target).
- Enemy rushes in → **V** catches the swing (wrap, 2 stacks, read) → **G** straight away.
- **Q** Stalk behind a target → M1 (Ambush stack) → **X** (Drowsy) → M1 string.
- Long range: **C** reads them → Q Stalk closes → **G** from 12 studs.

### Damage budget (raw, before ×0.9 abilities and HeroPower323 ×1.006; damage per second of cooldown)

| | 324k | per s | 324n | per s |
|---|---|---|---|---|
| X | 10 / 12 s | 0.833 | 10 / 9 s | 1.111 |
| C | 24 / 11 s (36 if sedated) | 2.182 | 13 / 10 s | 1.300 |
| V | 0 / 18 s (+15 % on Dexter's hits for 8 s) | 0 | 8 / 14 s (counter only) | 0.571 |
| G | 46 / 26 s | 1.769 | 46 / 26 s | 1.769 |
| **Total** | | **4.784** | | **4.751 (−0.7 %)** |

- The old conditional bonuses (sedated cuts +12, the mark's ×1.15) are gone. The new conditionals give control (stuns, slows, reads, G reach), never damage. The V damage only lands on a successful counter, so real output is a little lower than the table.
- Within the HeroPower323 model: `HeroPower323` is untouched.
- Knockdown is still G-only. X/C/V use a 0.2-0.35 s stun, and a 0.5 s stun when a Drowsy target is put under.

### Animation (Pending324/DexterMorgan/anim/dm324_anim.py, Motion135A)

| Track | Length | Beats | Peak (offline, 60 fps) |
|---|---|---|---|
| `DM324Jab` | 0.5 s | load 0.05 → left-hand jab 0.12 (snap) → brake 0.17 → recover | left arm 26°/frame on the snap |
| `DM324Slide` | 0.6 s | coil across the body 0.10 → backhand flick 0.22 → brake 0.30 → recover | right arm 29°/frame on the flick |
| `DM324Code` | 0.95 s | snap into the side-on guard 0.08, knife reversed; small breathing drift to 0.66 (no dead hold); recover 0.80 | 19°/frame |
| `DM324CodeHit` | 0.55 s | slip in 0.08 → wrap pass 0.16 → knife cut 0.24 → brake → recover | 34°/frame on the cut |

- Victims use the shared hit reactions (Anim323) and `WebBound` for the counter wrap.

![324n keys](../Media/Dexter%20324/324n%20move%20keys.png)

### New prop

- `DM324_Slide.fbx`, two MeshParts:
  - `DM324_SlideGlass`: slide + cover slip, 192 tris;
  - `DM324_SlideLabel`: frosted label end, 84 tris.
- Size 0.42 × 1.2 studs. No textures.
- Until it's imported, a glass Part of the same size stands in.

![Evidence slide](../Media/Dexter%20324/evidence_slide.png)

### VFX (non-mesh)

| Layer | Carrier |
|---|---|
| Sedation | teal bubbles that thicken per stack; Drowsy = a halo ring particle over the head; teal flare, sparks and mist on the jab; a flat ring on "put under" |
| Read | a reticle ring closing on the target; a Highlight outline only the reading Dexter sees |
| Slide | the mesh spins flat in flight with an edge Trail; a glint on landing; a missed slide shows a pulsing floor ring of its trigger radius |
| The Code | a cold rotating floor ring for the window, wisps, red eyes, a knife glint. On the counter: a white flash, film Beams wrapping the attacker, a brief cocoon that tears into plastic flecks, and a steel slash |
| Stalk | black flipbook puffs at the start and end of the dash, a dark torso Trail, wisps for the stealth time |

### Files

- `Pending324/DexterMorgan/apply324n.py`: the patcher. It is anchor-checked and rebuilds 324k + 324n from the original sources.
- `lua/Pack135A_324n_kit.lua` + `lua/make324n_server.py`: the server code.
- `lua/Cues135A_DM324n.lua`: the client effects.
- `install324n.lua`: backups `_pre324n`, then push.
- Tests: `tests/test_server324n.lua` and `tests/test_client.lua` (`H.kit324n`).
- **Also patched (Dexter's entries only, both switched by `Kit324n`):**
  - `AbilityKind192`: C is now a ranged (blue) card, V a close-up (red) card.
  - `BotProfiles155`: `m7 r60 d8 g10 e12`, so bots throw the slide at range and use the counter when an enemy is within 8 studs.

### 324n Studio results (Edit mode, 2026-10-24, not saved)

**Installed:**
- Backups `ServerStorage.UltimateBackups.{DexterG324, Pack135A, Pack133A, Catalog135A, Motion135A, Cues135A, AbilityKind192, BotProfiles155}_pre324n` (the 324k state).
- `DexterG324.Kit324n = true`.
- `DM324_SlideGlass` / `DM324_SlideLabel` in `OnDemand310.Dexter324Assets` (17 props). Workspace was cleaned.
- AssetStreaming310 was not touched by 324n (it already streams Dexter's folder, and the Harley agent had added its own line).

**Tests:**

| Test | Method | Result |
|---|---|---|
| Server kit | the exact installed Pack135A snippet on stub K/R, virtual clock, nil-parented targets | **pass** (see below) |
| Catalog | Catalog135A clone | Stalk / M99 Jab 9 s 0.5 / Evidence Slide 10 s 0.6 / The Code 14 s 0.95 / Dark Passenger 26 s 2.1 |
| Card colours | AbilityKind192 | M R M M |
| Bot envelopes | BotProfiles155 | Dexter's 324n line is present |
| Poses | the real StrikeMotion116 sampler, 60 Hz | no NaN. Peaks: jab 24°/frame (on the jab); slide 28 (on the flick); code 27 (snap into the guard); riposte 31 (on the cut). The first slide sample had a 35°/frame pop at 0.02 s (the coil key), which was smoothed. |
| Client cues | FX135 + Cues135A clones on the sky stage | the G sequence and every 324n cue and watcher (Sedation, Read, Stalk, slide launch/land, marker, counter) run with no errors; the effects expire; the stage is removed |
| Stills | | the Code floor ring around Dexter, the marker trip ring, the Drowsy halo + teal bubbles over the victim, the evidence slide mesh |

**Server kit test, in detail:**
- **X:** two jabs give 2, then 3 stacks (slows ×0.70, ×0.55). The third jab puts them under (0.5 s stun, stacks spent). 30 dmg.
- **C hit:** 13 dmg, read 8 s, slide style. **C miss:** the marker reads and slows a walker (×0.6, 1.2 s).
- **V near:** stun 0.35, `WebBound`, 8 dmg, 2 stacks, read. **V far:** read only, no damage.
- **G:** lunges at a read target 11 studs away (8-stud, 80° snare), 46 dmg.
- **M1 hook:** the 4th hit gives +1; the 2nd hit gives nothing; Ambush gives +1 and is spent.
- **Kit324n off:** the 324k X/C/V run with their own poses.

**Fixes made from the tests:**
- The FX135 ground probe only skips player characters. On bots and test rigs, the floor rings landed on their bodies. A new `floorAt` ignores the fighter's own body (this also fixes the 324k finisher's ground ring on bots).
- The Drowsy teal is deeper.
- The counter and marker floor rings are 55-60 % see-through (they were too white).

**Not verified (Play only):**
- normal-speed motion;
- the M1 → X link against real hitstun;
- the counter catching real M1s and projectiles (K.counter / TryCounter116);
- Stalk on a real Q dash;
- the read outline for the reading player;
- the bots' use of the new kit.

### 324n owner Play-test checklist

1. As Dexter on a bot, M1 ×3 then **X**: the syringe lunge stuns briefly, teal bubbles appear, and you can keep hitting.
2. Hit them with X twice: a teal halo means Drowsy. Then **C**: the glass slide spins out and hits; a teal ring means "put under" (a longer stun); you now see their outline through walls.
3. Throw **C** at nothing: the slide lies on the floor with a faint ring. Walk a bot over it: it's read and slowed.
4. Let a bot punch you during **V**: the hit is cancelled, Dexter slips in, plastic wraps them, a knife cut, teal stacks. Then **G** at once: it hunts them down.
5. **Q** dash: black smoke and you fade (once every 9 s). Your first hit from the shadows adds a stack.
6. Check the ability cards: C is now a ranged (blue) card, V a close-up (red) one.
7. Knockdown only happens on the G's thrust.
8. Kill switch: untick `Kit324n` on `ReplicatedStorage.SpiderCombat.DexterG324`. The next X/C/V are the 324k moves (the cards change after a rejoin).
9. Ctrl+S, then Publish.
