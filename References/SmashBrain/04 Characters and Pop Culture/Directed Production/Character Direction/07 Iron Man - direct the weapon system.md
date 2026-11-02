---
title: "Iron Man \u2014 direct the weapon system"
tags: [research, character-direction, iron-man, hard-surface, emitter-ownership]
date: 2026-10-19
status: researched-direction-proposal
implementation: false
---

# Iron Man — direct the weapon system

Related: [Character direction index](INDEX.md) · [Hero record](../../SMASH%20Roster/Iron%20Man.md) · [Hulk contrasting force](04%20Hulk%20-%20land%20somewhere%20meaningful.md) · [Forge installed contract](../../../13%20Tools%20and%20Plugins/Plugin%20Training/Forge%20installed-runtime%20compatibility.md)

## Source boundary

The shared primary source is Marvel Entertainment's March 27, 2024 **Marvel Rivals Official Announcement Trailer**. The [retained file](Media/DA4iVv4MARE.mp4) is shared with the Hulk study rather than downloaded twice. Inspect the [overview](Frames/DA4iVv4MARE-overview.jpg) and [76.5–80-second sheet](Frames/DA4iVv4MARE-iron-detail.jpg). [Official upload](https://www.youtube.com/watch?v=DA4iVv4MARE). Review was sampled stills only, with no audio or continuous-motion claim.

The selected sequence switches from combat to close armor presentation around 77.5–78.5 seconds, then to an elevated Iron Man firing from a red armored silhouette at 79–80 seconds. Palm light, chest shape, shoulder mass and surrounding architecture remain separate visual features. The overview also contains an explicit team-up graphic with Hulk near 36 seconds. That promotional relationship does not establish a SMASH mechanic or justify adding a gamma upgrade. The two character notes use the same source honestly, not as independent corroboration.

## Make technology behave like a designed system

An original Iron Man scene should explain a chain of targeting, weapon selection, firing and correction. Decide which subsystem solves which problem. A palm burst can clear a nearby threat, a missile can take a route around an obstacle, and a chest attack can be a committed finale. Using every weapon simultaneously flattens these differences and leaves no escalation. Technology feels intelligent when its changes answer a visible situation.

Give Tony a moment of evaluation. His head can track a target while a hand prepares; the torso can brace before the larger discharge. The armor should not be a rigid statue with effects pasted on top, but it also should not shake wildly during every small shot. Different weapons need different visible commitments. A small wrist-aligned burst can require modest shoulder response, while a large chest discharge deserves an established brace or a deliberate airborne attitude adjustment.

Flight has its own direction logic. Separate a stable hover, a translational boost, a bank and a braking attitude. The camera can follow, but the suit should provide a visible reason for changes in velocity. If foot jets point backward while the body decelerates in the same direction, either another thrust source is shown or the pose needs revision. Do not call this a physically simulated solution unless forces are actually implemented and tested; at the animatic stage it is a visual-causality requirement.

## Modeling, R6 and effect origin

Model armor as physical costume geometry with clear articulation clearance around rigid R6 shoulders and hips. The design needs recognizable palm, chest and foot emitter locations at gameplay scale. Tiny panel detail that disappears at the intended camera distance cannot compensate for a weak silhouette. Check the profile, back view and arms-up pose before texturing. Bright material accents should support these functional landmarks rather than cover every edge equally.

The target R6 rig has no wrist or elbow articulation. Place the palm emitter so the arm's available rotation can aim it without implying a bent forearm. If the model assumes a hand pose the rig cannot reach, revise the model or choose a compatible action. Physical missiles and armor panels can be meshes. Exhaust, repulsor discharge, sparks, impact glow and shockwaves must use non-mesh effects under the current owner rule.

Build the effect timeline around exact origins and events. A palm burst starts at the palm; a chest beam follows the chest or an explicitly authored aiming mechanism; an impact begins where the shot ends. Separate traveling energy from the hit accent. One giant camera-facing flash makes every weapon look like the same effect. Forge authoring must be reconciled with the installed runtime contract, especially cleanup and event ownership; this note does not assume an unverified direct Eclipse-to-Forge API.

## Forty-five-second weapons exercise

Propose a scene with a protected object behind Iron Man and two distinct approach lanes. Establish both lanes, solve the first with a small shot, discover that the second has cover, reposition to gain a line, then commit to the final weapon. Let the aftermath show that the protected object remains intact. This creates direction and restraint without inventing a large new story. Allocate time to each discovery and transition, not only the weapon discharges.

Review a version with emitter markers and no effects. Ask whether the firing line intersects the intended destination, whether the body is prepared before the discharge, whether missiles clear the armor, and whether the last recoil resolves before control returns. Then compare the final effect pass from both shooter and target directions. What breaks identity is generic spellcasting, a chest beam emitted from the camera, armor intersecting itself during routine poses, or all weapons firing without tactical purpose. The result here is a proposed production exercise with inspected reference frames; no model, animation or effect has been implemented by this note.
