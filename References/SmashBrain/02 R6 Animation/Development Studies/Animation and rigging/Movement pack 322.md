---
title: "Movement pack 322: default walk and run"
tags: [development, animation, locomotion, update-322]
date: 2026-10-21
status: implemented-edit-mode
implementation: true
---

# Movement pack 322: default walk and run

> Owner (2026-10-21): "make this the default walking and running animation pack, and then for the different characters that have stylistic features rework them but completely based off of this new movement animation pack. Make sure to keep the flying characters the exact same."

The purchased **Movement Animation Pack V1.1** by **BZ1 Studios / Dylan Lee** replaces Loco190 as the default walk and run. Every stylised hero now runs on the pack's cycle with its own carriage layered on top. Fliers are untouched.

## Revision 322x (2026-10-22): the exact running animation (current)

> Owner: "implement the exact running animation from the pack"

This supersedes the 322r and 322s cadence notes below.

**Poses**
- Stylized Run 1 (Run) and Stylized Run 2 (Sprint) are stored as the pack's own **40 keyframes per cycle**: 41 keys 1/60 s apart, all Linear, and the last key equals the first.
- The game's linear interpolation between them is therefore the authored pose at every instant. The old 48-sample bake strayed up to 1.40°.

**Timing**
- BZ1's authored speed, 1.0× (one cycle = 2/3 s = 1.5 cycles/s), whatever the movement speed. Feet slide.
- Pack heroes switch to Run 2 between 34 and 36 studs/s.

**Nothing layered on top while running** (e.ex322 in LocomotionMotion178):
- Removed while running: body twist and leg yaw toward travel, unlean, acceleration pitch, turn bank, the hip-height solve (the pack's own root motion is used), and arm easing.
- CityDirectionalAnimation's 34/s joint smoothing is skipped. On its own that filter would have caused errors of up to about 10°.
- Cross-fade into and out of the run: about 0.15-0.2 s.
- SpiderMotion316 adds nothing while moving outside Arachnid Mode. The feral run plays at 1.0×.
- No other per-frame Motor6D writer exists during locomotion. CopyNative133 only scales joints once, at costume build.

**Kept on purpose**
- Prop heroes keep their held-weapon arms (ArmRun): Kratos, Luke, Green Arrow and the rest of the 19.
- Gojo keeps his 315 pocket arms and head tilt.
- The stylised heroes keep their upper-body layer.
- The fliers and Shadow are unchanged.

**Proof** (Edit mode)

Method:
- **Pack:** each KeyframeSequence was registered through KeyframeSequenceProvider and played on the pack's R6 rig through its Animator. Every Motor6D.Transform was recorded at 24 phases.
- **Game:** fresh clones of 178, LocoPack322 and SpiderMotion316 ran Spider-Man at 26 (Run) and 40 (Sprint) studs/s, with CityDirectionalAnimation's `apply` replicated. They were sampled at the same 24 phases.
- The RosterMotion base layers were stubbed. At steady run, 178 overrides them with weight 1 − 1e-12.

Angular difference per joint (degrees, max / mean over 24 phases):

| Joint | Run 1 max | Run 1 mean | Run 2 max | Run 2 mean |
|---|---|---|---|---|
| RootJoint | 0.007 | 0.005 | 0.007 | 0.005 |
| Neck | 0.007 | 0.005 | 0.009 | 0.005 |
| Right Shoulder | 0.007 | 0.004 | 0.013 | 0.006 |
| Left Shoulder | 0.007 | 0.005 | 0.011 | 0.005 |
| Right Hip | 0.007 | 0.004 | 0.022 | 0.005 |
| Left Hip | 0.007 | 0.005 | 0.016 | 0.005 |

- Position difference: at most 0.0004 studs.
- The residual is the clip encoding's precision: 16-bit quaternions and 1/2048-stud positions.

**Backups and kill switch**
- Backups: `UltimateBackups.*_pre322x` for LocoPack322, LocomotionMotion178, SpiderMotion316 and CityDirectionalAnimation.
- Disk copies: `RobloxGames/StudioBackups322/<Name>.lua`.
- Kill switch unchanged.

## Revision 322r (2026-10-22): runs exactly as BZ1 animated them

> Owner, after Play: "The running animation is terrible, add the running animations from the pack i gave."

The re-timed, planted-feet runs below are **replaced**:

- **Run** = Stylized Run 1 and **Sprint** = Stylized Run 2, re-baked straight from the pack: 48 samples per cycle, the same encoder (hash-checked across both Studios).
  - There is no stance shortening, re-timing, flight arc, hip-roll pin or settle lift.
  - The hips follow the pack's own root motion (`P.RootLift`).
  - The only change is a phase origin at the right foot's contact.
  - The pack has no other run clips, only Run 1/2.
- **Cadence (322s, supersedes the line below):** time-scaled like Roblox's Animate:
  - Formula: `1.5 × clamp(speed / base, 0.85, 2)`. Base is 16 for Run and the feral run, 18 for Sprint.
  - Run: 1.97/s at 21, 2.44/s at 26, 3.0/s from 32.
  - Sprint: always 3.0/s in its 36+ range.
  - Backups: `*_pre322s`.
- **Cadence (322r, superseded):** the authored rate scaled gently with speed:
  - Formula: `cycles/s = 1.5 × clamp(speed / base, 0.85, 1.35)`. Base is 26 for Run and 40 for Sprint.
  - Run: 1.27/s at 21 (heavies), 1.50/s at 26, 1.85/s at 32, 2.02/s cap from 35.
  - Sprint: 1.50/s at 40, 2.02/s at 54 and up.
  - Feet slide some at speed, as in any Roblox game.
- **Walk:** same playback as before (2.0/s at 16). Its poses are now strictly authored too: the hip-roll pin is gone and the hips follow the pack's root motion.
- **Stylised heroes:** the upper-body layer is unchanged. The rebase now contributes **nothing** to the legs: no stride or stance change. The hip only cancels the hero's extra lean, so the legs keep the authored angle to the ground.
- **Arachnid feral run:** the authored Run 1 legs and arm swing with the 318 hunch, at the same cadence (1.50/s at 26).
- **Verification:**
  - Max joint rotation: 26.6°/frame over a start/run/boost/strafe/stop course (8 heroes). 36°/frame only at a 55 studs/s boost, where it is Run 2's own authored swing at 1.35×.
  - Coverage: 110 heroes on the pack. The 30 fliers and Shadow are unchanged.
- **Backups:**
  - `UltimateBackups.LocoPack322_pre322r`, `LocomotionMotion178_pre322r` and `SpiderMotion316_pre322r` (the planted version).
  - Current sources are in `RobloxGames/StudioBackups322/`.
- The kill switch is unchanged.

The sections below describe the 2026-10-21 planted-feet version. Its numbers no longer apply to the runs.

## Source and licence

- Source: the pack's Studio place (`Workspace."Movement Animations"."All Movement Animations".AnimSaves`, 27 KeyframeSequences). It was read only and never saved.
- Licence: BZ1 Studios commercial licence. Use and modification inside Smash Universe are allowed. Redistributing it, re-uploading it to the Marketplace, or putting it in any other pack is not allowed.
- How we comply: the KeyframeSequences are **not** in the game and nothing was uploaded. Their poses were converted into the game's own baked clip data in one module, `ReplicatedStorage.SpiderCombat.LocoPack322`. The credit sits in that module's header and in this note.

## Rig and conversion

- The pack rig is **standard R6**: Torso, Head and four limbs, with RootJoint, Neck, the shoulders and the hips. Its C0/C1 match the game's rig, so no retargeting was needed.
- Every Pose uses Linear easing and every joint is keyed in every keyframe. Each clip was sampled at **48 samples per cycle**, the BlenderClips178 locomotion format. That beats 30 fps: the walk would get only 26 samples per cycle at 30 fps, and its keys are 1/60 s apart.
- Joint format: each game pose = `C0.Rotation * Pose.CFrame * C0.Rotation:Inverse()`. These are torso-space transforms in the order Root, Neck, Right, Left, RLeg, LLeg, stored as int16 base64 and read by the decoder 178 already uses. The transfer was checked byte for byte with a hash on both Studio instances.
- Every clip starts at the right foot's contact, so walk, run and sprint cross-fade foot for foot.

| Game gait | Pack clip | Used for |
|---|---|---|
| Walk | Stylized Walk (0.867 s) | normal speed (12-17 studs/s) |
| Run | Stylized Run 1 (0.667 s) | sprint key (18-36 studs/s) |
| Sprint | Stylized Run 2 (0.667 s) | speed boosts and speedsters (36+) |
| WalkLeft / WalkRight | Walk Left / Walk Right | camera-lock strafes |

- **Walk Backwards** is exactly the walk played in reverse (verified frame by frame), so 178's backpedal (reversed phase) already plays it. With the pack on, the old backpedal shortcuts (legs at 70 %, arms at 30 %) are switched off.
- **Idle:** kept the 310 relaxed idle. The owner approved it after a complaint, and it carries the per-family attitudes. Stylized Idle 1 is one loop for everybody and would flatten those.
- **Not used:** jump, dash, crouch, slide, vault, climb and death. Those systems have their own clips.

## Planted feet (the measured part)

178 plays a gait at `cycles/s = duty * speed / sweep`. `LocoPack322.Metrics` measures duty and sweep from the soles, so the planted sole moves back exactly as fast as the ground passes under it.

- **Runs:** at its authored timing, the pack run would need 4.5 cycles/s to plant at 26 studs/s. Each leg's stance was therefore shortened to 0.24 of the cycle for Run and 0.18 for Sprint, the swing got the rest, and a flight arc fills the gap. Contacts stay at the pack's timing.
  - The stance is re-timed so the sole slides back under the body at a constant rate (fit error ≤ 0.01 studs).
  - The pack's torso twist would swing a planted foot sideways, so each planted leg rolls at the hip (at most 12°) to hold its line.
  - Hip height follows the planted rigid leg through the stance, then the flight arc, with light smoothing (`P.Settle`).
- **Walk:** this cannot plant at the game's walk speed. The pack walk covers 1.5 studs per cycle, so 16 studs/s would need about 10 cycles/s. It is capped at 2 cycles/s (`P.Cap.Walk`): its authored look, a little brisker. Its soles slide like Loco190's did. It plants fully below about 5.6 studs/s.
  - The pack's trailing toe drags forward about 0.7 studs before lifting. That comes from the pack's rigid R6 legs.

## Stylised heroes (`P.Rebase`)

Legs, foot timing, the plant and the hip bounce always come from the pack. Each hero's character is measured between its old gait and the Loco190 gait it was built against, then layered on per gait.

**Upper body.** The torso, head and arms get:
- the hero's mean-pose difference: lean (clamped to −25..+20°), arm carry and head attitude;
- the hero's swing-size ratio: sway, arm swing.

**Torso pivot.** The torso leans and twists about the pelvis, so the hips (and the planted feet) stay where the pack put them.

**Legs.**
- Only the stride scales (0.85-1.15 × the pack's swing).
- The stance may widen or narrow by up to 7°.
- The hip takes the hero's extra lean and twist back out, so each leg keeps the pack leg's angle to the ground, frame by frame.

**Held props.** Heroes that hold props keep their own arms: the `armSig` heroes. The Loco190 weapon heroes keep their ArmWalk/ArmRun clips, as before.

All stylised heroes switch to the Loco190 speed bands: walk at normal speed, run on sprint. Walking and running stay clearly different.

### Heroes changed (110)

- **Pure pack walk/run (62):** Aang, AntMan, AshKetchum, Batman, Ben10, BlackPanther, Constantine, CristianoRonaldo, Cyborg, Cyclops, Daredevil, Deadpool, DexterMorgan, ElonMusk, Eren, GhostRider, HarleyQuinn, Ichigo, Isagi, Joker, Kunigami, LebronJames, Leonardo, Levi, Luffy, Megamind, MichaelJordan, MoonKnight, MrBeast, Nightwing, OliverAiku, PoisonIvy, RaidenMK, RedHood, Scorpion, SoldierBoy, SpiderMan, SubZero, Sukuna, Trump, WalterWhite and WonderWoman.
  - The same pack legs and torso, but each keeps its own weapon arms: Aquaman, ArmanTsarukyan, CaptainAmerica, DarthMaul, Deathstroke, DoctorOctopus, GeneralGrievous, GordonRamsay, GreenArrow, HarryPotter, JohnWick, JohnnyLawrence, Kratos (axe carry), LightYagami, Link, LukeSkywalker, Punisher, RickGrimes and SungJinwoo.
  - Gojo also keeps the pocket arms and head tilt from GojoMotion315.
- **Rebased stylised (48):**
  - Speedsters: ATrain, Flash and ReverseFlash. Lean and arm pump layered; Sprint uses Run 2.
  - Brutes: Bane, BattleBeast, Bowser, Doomsday, Godzilla, Hulk, Knuckles, OptimusPrime and Thanos. Heavier lean, shorter stride, wide stance.
  - Regal: Aizen, DoctorDoom, LexLuthor and Loki, plus Hades, Poseidon and Zeus, who keep their prop arms.
  - Feral: BeastBoy, Carnage, ChainsawMan, Garou, Predator, Venom and Wolverine.
  - Darkseid keeps his hands behind his back; DarthVader keeps his own arms (aura walk).
  - Ninja: Madara, Minato, Naruto (arms-back run), Obito and Pain, plus Itachi, Kakashi and Sasuke, who keep their own arms.
  - March: GeorgeWashington, Terminator, and Stormtrooper, who keeps his own arms.
  - Others: Mario, MichaelJackson (the moonwalk is kept), MinecraftSteve, NapoleonBonaparte (own arms), Pennywise, Saitama, Sonic (the spin jump is kept), SpongeBob and Yoda.
- **Spider-Man's Arachnid feral run** (`SpiderMotion316`, `Spider316_FeralRun322`) uses the pack run's legs, foot timing and normal arm swing. It keeps the 318 clip's own hunched torso and head: the posture is absolute, about −47° mean torso pitch. It plays at speed/26 of a cycle that plants at 26 studs/s.

### Unchanged (31): every flier, plus the skater

Atrocitus, BlackAdam, BlueBeetle, BobaFett, DoctorStrange, Gaara, Goku, GreenLantern, Homelander, Invincible, IronMan, Magneto, MartianManhunter, Raven, ScarletWitch, Sebastian, Sentry, Shazam, SilverSurfer, Sinestro, Starfire, Storm, SuperboyPrime, Supergirl, Superman, Tatsumaki, Thor, Thragg, Ultron and Vegeta: hover, glide, flight and every ground walk stay exactly as they were.

- **Flight logic untouched:** the fly branch, `SPRINT_FLY`, HeroFlight097, FlightActive090 and SupermanFlying.
- **Left alone even though they have a separate ground walk:** Sebastian, Gaara and Superboy-Prime. The owner can opt them in later.
- **Shadow** keeps his hover-skate, because that skate is his run.

## Kill switch

Set **`ReplicatedStorage.SpiderCombat.LocoPack322`** attribute `Enabled` to false, or `LocoPack322.Enabled=false`. Loco190 and every old hero gait come back at once, because the old frames never left `BlenderClips178`. A toggle mid-stride cross-fades over 0.32 s. The feral run falls back to the 318 clip the same way.

Backups: `ServerStorage.UltimateBackups.LocomotionMotion178_pre322` and `SpiderMotion316_pre322`.

## Edit-mode verification (2026-10-21)

The evaluator ran on fresh clones of 178, LocoPack322 and SpiderMotion316 at 60 fps. No Play test was run.

| Check | Result |
|---|---|
| Run at 26 studs/s (Batman) | 2.34 cycles/s, planted-sole drift 2.1 studs/s (8 %), sole within −0.06..+0.10 of the floor (Loco190 before: 42 %) |
| All 110 pack heroes at ≥ 21 studs/s | mean drift 10 %, worst 17 % (Minecraft Steve) |
| Arachnid feral run, 26 studs/s | 2.5 studs/s (10 %), max 20.7°/frame |
| Walk at 16 studs/s | capped at 2.0 cycles/s, slides about 76 % (inherent, see above) |
| Max joint rotation per frame | 23.4° (no hero over 30°), including start/stop, walk↔run, strafe left↔right reversal, backpedal and back-diagonal |
| Load cost | 1-3 ms per hero, once per client |
| Roster chain | 10,368 samples through RosterMotion with GojoMotion315 and SpiderMotion316, 0 errors |

**Stills.** The Studio viewport wasn't rendering, so these are orthographic side views of the evaluator's exact part transforms:
- [walk](Media/Movement%20pack%20322/walk_16.png)
- [run](Media/Movement%20pack%20322/run_26.png)
- [stylised heroes](Media/Movement%20pack%20322/styled_mid_stance.png)
- [feral run](Media/Movement%20pack%20322/feral_run_26.png)

## Lead's Play check

1. **Walk at 16.** Judge the slide against the cadence. `P.Cap.Walk` trades one for the other.
2. **Sprint feel.**
   - The pack's rigid-leg heel kick puts the trailing leg near horizontal at the other foot's contact.
   - The hips bob about ±0.27 studs.
3. **Camera-lock strafes.** Walk Left/Right, backpedal and diagonals.
4. **Stylised heroes.**
   - Postures: Darkseid, Vader, Naruto, the brutes.
   - Speedsters at boost speeds: above about 32 studs/s the sprint cadence caps and the soles slide.
5. **Arachnid Mode** feral run.
6. **Fliers.** Confirm every flier is unchanged, including Superboy-Prime's sprint-flight.
7. **Kill switch.** Flip it once.

Then Ctrl+S, then Publish.

Related: [R6 crouches and kicks owner standard](R6%20crouches%20and%20kicks%20owner%20standard.md) · [Separating body motion from travel distance](Separating%20body%20motion%20from%20travel%20distance.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)
