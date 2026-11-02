---
title: Fault tree for stiff or twitchy R6 combat animation
tags: [research, animation, r6, twitch, stiffness, diagnosis]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Fault tree for stiff or twitchy R6 combat animation

**Purpose:** map the owner's two recurring complaints, "stiff" and "twitchy", to concrete causes Claude can check in order, with the fix for each.

## Mechanism

The two complaints are opposite symptoms.

**Stiff** means too little differentiated motion:

- every joint keyed together;
- linear easing everywhere;
- no weight shift;
- no follow-through;
- poses that are only arm rotations.

**Twitchy** means unintended high-frequency changes:

- one-frame reversals;
- pops between tracks;
- jitter from competing writers;
- shortest-path flips.

The vault already contains a general twitch diagnosis that separates animation owners ([2026-10-17 mechanics note](../../R6%20Production/Mechanics/03%20Diagnose%20twitching%20by%20separating%20animation%20owners.md)). This fault tree adds the combat-specific and Roblox-specific branches found in this research.

## Stiff branch

| Check | Symptom | Fix (note) |
|---|---|---|
| S1. Do all joints hit their extremes on the same frame? | A statue swinging | Offset root → torso → arm by 1–3 f ([11](11%20Successive%20breaking%20across%20five%20joints.md)) |
| S2. Is the only large rotation in the arm or hip? | Arm-only punch, leg-raise kick (owner complaint) | Torso yaw ≥15° and a root shift ([12](12%20Faking%20hip-shoulder%20separation.md), [13](13%20Weight%20shift%20over%20the%20support%20foot.md)) |
| S3. Linear or same easing on every key? | Mechanical | Phase-specific easing ([10](10%20Easing%20and%20spacing%20that%20stop%20limb%20twitch.md)) |
| S4. Does recovery snap straight to idle? | Switched-off ending | An overshoot key plus a 6–12 f settle ([03](03%20Startup%20active%20recovery%20as%20a%20body%20contract.md)) |
| S5. Is the off-arm limp? | Lifeless | Give it a job ([18](18%20Off-arm%20guard%20and%20chamber%20purpose.md)) |
| S6. Is root height constant? | No weight | Compression and extension ([24](24%20Squash%20and%20stretch%20without%20scale.md)) |
| S7. Was heavy runtime smoothing applied? | Dull, floaty snap. The owner's Spider197 lesson: 8 smoothing passes dulled the strikes | Author clean curves; remove the smoothing ([vault note](../../Development%20Studies/Animation%20and%20rigging/Preserving%20snap%20when%20smoothing%20noisy%20motion.md)) |

## Twitch branch (check in this order; cheapest and most common first)

| Check | Symptom | How to confirm | Fix |
|---|---|---|---|
| T1. Overshooting easing (Elastic/Bounce/Back) on limbs | Erratic wind-ups, wobble at extremes | List the easing styles in the keyframe data | Replace with explicit overshoot keys |
| T2. Keys over 90° apart in a rotation | One interval spins the wrong way | Per-frame angle log; a Trail drawing the wrong arc | Add keys ≤90° apart ([23](23%20Spins%20keys%20per%20revolution%20and%20axis%20control.md)) |
| T3. Two keys under 2 f apart with different targets | A one-frame pop | Inspect the key spacing | Merge or space the keys |
| T4. Two writers on one joint (a script writing Transform or C0 while a track plays; the custom pose pipeline plus the default Animate script) | Jitter or alternating poses per frame | Disable one writer and see if it stops | Single owner per joint per time ([01](01%20R6%20joint%20map%20and%20rotation%20axes.md)) |
| T5. Track transitions with the default 0.1 s fade between very different poses | An odd in-between pose for about 6 frames | Play with fade 0 versus 0.1 | Author matching entry/exit poses, or tune fadeTime per transition ([30](30%20Layering%20priorities%20weights%20and%20fades.md)) |
| T6. Priority conflicts (Movement versus Action keyed on the same joints) | Legs fight, arms flicker when walking | Check which joints each track keys | Unkey legs in action clips, or set priorities deliberately |
| T7. Mid-move `AdjustSpeed` or a TimePosition jump | Hitch | Log TimePosition per frame | Use speed changes only at phase boundaries |
| T8. Root moved by both the animation and code | Body shudders against the HRP | Log HRP versus Torso offset | Pick one owner ([15](15%20Root%20motion%20versus%20in-place%20on%20Roblox.md)) |
| T9. Client/server replication of client-played animations | Other players see stutter that the local player does not | Compare local and remote views | Test from a second client; Roblox replicates Animator tracks played on the owning client (verify for the project's custom pose pipeline, which is client-side) |
| T10. Camera shake or a moving FOV | Stable motion looks unstable | Capture with a static camera | Separate camera tests ([06](06%20Camera%20shake%20with%20a%20trauma%20model.md)) |

**Rule from the directive:** diagnose before adding keys or smoothing. Smoothing a two-writer conflict hides the cause and dulls the snap.

## Failure checklist

- [ ] Added keys or smoothing before identifying which branch applies.
- [ ] Judged twitch from slow-motion only (normal speed first).
- [ ] Fixed a symptom on one move when the cause was a shared helper (T4/T6 usually are).
- [ ] Did not keep a before-capture for comparison.

## Sources and what was read

- Vault: [2026-10-17 twitch diagnosis](../../R6%20Production/Mechanics/03%20Diagnose%20twitching%20by%20separating%20animation%20owners.md), [Diagnose twitching with controlled comparisons](../../../01%20Cutscenes/Studio%20Mastery/Cinematics%20and%20R6%20Combat/13%20Diagnose%20twitching%20with%20controlled%20comparisons.md), [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (Spider197 smoothing lesson).
- [Roblox Motor6D](https://create.roblox.com/docs/reference/engine/classes/Motor6D.md): Animator overwrites Transform each frame.
- [Roblox AnimationTrack](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack): default fade 0.1 and AdjustSpeed.
- [Roblox Animation Editor](https://create.roblox.com/docs/animation/editor): priority levels.
- Community leads: [first punch](https://devforum.roblox.com/t/starting-my-animating-journey-1/998241) (Back/Elastic erratic wind-up).

## Evidence limits and next exercise

T9's replication behaviour for SMASH's client-side pose pipeline was not verified. **Exercise:** pick the most-complained-about cutscene. Run T1–T10 in order, with one capture per check, and record which branch first explains the visible twitch interval.

Related: [Index](INDEX.md) · [Numerical checks](34%20Numerical%20motion%20checks%20for%20keyframe%20data.md) · [Layering](30%20Layering%20priorities%20weights%20and%20fades.md) · [Easing and spacing](10%20Easing%20and%20spacing%20that%20stop%20limb%20twitch.md) · [Prompt pack](P1%20Claude%20R6%20combat%20animation%20prompt%20pack.md)
