---
title: "Eclipse curves contacts and twitch diagnosis"
tags: [plugins, eclipse, vfx-forge, production]
date: 2026-10-17
status: researched-guidance
implementation: false
---

# Eclipse curves contacts and twitch diagnosis

Related: [Plugin training](INDEX.md) · [Studio playbook](../../14%20Studio%20Production/Studio%20Playbook/INDEX.md)


## Diagnose the first divergence

A bad pose, a wrong interpolation path and two systems fighting over a joint can all appear as twitching. Inspect the same short interval at three stages: Eclipse preview, exported data/playback, and the real game. If the problem starts in the editor, investigate keys, spaces, layers and parenting. If it begins only after export, compare sampling, FPS, joint identities, rest offsets and transform conversion. If it begins only in the game, inspect competing animation tracks, root writers, blending, corrections and lifecycle. Do not rebake the entire move until the failing stage is known.

## Contact ledger

For each support interval record limb, start/end time, support object, world-space contact position, expected pivot rotation and release condition. A planted foot can rotate while its contact point remains fixed; measuring only the leg part's center can falsely label that as sliding. Use a consistent diagnostic point near the sole and a stated tolerance. For a moving platform, use platform-relative error as well as world motion. Two-actor contact needs a shared strike location, not separate guesses that happen to overlap from one view.

When trying Eclipse unparenting or dynamic parenting, test the switch on a three-pose witness first. Preserve the world pose at the switch and check the next interpolated sample. A jump can originate from changing coordinate space without converting the stored transform. Do not compensate by adding a random translation to every later frame. Verify the actual tool's behavior and export before relying on a constraint-like feature for a forty-second scene.

## Curve edits with a purpose

Inspect translation and rotation separately. Smooth only the channels responsible for an unwanted discontinuity. A striking limb may need rapid spacing near contact while the support/root channels remain stable. Automatic ease-in/ease-out on every key can remove impact, float a contact or introduce overshoot. Flatten a deliberate hold, control the approach, and make the recovery distinct from the attack. Use motion-path and onion-skin views as diagnostic aids, then return to the intended camera and normal speed.

For rotations near a representation boundary, compare actual orientation rather than subtracting raw Euler numbers. A change from 179 to -179 degrees may represent a two-degree continuation, not a 358-degree reversal. Conversely, a deliberately multi-turn move cannot be recovered from endpoints that discard its turn count. Keep intentional spin direction visible in intermediate keys and inspect the exported result. The [Blender exchange study](Blender%20exchange%20and%20source%20limits.md) records a relevant continuity precaution in the companion source; that is not proof that every Eclipse export path uses it.

## Failure-to-action table

| Visible failure | First comparison | Narrow corrective action |
|---|---|---|
| Foot swims through a hold | Support point in world/support space | Correct root/contact relationship before limb smoothing |
| One-frame snap when grabbing | Pose immediately before/at/after parent switch | Verify space conversion and parent offset |
| Torso shakes but limb keys look smooth | Base layer alone versus composite | Remove unintended overlapping ownership |
| Spin reverses halfway | Orientation path and turn intent | Add intentional breakdowns; check export interpolation |
| Export moves twice as fast | Seconds/FPS conversion at two landmarks | Correct timing contract rather than stretch by eye |
| Runtime-only jitter | Exported preview versus active animation/root writers | Isolate competing tracks or correction logic |

Keep a minimal reproduction project and a before/after clip. Never claim a numeric curve check alone proves good acting or grounded movement. These are diagnostic hypotheses and acceptance methods, not a list of confirmed Eclipse bugs.
