---
title: "06 Graphic charge and prop-driven fight studies"
tags: [cutscenes, vfx, r6, props, visual-study]
date: 2026-10-26
status: research-and-original-guidance
implementation: false
---

# 06 Graphic charge and prop-driven fight studies

## Two different finished-result references

This study compares sampled images from Buapepo's [ANNIHILATION](https://www.youtube.com/watch?v=TadjsN6zvq8) and [CESUS'S RAMPAGE](https://www.youtube.com/watch?v=m0QF-h-vYLw). Both files were already present in the vault and were reused. Each received12 overview targets plus16 targeted targets in this session. ANNIHILATION was sampled densely from27–34seconds; CESUS from4–10seconds. No continuous viewing or audio analysis was performed. [ANNIHILATION detail](../Study%20Frames/2026-10-26/TadjsN6zvq8-detail.jpg), [CESUS detail](../Study%20Frames/2026-10-26/m0QF-h-vYLw-detail.jpg).

## Graphic charge: visible hierarchy

ANNIHILATION's selected frames use a near-black ground and bright red tree symbols, with a dark blue-purple fighter and a saturated red-pink opponent. At27.0and27.467the dark figure leans over a sharp pink crown-like shape. At27.933and28.4the view is closer to its pale face and closed-eye expression. At28.867the red opponent raises an arm. At29.333a white circular center appears at the extended hand;29.8and30.267expand that center into a bright star-like burst with long spokes.

The source then returns attention to the dark figure at30.733,31.2and31.667. At32.133a large cyan triangular outline occupies the foreground near the figure. At32.6the opponent's hand center is visible again;33.067and33.533show a wide pink beam extending rightward with white central brightness and scattered fragments. At34.0the cyan triangle returns to prominence. This sampled progression supports a charge, response, release and defense interpretation; exact shot boundaries remain unmeasured.

For reconstruction, define a brightness hierarchy rather than simply making every pink layer emissive. The white core is a focal event, the pink body gives color and direction, and fragments give local complexity. The opponent's pose and the receiving figure's response must remain distinguishable from the red environment. If a candidate copies the palette but removes the quiet face beat, it loses part of the anticipation structure.

The triangle is a useful shape contrast to the circular core and spoke-like burst. A proposed nonmesh adaptation could use three Beam edges with a controlled plane and separate brief corner accents. That is not evidence of the original implementation. Confirm visibility from the chosen camera and avoid giving the triangle uncontrolled thickness or depth that changes its graphic role. Match the negative space inside the triangle as carefully as its bright edges.

## Prop-driven combat: visible relationship

CESUS presents a bright architectural arena with tall columns and a large dark weapon. At4.0–4.8a blue-and-yellow fighter faces the camera in a close grouping. At5.2the pale-and-blue actor is airborne with the dark prop raised diagonally. At5.6the weapon has a strong near-vertical line and the actor leans over a low support arrangement. At6.0its body is diagonal, with weapon and torso forming a connected shape. At6.4and6.8the prop sweeps low across the foreground while a distant blue-yellow opponent remains visible.

At7.2the opponent is airborne and the nearer actor holds a planted-looking low pose. At7.6the weapon extends across the image toward the airborne figure, with dark trailing shapes around the prop. At8.0the same broad line remains part of the silhouette. At8.4the viewpoint changes to a close low image of the blue-yellow actor. At8.8–10.0a yellow block character enters the foreground, changing who dominates the scene. The study cannot infer exact grip constraints or contact forces from these sampled views.

## Original implementation exercise

Create a physical prop with a declared grip transform. At each decisive pose verify the hand-to-prop relationship before adjusting the camera. The prop's tip path and the actor's root path should reinforce the same intended force. A visually impressive sweep can fail if the weapon appears to rotate from a point outside the hands or if the torso remains upright while the prop implies a heavy low arc.

Keep the weapon and cosmetic trail as different objects with different responsibilities. The weapon establishes shape and contact. The trail emphasizes its recent path. If the trail is removed, the action must still read. If the weapon is removed for a diagnostic, the trail should reveal a coherent arc rather than a dense scribble. Tune trail lifetime to the action interval and clear pooled trails before reusing attachment pairs.

Both references use foreground changes to redirect attention. A successful reconstruction needs an ordered attention plan, not a maximum-effects plan. The sparse frames establish strong compositional landmarks; continuous playback and source audio remain required before claiming matched rhythm or fluidity.

Related: [Frigid Rush layer plan](03%20Frigid%20Rush%20-%20contact%20and%20effect%20phases.md), [Reconstruction prompt](07%20Claude%20reconstruction%20production%20brief.md), [R6 hub](../../02%20R6%20Animation/INDEX.md).
