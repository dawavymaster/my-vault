---
title: MVP 330 animation reference receipt
tags: [mvp, animation, r6, references, receipt]
date: 2026-10-25
---

# MVP 330 animation reference receipt

Related: [README](README.md) · [MVP cutscene](../../../../../01%20Cutscenes/SMASH%20Production/MVP%20cutscene.md) · [Reference-first workflow](../../../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md) · [R6 crouch standard](../../../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)

**Review mode for every row: sampled stills only.** I extracted frames with ffmpeg (`imageio_ffmpeg`), first a 1 fps overview of each video, then dense strips (0.1 to 0.2 s) over the excerpts below, and looked at the sheets. There was no continuous playback and no audio review. The sheets I made are saved in [evidence/reference](evidence/reference).

Video paths are relative to `SmashBrain/04 Characters and Pop Culture/Directed Production/Character Direction/Media/`.

| # | Source (path, excerpt) | Sheet | Observed | Adapted into |
|---|---|---|---|---|
| 1 | Marvel Rivals, Spider-Man reveal, `sP5IMuE_wCM.mp4`, 4.0-6.0 s every 0.1 s | `spidey_drop.jpg` | 4.6-4.7: a grey silhouette falls with its limbs spread. 4.8: one black frame. 4.9-5.1: a white radial burst. 5.2-5.5: the hero holds an asymmetric pose, one arm reaching and one leg kicked back. 5.8-5.9: the camera pushes in on the held pose. The whole drop-to-pose takes about 1.2 s. | V1, V2, V3: a fast drop into a sharp stop, a held pose through the hit-stop, then the payoff pose. Asymmetry: one arm planted, the other flung back or out. |
| 2 | Same video, 33.5-35.4 s every 0.1 s | `spidey_flip.jpg` | 33.6-33.9: an inverted flip, legs tucked, both arms flung wide at the apex (33.9). 34.0: lands in a wide low crouch, arms out for balance. 34.1-34.3: rises. | V3: tucked front flip with the arms spread at the inverted apex (0.20 s), landing straight into the tuck. |
| 3 | Same video, 27.5-30.4 s every 0.15 s | `spidey_swagger.jpg` | 27.95-28.7: a casual hand to the head, a shoulder dip and lean, held for about 0.6 s. | V3 ending: a two-finger salute off the brow. V5: the shoulder dip and lean in the final hold. |
| 4 | Marvel Rivals, Wolverine reveal, `wUsWBsuNITg.mp4`, 6.0-9.8 s every 0.2 s | `wolv_jump.jpg` | 8.4: arms crossed in an X, body curled. 8.6: an explosive release, arms flung wide, the aura bursts on that frame. 8.8-9.2: holds wide and low, legs bent. | V2: wrists cross low (coil), then the arms fling wide on the release. V4: the release opens from a gathered pose. VFX beat = the release frame. |
| 5 | Injustice 2 Superman trailer, `8uMh88xLKqA.mp4`, 54.5-57.4 s every 0.15 s | `sup_power.jpg` | 55.4: the chains burst from the chest. 55.55: the arms snap up and out with clenched fists, then hold about 0.7 s while the fists flex. 56.6: the arms lower to a wide, open-handed stance, chest out. 57.2: lift-off with dust under the feet. | V4: gather, clench accent, a fast release (about 0.16 s), a held wide pose, then a lift-off into a low hover. Beat markers for the VFX: clench, release, liftoff, hover. |
| 6 | Injustice 2 Flash intro, `XUjNuGvtyz8.mp4`, 65.0-67.9 s every 0.15 s | `flash_pose.jpg` | 66.05: fists up in a guard. 66.9-67.4: the fists drop to the hips over about 0.4 s, the weight shifts, a confident stand. | V5: the hand-on-hip hold, reached over about 0.3 s after the turn. V1 ending: lowering into a ready stance. |
| 7 | CVswhndja, "Animation Practice 2" (R6), `90 Research Archive/Campaigns/R6 Animation and Non-mesh VFX 2026-10-17/References/Frames/WR6VH4x5VTw/` (7.25-8.75, 16.0-17.5 s, already-extracted frames) | `r6_WR6.jpg` | 16.0-16.75: a low R6 landing with a fist planted and the torso pitched. 17.0: the rise goes through a wide crouch with the arms out. 17.25-17.5: an upright wide stance. 7.25-8.25: R6 steps with the torso pitched. | V1, V2: planted-fist landings, rising through a held crouch. V5: rigid-leg stepping (the legs swing as pendulums). |
| 8 | Owner R6 crouch standard, `91 Shared References/Reference Collections/owner-screenshots/r6-crouch-tucked-leg-20261017.png` | (viewed directly) | The leg pitches forward up into the torso and reads as a bent knee. No sideways splits. | Every crouch: the legs are pitched forward (local about 140°, with the tops sinking into the torso). The solver keeps hip roll at or under 20° whenever the root is more than 0.6 below standing (worst measured: 16.9° on V3). |

**Also read, no imagery:** the RAG note `02 R6 Animation/Claude Research/Acting Locomotion Cinematic Motion/34 Beat sheet hero intro pose.md`. From it I used the landing order (contact, then root overshoot, then the arms lag) and the "decision beat" (the head snaps up before the rise), which V1 uses at 1.18-1.27 s.

**Not copied:** the reference camera tricks (whip-pans, push-ins and impact frames) belong to the stage and VFX lane, not to these clips. Real knees and elbows were not copied either. The R6 adaptation is to pitch the whole limb, drop the root and move the hips back.

**Limits:** these are sampled stills, so they do not show how fluid the reference motion is. The hold durations quoted are bounded by the sample spacing (0.1 to 0.2 s).
