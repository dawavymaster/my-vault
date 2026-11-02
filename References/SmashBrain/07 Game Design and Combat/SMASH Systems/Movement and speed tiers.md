---
title: Movement and speed tiers
tags: [movement, speed]
---
# Movement and speed tiers

## For players
Everyone shares one walk/sprint speed except heavies (slower) and speedsters (faster). Flyers have a limited flight meter.

## Where
`ReplicatedStorage.SpiderCombat.SpeedPolicy135`; also AgileMotion088, GaitMotion113, WalkMotion091, ZipLedgeAssist, Trajectory116.

## Key tunables
- Default walk 16, sprint 26; flight 28, flight sprint 38.
- Tiers: heavy 13/21, titan 12/19, vader 12/18, speedster 20/34, swift 17/28, blur 21/36.
- Examples: Godzilla titan, Hulk heavy, Sonic blur, ReverseFlash and ATrain swift.
- FlightSeconds: default 3.2; Supergirl, Thragg and Sentry 3.6; SilverSurfer 3.8.

## Known issues and history
- 135: one speed for the roster.
- 138: flight made slower and shorter.
- 151: ReverseFlash and ATrain moved to swift.
- 190 (2026-10-10): Loco190 walk/jog/run clips (Blender, `Blender/Loco190`) replace Walk, Jog and Run in `BlenderClips178` for 56 standard heroes; meta gets `v190=true`. Speedsters and custom-arm heroes keep their old clips. Undo: restore `UltimateBackups.BlenderClips178_pre190`.
- 190b (2026-10-10): widened to families std (weapon heroes too), acrobat, athlete, fighter: 90 heroes total. Weapon heroes (`armSig`) keep old arms via ArmWalk/ArmJog/ArmRun clips. Signature gaits stay old: speedsters, brutes, feral, ninja, regal, march, behind/vader and one-offs (Mario, MJ, Steve, SpongeBob, Yoda, Pennywise, Saitama, Napoleon), and Superboy-Prime.
- Gait thresholds (LocomotionMotion178): old heroes Walk below 6-13, Jog at 16, Run 19-25, Sprint 36-55. v190 heroes: Walk up to 17.2, Run 17.2-20.5, Sprint 36-55 (Jog unused).

Related: [Hero looks and costumes](../../05%20Models%20and%20Materials/SMASH%20Production/Hero%20looks%20and%20costumes.md), [Camera and controls](Camera%20and%20controls.md), [Game overview](INDEX.md)


## Remote movement smoothing — 2026-10-11 (197)
- Owner reported other fighters look snappy/laggy. CityDirectionalAnimation previously skipped remote poses at 85+ studs (30 Hz) and 170+ studs (10 Hz). Removed that distance throttle: remote pose sampling, joints and foot plants now run every PreSimulation, just like the local character.
- Remote horizontal velocity used by the gait is filtered with exponential response 18/s. Local controls, physical root, hitboxes, vertical velocity and duel velocities retain their existing behavior. This is animation smoothing, not client prediction or a replacement networking protocol.
- ArenaBotBrain now turns through a server-owned AlignOrientation (response 12, angular limit 8 rad/s) instead of writing RootPart.CFrame at decision intervals. Keeps MoveTo intact between decisions. Releases facing during locks/abilities and destroys its constraint/attachment on cleanup.
- Studio client sample: 241 frames over four seconds, mean simulation step 16.67ms, worst 20.83ms. 575/622 moving joint observations changed (unchanged frames include ordinary hit-stop/pose holds). Server bot movement sample: 402 moving observations, 261 turning observations, zero steps over max(4 studs,100*dt).
- This does not eliminate internet latency or loading stalls. Actual two-client latency/jitter and low-end/high-NPC-count performance remain unverified. Backups: UltimateBackups.*_preSmoothBalance197_20261011; report outputs/smooth-balance197/verification.json.
