---
title: "R6 effort - weight and support before spline polish"
date: 2026-10-26
tags: [r6, animation, principles, blender, eclipse]
evidence: sampled-review-and-original-production-guidance
session: 035
---

# R6 effort - weight and support before spline polish

## Primary teaching and the adaptation boundary

Wayne Gilbert's [Animation Mentor article on believable weight](https://www.animationmentor.com/blog/how-to-create-believable-weight-in-animation/) explains weight through opposing forces, balance, timing and consistent character strength. Joseph White's [pushing and pulling tutorial](https://www.animationmentor.com/blog/tutorial-animating-pushing-and-pulling-motions/) emphasizes reference, thumbnails, object resistance, blocking and contact-aware cleanup. The latter discusses a Maya workflow including FK/IK choices. These are primary teaching sources, read as text here; the embedded videos were not watched. Their software controls must not be relabeled as verified Eclipse controls.

## A small test that exposes weak animation

Create a six-second rehearsal in which a neutral R6 character tries to push a heavy crate, fails once, changes stance and succeeds. This is an original exercise, not a prescription to change the live game's movement. Use a simple proxy crate and the approved rigid character. Keep the camera fixed for the first review. The point is to make effort visible without hair movement, face animation, screen shake, sound or a complicated environment rescuing the result.

Write the force story before adding keys. During the first attempt, the hands meet the object, the body loads and the crate remains still. The actor then disengages enough to change support rather than magically replanting both feet under a fixed torso. The second attempt establishes a different body angle, and crate movement begins only after that effort has become legible. When movement starts, the character must keep up with the object. An arm stretching through space while the body stays behind is not a solution on a rigid R6 rig.

Declare four states: approach without contact, contact before motion, supported object motion, and release. Record which foot supports each interval. A hand-to-crate relation can be maintained through a measured target transform even if the authoring tool has no suitable IK control. Do not assume an IK system exists because another program's tutorial uses one. On the R6 export, there must be no invented elbow, knee, curved forearm or body-scale deformation.

## Exaggeration with a physical explanation

The failed attempt and successful attempt should differ in a way the audience can see. Increase the torso lean, shorten the stance or change the timing of the load according to the intended character. Do not simply amplify every rotation. A powerful character may require less visible strain, but the object still needs a reason to accelerate and a coherent relationship to the hands. A heavy object does not become heavy solely because its movement is slow; support and reaction must agree with the intended resistance.

Review the twelve principles using the contact checklist in study 150. For this exercise, anticipation is the preparatory load, staging is a readable hand/object silhouette, and follow-through is the body catching up when the crate begins moving. Squash-and-stretch is expressed through pose compression and extension without changing rigid dimensions. Timing and spacing should distinguish effort from travel. Secondary action comes last. If a head shake suggests frustration, keep it small enough that it does not obscure the stance adjustment.

## Eclipse and Blender handoff

Author the simplest successful take in Eclipse first. Use Blender only when it solves a demonstrated need, such as reference alignment or a controlled export experiment. Before transferring the whole take, send a calibration pose and a brief movement sample. Compare axes, units, frame rate, joint orientation and root motion on the returned R6 rig. Save the neutral pose and a known contact pose as separate checkpoints. A correct preview in Blender does not prove the Roblox result has the same timing or pivot relationships.

Avoid polishing curves before validating support. Record hand/object distance, planted-foot drift and crate velocity at the contact transitions. Inspect cumulative drift as well as one-frame drift. Test the native result at multiple frame rates and distinguish animation time from physics ownership. These are planned measurements; this research session performed no engine test. Give Claude the smallest failing interval and the expected contact relation instead of asking it to regenerate the entire six seconds blindly.

## Related production work

[151 Yippy effect families - spatial energy without hiding the action](151%20Yippy%20effect%20families%20-%20spatial%20energy%20without%20hiding%20the%20action.md) · [153 Onulikhon - reaction shots and readable threats in dark scenes](153%20Onulikhon%20-%20reaction%20shots%20and%20readable%20threats%20in%20dark%20scenes.md) · [150 Tower Fall - R6 impact holds and a readable lift](150%20Tower%20Fall%20-%20R6%20impact%20holds%20and%20a%20readable%20lift.md) · [156 Cinematic effect budgets - preserve the event at lower quality](156%20Cinematic%20effect%20budgets%20-%20preserve%20the%20event%20at%20lower%20quality.md)

[Session035 register](../Reference%20review%20register%20035.md) · [Current owner preferences](../../99%20Vault%20Administration/Rules/Owner%20preferences.md).
