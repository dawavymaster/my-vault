---
title: "Camera shock that follows force instead of random noise"
tags: [research, cutscenes, cinematic-direction]
date: 2026-10-16
status: researched-design-proposal
implementation: false
---

# Camera shock that follows force instead of random noise

Related: [Cutscene direction index](INDEX.md)

## Original SMASH production proposal

A camera response should help the viewer feel an event's direction and scale. Random vibration of equal intensity for every contact makes a small punch, a heavy landing and an orbital blast feel strangely similar. Define the response as a brief consequence of a particular force: an impulse, a delayed environmental tremor, a near miss or a change in the camera operator's stability.

Separate the designed shot path from the temporary response. The base camera must communicate geography even when all shock is disabled. Then specify the dominant translation or rotation direction, the onset relative to the visible event and the settling behavior. A nearby impact can produce a sharper response than a distant event whose scale is sold by environment movement. This is a proposed artistic distinction; exact amplitudes and durations require actual playback and device review.

Keep a stable reference in the composition. If both camera and world move unpredictably, the viewer cannot distinguish force from an accidental transform bug. A horizon segment, stationary building or briefly readable receiver can provide that reference. Avoid using roll by default when pitch or lateral displacement would better support the force vector. Respect reduced-motion requirements and preserve the complete action meaning in a restrained variant.

The failure case is a powerful contact hidden by the very shake intended to emphasize it. Another is the camera failing to settle before the next important aiming or recovery moment. Test the shot with response disabled, restrained and full, using identical timing. Compare contact recognition, target reacquisition and discomfort reports instead of judging intensity alone. Deliver the base path, response curve and cancellation behavior. A canceled cinematic must remove only its own camera contribution and must not overwrite a newer controller. No camera effect should introduce non-G input suppression or change movement rules. The production reference motivates directable motion, not the transfer of offline simulation cost or arbitrary noise settings into Roblox.

## Production evidence and limits

Disney’s dynamics paper separates directed explosive motion from later collision-solving when that additional work is needed. [Interactive Script Based Dynamics in Big Hero 6](https://media.disneyanimation.com/uploads/production/publication_asset/142/asset/0218_Interactive_Script_Based_Dynamics_in_Big_Hero_6.pdf)

Retrieval scope: Complete one-page primary paper text read; figures not directly visually inspected. The SMASH procedure above is original design synthesis and an unexecuted experiment, not a claim that the source implements or endorses it.

## Connected production decisions

- [Compose the impact in screen space before adding shock](Compose%20the%20impact%20in%20screen%20space%20before%20adding%20shock.md) — protects the impact beneath the response.
- [Return to gameplay with an orientation the player can use](Return%20to%20gameplay%20with%20an%20orientation%20the%20player%20can%20use.md) — ensures the response settles before gameplay returns.
- [Avoiding unintended roll in overhead camera paths](../../Development%20Studies/Cinematography/Avoiding%20unintended%20roll%20in%20overhead%20camera%20paths.md) — separates intentional directional shock from an accidental horizon roll.
