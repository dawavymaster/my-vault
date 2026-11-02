---
title: "Eyeline targets and headroom during moving close-ups"
tags: [development, art, cinematography]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Eyeline targets and headroom during moving close-ups

Track To aims an object toward a target with a chosen up axis; Damped Track uses a different roll behavior. [Track To](https://docs.blender.org/manual/en/latest/animation/constraints/tracking/track_to.html) and [Damped Track](https://docs.blender.org/manual/en/latest/animation/constraints/tracking/damped_track.html).

A camera aimed at the character root does not necessarily frame the face, eyes or intended point of attention. For SMASH close-ups, create a shot-specific visual target representing what matters: eyes, upper chest, fist or the space between two actors. Animate that target deliberately when the beat changes instead of expecting one root-centered aim to serve the entire sequence.

Allow composition to lead the motion. A hero looking toward an offscreen opponent may need room in that direction, while a looming frontal pose may need controlled headroom and a visible shoulder silhouette. Centering every target exactly can make the camera feel mechanically attached and erase the character's intent. Keep the target offset documented so a later rig-size change does not accidentally reframe the shot.

The failure case is a camera that follows a bobbing root and repeatedly crops the forehead, or a close-up that tracks the face so tightly that a meaningful hand gesture leaves the frame. For future validation, show the target, face bounds and important extremities during the complete shot. Test the supported hero proportions and costume attachments. Review the composition without depth blur first. If the shot only works when the background is hidden, investigate framing and staging before increasing blur.

Related: [Discipline index](INDEX.md) · [Screen direction continuity through an attack exchange](Screen%20direction%20continuity%20through%20an%20attack%20exchange.md) · [Avoiding unintended roll in overhead camera paths](Avoiding%20unintended%20roll%20in%20overhead%20camera%20paths.md) · [Action-safe framing across viewport shapes](Action-safe%20framing%20across%20viewport%20shapes.md)

## Sources and evidence scope

- [Blender Manual - Track To Constraint](https://docs.blender.org/manual/en/latest/animation/constraints/tracking/track_to.html)
- [Blender Manual - Damped Track Constraint](https://docs.blender.org/manual/en/latest/animation/constraints/tracking/damped_track.html)
