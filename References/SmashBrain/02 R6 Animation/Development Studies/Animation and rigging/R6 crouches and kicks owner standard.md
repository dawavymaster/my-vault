---
title: "R6 crouches and kicks: owner standard"
tags: [animation, r6, owner-feedback, standard]
date: 2026-10-17
status: owner-rule
---

# R6 crouches and kicks: owner standard

Owner feedback, 2026-10-17. These are hard requirements for every cutscene and combat animation.

## Crouches: tuck the leg into the torso, never do the splits

![Owner reference: R6 crouch with the leg tucked into the torso](../../../91%20Shared%20References/Reference%20Collections/owner-screenshots/r6-crouch-tucked-leg-20261017.png)

> "Whenever an avatar is crouching, it usually just looks like the character is doing the splits. Rather than doing that, the animation could have animation footwork like this, where the leg goes up into the torso so that it looks like a bent knee."

R6 legs are rigid blocks with no knee joint. Build the crouch like this:

- **Drop the root/torso.** Lower the HumanoidRootPart and torso.
- **Pitch the leg forward at the hip.** Rotate the leg (mostly X rotation) so its upper end sinks into the torso and the foot stays planted under the body. From the front, the overlapping block reads as a bent knee. In the reference, the front leg stands nearly vertical, the other is pitched forward and foreshortened, and both tops disappear into the torso.
- **No sideways splay.** Do not roll the legs outward (sideways rotation) to get the body down. That reads as the splits.
- **Feet stay planted and under the hips.** Both feet stay about hip width apart, in contact with the ground, and never slide.

Check: whenever root height is below standing by more than 0.6 studs, hip roll (sideways) is 20° or less per leg. The drop comes from forward/back leg pitch and root lowering. The torso-leg overlap is allowed and intended here.

## Kicks: whole-body movement with anticipation, not a leg raise

> "The kicks are extremely lacking and just consist of leg raising rather than whole body movement, anticipation."

Every kick has these phases:

1. **Anticipation, 0.15–0.3 s.** Weight shifts onto the support leg, the torso coils away from the target, the arms load, and the kicking knee chambers (on R6: the leg pitches up and back toward the torso).
2. **Strike, 3–6 frames.**
   - The hips and torso rotate into the kick. That means 30–90° of root yaw for roundhouse and spinning kicks.
   - The torso leans back as a counterweight against the extended leg.
   - The support foot pivots on its contact point; its position stays planted.
   - The arms swing opposite for balance.
3. **Contact hold, 2 frames,** on the struck point.
4. **Recovery, 0.2–0.4 s.** The leg re-chambers, the foot is set down on a planned spot, and the body re-settles. It must never snap back to idle.

Check: for every kick event, inside a window from −0.3 s to the strike, the root yaw or torso pitch changes by 15° or more, and the support foot slide stays under 0.05 studs/frame. A kick whose only large rotation is the hip joint fails.

Related: [A contact ledger for changing support](A%20contact%20ledger%20for%20changing%20support.md) · [Two-actor contact as a shared spatial solve](Two-actor%20contact%20as%20a%20shared%20spatial%20solve.md) · [R6 research](../../../90%20Research%20Archive/Campaigns/R6%20Animation%20and%20Non-mesh%20VFX%202026-10-17/INDEX.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)
