---
title: Preserve anime timing through curve representation changes
date: 2026-10-17
tags: [animation, anime, curves, timing]
status: researched-production-guidance
implementation: false
---

# Preserve anime timing through curve representation changes

## Evidence and the question

Why can converting a clean pose sequence into another curve format make an anime strike look twitchy or weak? The keyed poses can remain similar while the motion between them changes. This note proposes a representation-aware timing review. It does not claim that any source clip was played or converted during research.

Parraing’s April 27, 2022 [Curve Editor announcement](https://devforum.roblox.com/t/new-animation-curve-editor-fine-grain-control-of-animations/1770367), updated through July 2022, distinguishes quaternion orientation tracks from independent Euler channels and warns that conversion can alter between-key motion. It documents constant, linear, and cubic segments. The historical UI instructions are not assumed to match every current Studio build. Blender’s [F-Curve properties manual](https://docs.blender.org/manual/en/3.2/editors/graph_editor/fcurves/properties.html) provides the older documented mathematical distinction between constant, linear, and Bézier interpolation; it is used here for that stable concept, not current interface placement.

## Write a performance timing sheet

Original production guidance: describe the attack in meaningful beats before choosing interpolation. Identify the readable anticipation, directional commitment, contact statement, follow-through, and recovery. For each beat, describe what the viewer must understand: the direction of force, the source of weight, the target of attention, or the opening left afterward. These intentions are more useful than telling Claude to make every channel smooth.

Separate hold, transition, and settle intervals. A deliberate pose hold can support an anime performance when the next change is staged clearly. A random one-frame reversal inside an arm arc usually reads as noise. The distinction comes from the performance plan and reference evidence, not from an absolute rule that all discontinuities are bad. Annotate intended discontinuities so an automated cleanup pass does not erase them.

Use one coherent timing clock for the body. Secondary motion can lag deliberately, but its delay should relate to the action’s force and recovery. Avoid independently randomizing shoulder, head, and leg key spacing in the hope of creating energy. On classic R6, each rigid segment carries a large portion of the silhouette; an unmotivated small change can read as the whole limb twitching.

## Inspect the interval, not only its endpoints

For each high-risk transition, sample a beginning, intermediate positions, and the destination. Focus on a fast torso turn, a shoulder crossing the body, a half-turn orientation, and a contact release. Compare the world-space path of the visible surface and its camera-space silhouette. A clean bone rotation graph does not guarantee an unobstructed attack silhouette.

When changing from quaternion to Euler representation, preserve an untouched source and label the converted copy. Check whether the angular path took the intended direction and whether the motion accelerates through a singular orientation. Do not “fix” a rotation merely by choosing the numerically smallest angle. A full spin may intentionally traverse a longer path than the shortest orientation interpolation would suggest.

Use actual geometry witnesses. For a rigid R6 punch, inspect a point near the end of the arm, the shoulder connection, and the torso silhouette. There is no independent wrist curve to absorb the discrepancy. If the end of the arm cuts through the chest, revise the whole arm arc or torso staging. A burst of non-mesh particles may emphasize contact but must not serve as evidence that the underlying body path is correct.

## Distinguish stylization from display-rate artifacts

An authored held pose and a low-frame-rate playback are not the same thing. The held pose has intentional timing; irregular display delivery can skip or unevenly present that timing. Review the same clip at its intended speed and at slower diagnostic playback. Slow playback reveals unwanted reversals, but final acceptance must also consider the normal-speed impression.

Do not create a low-frame-rate effect by running the entire character controller on occasional arbitrary waits. If limited animation is desired, encode the body’s pose rhythm deliberately while keeping the surrounding gameplay and camera responsive according to their own contracts. The precise implementation needs testing against the current engine. This note does not prescribe a universal sampling rate or guarantee identical presentation on every display.

Retiming requires rechecking semantic events. A strike pose moved earlier can leave a sound, trail, or effect birth behind. Keep the timing sheet and event map together, but preserve the distinction between visual cues and gameplay authorization. An animation marker is a presentation cue unless the existing authority design explicitly uses it otherwise. Do not make damage valid merely because a local marker fired.

## Claude production directive and acceptance

Claude should name the intended visual rhythm and show the source-to-converted comparison at the intervals most likely to fail. Negative prompt: do not add easing to every key by habit; do not call all pose holds jitter; do not hide a rotation discontinuity under camera shake; do not improve an anime strike by making the whole body equally fluid. Preserve contrast between preparation, release, and recovery.

Acceptance requires the converted animation to retain intended angular direction, contact timing, and silhouette at normal speed. Record where the converted result differs and whether that difference was artistically accepted or technically unresolved. A key count is not a quality score. A source still can support a pose comparison but cannot prove timing, acceleration, or settling; those claims require actual continuous playback. The proposed review should preserve approved locomotion and leave unrelated game behavior untouched.

## Related

- [Editor/runtime provenance](10%20Separate%20editor%20preview%20changes%20from%20runtime%20regressions.md)
- [Blender export artifacts](05%20Separate%20Blender%20control%20rigs%20from%20the%20exported%20R6%20skeleton.md)
- [Joint blend matrix](04%20Design%20a%20per-joint%20blend%20matrix%20for%20combat.md)
- [Rotation continuity](../../Development%20Studies/Animation%20and%20rigging/Rotation%20continuity%20through%20turns%20and%20spins.md)
- [Semantic retiming](../../Development%20Studies/Animation%20and%20rigging/Retiming%20an%20action%20without%20moving%20its%20meaning.md)
- [Time-based R6 rhythm](../../R6%20Production/Mechanics/06%20Use%20time-based%20rhythm%20without%20smoothing%20away%20impact.md)
