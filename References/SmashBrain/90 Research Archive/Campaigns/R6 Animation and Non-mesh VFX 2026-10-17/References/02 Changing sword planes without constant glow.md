---
title: "Changing sword planes without constant glow"
tags: [references, r6, animation, visual-study]
date: 2026-10-17
status: sampled-visual-study
implementation: false
---

# Changing sword planes without constant glow

Related: [Reference index](INDEX.md) · [Production directive](../../../../02%20R6%20Animation/R6%20Production/Prompts/Claude%20R6%20animation%20production%20directive.md)

## Evidence receipt

Creator: hazu. [Roblox Studio — Sword Combat](https://www.youtube.com/watch?v=iaJYQaKK5vU), [local video](Media/iaJYQaKK5vU/reference.mp4), [overview](Frames/iaJYQaKK5vU/overview.jpg), [attack detail](Frames/iaJYQaKK5vU/arc.jpg). Download metadata: 1920 × 1080, reported 60 fps, approximately 11 seconds. Inspected 32 distinct requested source times. Status: sampled visual review, with no continuous viewing, audio review or source-project inspection. The visible body has block-like limbs; exact internal joint topology remains unknown.

## What the samples show

The red sword contrasts with the black-and-white character and a blue grid environment. At 1.65 seconds the weapon points upward; successive detail samples show a pale yellow crescent forming above and beside the figure, then clearing. Around 2.45–2.75 seconds a broader curved streak spans a lower, more horizontal-looking plane. At 2.85–3.15 the glow is absent while the sword remains visible in changing recovery positions. The observer view stays broadly similar through this excerpt. The source carries a visible demonstration notice. The samples support these discrete pose and composition observations, not a measurement of speed continuity or a confirmed Trail/mesh implementation.

## Original adaptation for SMASH

Use this reference to study attack-plane differentiation. A rigid R6 fighter can communicate a vertical cut and a horizontal cut through whole-arm direction, torso yaw, root level and weapon placement. More elbow-like articulation is not required to make the two intentions distinct. The first exercise is a two-pose comparison at actual gameplay scale: can a viewer identify the preparation for each attack with the trail disabled? If both poses collapse into the same mass from the chosen camera, move the arm or adjust the torso silhouette before animating more intermediate keys.

Then construct the connecting movement. A new direction needs a credible redirection of the weapon and body; it should not arise from swapping the blade position at a cut. Draw the tip trajectory in a stable diagnostic view. Identify the brief interval where the first action ends and the second begins. Decide whether the body pivots, steps or remains grounded. Match the root movement to that choice. A planted leg may permit an intentional pivot around a stated support point, but calling all rotation “foot lock” conceals the actual contact design.

Use a small non-mesh prototype to test the visual responsibility of the crescent. Its job can be to reinforce the recent path rather than create the entire apparent attack. Compare a thin, quickly clearing trace with a wider trace. The useful outcome is not whichever is brightest; it is whichever preserves the weapon direction, body silhouette and next guard. A large streak may read well on the empty source grid and fail against a busy arena or another player's effects. Keep brightness and overlap as independently adjustable choices.

The visual distinction between a high crescent and a lower ribbon is a design cue, not a source recipe. Test possible representations from oblique angles. A camera-facing element can vanish or flatten in a different way from a solid arc. A Trail can preserve the weapon's history but also reveal unexpected attachment orientation. A mesh can preserve a designed contour but requires its motion and timing to agree with the blade. Choose from the actual task and record the tradeoff rather than declaring one representation universally superior.

## Review prompt for Claude

“Study the linked 1.65–3.15-second samples. Produce an original rigid-R6 two-plane attack. Name the support change, root path, weapon arc and recovery for each phrase. Use one non-mesh candidate for the directional accent and compare it from front, oblique and gameplay views. Show the unlit silhouette and effects-off body before the final composite. Keep contact timing unchanged unless the task authorizes retiming.”

Reject a result with a permanent glowing ring, an unexplained root jump, a foot that slides for the full second attack, or a review that relies on isolated hero poses. The next study, [compact sword arc](01%20Compact%20sword%20arc%20and%20clean%20recovery.md), provides a useful comparison of a smaller accent against a brighter presentation. The comparison asks which shape supports the action, not which source wins a subjective polish score.
