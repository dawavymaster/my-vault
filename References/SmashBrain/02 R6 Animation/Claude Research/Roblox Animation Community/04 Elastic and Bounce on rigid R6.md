---
title: "Elastic and Bounce on rigid R6"
tags: [research, animation, roblox, easing, track-h, claude-campaign]
date: 2026-10-25
---

# Elastic and Bounce on rigid R6

**Purpose:** record what the community does with the overshooting styles, and set hard limits so they add "elasticity" without twitch.

## Mechanism (own words)

The native editor offers Elastic ("rubber band") and Bounce ("bouncy end"). Both reverse direction more than once inside a single segment. Moon Animator offers more overshooting styles, Back among them. In the Curve Editor, Bounce and Elastic are not interpolation modes at all. You select two or more keys and choose **Generate Curve → Bounce/Elastic → In/Out/InOut**, which writes extra keys that imitate the curve.

Community usage seen:
- A 2024 critique (2792567) suggests Bounce for a prop growing small → big → settled, instead of a one-frame pop.
- Moon's "Wiggler" makes two keys vibrate on a wave. It is the same idea as Elastic, under manual control (DevForum 476330).
- Track A recorded a critique blaming Back easing for an erratic wind-up.

On a rigid R6 limb, each reversal is a whole block changing direction. The eye reads it as a glitch unless the amplitude is tiny and the reversal is clearly a settle.

## Hard limits for SMASH

| Channel | Elastic/Bounce allowed? | Limit |
|---|---|---|
| Root/torso height on a heavy landing | Elastic Out, once | ≤0.05 stud amplitude, one settle |
| Cape, hair accessory, growing prop | Bounce or Elastic | Props and cloth only, never limbs |
| Limb strikes and guards | No | Write overshoot as one explicit key 3-4 frames after contact |
| Camera | Use a spring or trauma shake ([A06](../R6%20Combat%20Animation/06%20Camera%20shake%20with%20a%20trauma%20model.md)) | Not pose easing |

The owner's "elasticity" request (Haymaker, 2026-10-25) means successive breaking, coil and unwind, not an Elastic enum on the arm. Translate the word before choosing a style.

## Failure checklist

- [ ] Elastic or Bounce on a shoulder or hip key.
- [ ] An "elastic" request implemented as an easing enum instead of overlap and follow-through.
- [ ] A generated Bounce curve left with its added keys unreviewed.
- [ ] Root settle amplitude above 0.05 stud.

## Sources and what was read

- Roblox Animation Editor: https://create.roblox.com/docs/animation/editor. Read (style list).
- Roblox Curve Editor: https://create.roblox.com/docs/animation/curve-editor. Read (Generate Curve section).
- DevForum (lead): "How does my animation look?", https://devforum.roblox.com/t/2792567. Read.
- DevForum (lead): Moon Animator 2 unofficial guide, https://devforum.roblox.com/t/476330. Read (Wiggler).

## Evidence limits

No amplitude was measured. The 0.05-stud limit is carried over from Track A as a proposal.

## Next exercise

Key a landing with and without a 0.04-stud Elastic Out root settle. Review at normal speed and at 0.25× to see whether the settle reads as weight or as jitter.

Related: [Track H index](INDEX.md) · [Constant easing](03%20Constant%20easing%20for%20holds%20snaps%20and%20low-fps%20style.md) · [A24 squash and stretch](../R6%20Combat%20Animation/24%20Squash%20and%20stretch%20without%20scale.md)
