---
title: "Visual study of turn comparisons and pose entry"
tags: [studio-practice, animation, blender, evaluation]
date: 2026-10-24
status: applied-research-and-bounded-tests
---

# Visual study of turn comparisons and pose entry

Related: [Track index](INDEX.md) · [Turns and deceleration](../Animation%20Studio%20Methods/04%20Turns%20and%20deceleration%20as%20body%20decisions.md) · [Pose compatibility](../Animation%20Studio%20Methods/03%20Entry%20and%20exit%20pose%20compatibility.md)

This is a bounded visual study, not an implementation of either studio's motion system. It combines selected stills from two primary sources with original SMASH exercises. The point is to improve the evidence Claude gathers before changing a turn or a transition, rather than copying the appearance of a successful final shot without understanding its entry conditions.

## Recorded source review

Naughty Dog's [GDC 2021 publication](https://www.naughtydog.com/blog/naughty_dog_at_gdc_2021) supplies two short cornering clips in slides 61 and 62. Six frames from each were inspected across their 5.11- and 6.21-second durations. Both show a character traversing a simple gridded environment from an elevated view. The second includes additional visible diagnostic markings. The stills expose position and facing at sampled times; the unequal durations and sparse samples do not establish a controlled speed comparison or prove superior fluidity.

![Corner clip A samples](../../../90%20Research%20Archive/Campaigns/Studio%20Practice%20Expansion%202026-10-24/Media/ND-Slide-61-samples.jpg)

![Corner clip B samples](../../../90%20Research%20Archive/Campaigns/Studio%20Practice%20Expansion%202026-10-24/Media/ND-Slide-62-samples.jpg)

Insomniac's [Concrete Jungle Gym presentation](https://media.gdcvault.com/gdc2019/presentations/Sheahan_Doug_ConcreteJungleGym.pdf) was read in selected text sections and visually inspected at PDF pages 141, 145 and 163. The last shows an inverted Spider-Man pose beside authoring controls. The source discusses selecting compatible swing entries. No embedded motion from this PDF was played. The page image is evidence of a particular pose and authoring context, not the complete transition.

## Original turn exercise

Create two otherwise identical R6 cornering takes. In one, preserve forward speed through the facing change. In the other, author an intentional preparation and recovery appropriate to the character. Keep the same route and camera and annotate support phases. Review normal speed before relying on measurements. The objective is not to declare slowing down always better: a speedster may express a turn through a different contact/trajectory strategy. The action must still read as intentional rather than a root rotating independently of its body.

Use path, body orientation and support witnesses to investigate a complaint. If the root takes the expected route but the body floats through the corner, examine contact and body counteraction. If the body pose is coherent but the movement path snaps, inspect the path owner and transition handoff. If only the camera makes the turn unreadable, verify screen direction and framing without concealing a mechanically wrong take.

## Original entry exercise

Choose a hero action with several possible entry states: standing, turning, airborne and recovering from another move. Define which states are valid and what the current system permits. Then create a source-side comparison of the first moments of the action. A blend can interpolate two transforms while producing a weak or impossible intermediate silhouette. The animator must inspect the actual entrance, not only the destination's strongest key pose.

For a Spider-Man-inspired airborne action, preserve the intended grip, facing and body arc as explicit constraints. R6 translation should use the available rigid torso and limbs; no unseen knees or fingers are assumed. Mark which pose relationship is essential and which can be stylized. Do not change approved gameplay controls to avoid designing a transition. If a necessary entrance is unsupported by the current authoring/runtime contract, record the gap and test a small isolated proof.

## Claude review prompt

Ask Claude to explain what the selected references establish and what they do not. Require its proposed take to include initial conditions, an entry pose, support/attachment changes and a recoverable exit. Request a fixed-view comparison and a clear statement of which differences are intentional. Reject conclusions based on the mere presence of a professional studio's logo, a denser timeline or one spectacular pose. The evidence must address the actual failure being repaired.
