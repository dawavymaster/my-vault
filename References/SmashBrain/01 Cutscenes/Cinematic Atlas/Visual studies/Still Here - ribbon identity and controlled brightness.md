---
title: "Still Here - ribbon identity and controlled brightness"
tags: [research, visual-study, vfx, cinematography]
date: 2026-10-16
evidence: sampled-frames
implementation_tested: false
---

# Still Here - ribbon identity and controlled brightness

## Evidence and limits

Eighteen overview timestamps were inspected, plus twelve samples from 81.00 through 86.50 seconds at half-second intervals. The timestamp sets overlap at 83 seconds, so they are twenty-nine unique samples rather than thirty. These are sampled visual observations, not continuous viewing or audio analysis. Character names and lore are unnecessary for the technical observations here; the discussion uses visible roles to avoid attaching an unverified identity to a costume.

## The visible construction

At 10 seconds, the image looks down onto a pale clearing surrounded by dark trees, with bodies and a central figure distributed across the ground. The clearing is a large quiet shape against which individual silhouettes can be located. At 24 seconds, wrapped boots occupy the foreground while a brighter distant region lies behind them. This contrast between intimate material detail and an established ground plane gives the later spectacle a human scale reference.

At 70 seconds, a winged figure is seen almost frontally with a broad red membrane silhouette and a weapon projecting to the left. Sunlight breaks through the cloudy sky near one wing, while the torso stays substantially darker. The figure's scale is communicated by low framing, wing span, ground relationship and surrounding landscape. Merely enlarging a model would not reproduce that combination of cues.

The targeted sequence begins with a purple-haired caster against timber architecture. Between 81.00 and 82.00 seconds, the eyes and hand region become bright purple while the shoulder and clothing shapes remain visible. At 82.50, the view is filled by rising violet strands. At 83.00, the strands curve into a large open hook against clouds. At 83.50, the energy is stretched into a horizontal braided shape with darker gaps inside it. At 84.00, the energy spans toward the winged figure; the following samples show a localized purple construction around an arm, while the chest retains a separate orange-red glow.

This short set establishes several visual states: local charge, large curved extension, elongated connection and localized contact. It does not establish the precise frames of attachment or all changes in curvature between the samples. At 85.50 and 86.00, the head and upper torso of the winged figure occupy much of the frame. The purple detail remains away from the face, so the expression and the chest's warm accent retain priority.

Other overview samples show the brightness range available to the film. At 97 seconds, a broad golden-white flash fills most of the image. At 141 seconds, a thin arrow is isolated against a very dark field. At 177 seconds, an icy light shape sits within a circular opening framed by dark branches. At 228 seconds, a bright horizontal projectile lies close to a face in profile. These are different compositions, and their spacing in a contact sheet must not be mistaken for the rhythm of the edit.

## Design deductions

The ribbon works because it has an internal hierarchy. A broad directional body carries the motion; narrower luminous strands supply complexity without replacing the main path. A generic spray of purple particles would lose that connected structure. The large hook at 83 seconds is especially useful as a silhouette test: one can describe its turn even without knowing the fictional power. That quality should survive any reduction in fine detail.

The warm chest and cool ribbon are assigned separate visual responsibilities. One reads as part of the receiving figure's body, the other as an external intervention. In a SMASH effect, this separation can be strengthened through different motion as well as color. A stable internal glow and a moving external ribbon remain distinguishable when saturation is reduced. If both flicker at the same frequency and occupy the same area, they compete rather than clarify.

The extreme white flash is a reference for a carefully bounded cinematic event, not a recommendation to maximize brightness throughout a move. Its informational cost is obvious even in a still: terrain and figures become hard to inspect. Any adaptation should reserve such an event for a moment where the audience already understands the attack direction and where visibility returns promptly. A live arena needs a stricter budget because unrelated opponents and threats remain important.

## Original Blender and AI experiment

Build a simple ribbon path with an explicit start and end, then test four width profiles along its length. Keep the path and camera constant. Compare a uniform strip, a tapered strip, a double-lobed strip and a thin central strip with secondary strands. The useful question is which profile communicates direction at the expected gameplay distance, not which contains the most geometry.

Animate the large path first. Only after its turn is clear should secondary oscillation be added. A secondary strand can lag the main turn without moving the origin away from the caster's hand. Use a deterministic seed and record the spatial envelope so a regenerated candidate can be compared fairly. If a procedural construction cannot reproduce the same basic silhouette twice, it is premature to spend time on subtle color variation.

Ask an AI authoring assistant for a manifest with separate fields for trajectory, width over length, width over time, emissive response, attachment frame and cleanup deadline. Require it to describe which fields change gameplay meaning and which only change appearance. In this research prototype, none should change gameplay state. A rendered movie of a successful ribbon is not evidence that the manifest has been translated into a working Roblox effect.

For the runtime representation, compare a small curve-driven mesh study with a beam-based approximation only after checking current engine capabilities. Do not assume the film's effect is meshless or infer its renderer from appearance. The observable target is a continuous curved silhouette with controlled gaps; several technical methods may approximate it, each with different limitations when viewed edge-on or when the endpoints move rapidly.

## Review questions and next pass

Can a viewer identify the origin, direction and destination before seeing the brightest frame? Does the effect keep its identity over a bright sky? Does the receiving figure remain readable when the ribbon crosses the body? Does the shape recover after a rapid endpoint change? Do lower detail settings preserve the broad curve rather than leave only random sparks? Each question asks for a visible result and can be answered with comparison captures.

Any SMASH adaptation involving restraint belongs under the G-only rule. The localized arm energy is useful visual inspiration but does not permit immobilizing ordinary targets. The next research pass should inspect the 82–85 second region at denser intervals, including its exact cuts, and compare it with a second ribbon reference. The present note supports design choices and test planning; it does not certify frame-perfect motion, a production shader or an implemented gameplay effect.

## Source and local evidence

- [Official source page](https://www.leagueoflegends.com/en-us/news/tags/season-2024/) · [Video](https://www.youtube.com/watch?v=ZHhqwBwmRkI)
- [Saved reference video](../../../90%20Research%20Archive/Campaigns/Cinematic%20VFX%20Atlas%202026-10-15/Media/ZHhqwBwmRkI.mp4)
- [contact-1](../../../90%20Research%20Archive/Campaigns/Cinematic%20VFX%20Atlas%202026-10-15/Frames/ZHhqwBwmRkI/contact-1.jpg)
- [contact-2](../../../90%20Research%20Archive/Campaigns/Cinematic%20VFX%20Atlas%202026-10-15/Frames/ZHhqwBwmRkI/contact-2.jpg)
- [Targeted interval contact sheet](../../../90%20Research%20Archive/Campaigns/Cinematic%20VFX%20Atlas%202026-10-15/Frames/ZHhqwBwmRkI/targeted-1.jpg)

## Related production questions

[Visual studies index](INDEX.md)

- [Beam tangents and moving endpoint stability](../../../03%20VFX/Development%20Studies/VFX%20production/Beam%20tangents%20and%20moving%20endpoint%20stability.md)
- [Concurrent effects and palette collision](../../../03%20VFX/Development%20Studies/VFX%20production/Concurrent%20effects%20and%20palette%20collision.md)
- [Selling large scale with stable spatial anchors](../../Development%20Studies/Cinematography/Selling%20large%20scale%20with%20stable%20spatial%20anchors.md)

