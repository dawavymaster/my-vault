---
title: Lightning and green energy showcase design
tags: [research, vfx, showcases, lightning, tiktok]
date: 2026-10-15
---

# Lightning and green energy showcase design

Related: [Research index](../INDEX.md) · [Showcase contrast](Showcase%20contrast%20and%20combat%20readability.md) · [VFX pipeline](../../../../03%20VFX/SMASH%20Production/VFX%20pipeline.md)

## Two useful finished results

These references are valuable because they present completed-looking effects rather than only tool interfaces or verbal instructions. They answer questions about visible hierarchy and composition. They do not identify the original emitter settings, mesh count, scripts, GPU cost or hidden production workflow. Any reconstruction recipe below is an original hypothesis to test, not a recovered implementation.

Velcrawl's [Lightning Strike Roblox VFX](https://www.youtube.com/watch?v=mfrU-Fu1N3s) is a short Studio preview. [Video](../Media/Tutorials/mfrU-Fu1N3s.mp4), [overview](../Evidence/mfrU-Fu1N3s-s3-overview-sheet.jpg), [closer samples](../Evidence/mfrU-Fu1N3s-s3-burst-sheet.jpg). Sixteen overview images and sixteen samples from 0.4–1.45 seconds were inspected. A dark cloud sits above a tiled floor. At 0.68 seconds, a blue ring-like glow appears around the cloud; at 0.75 seconds, a strong white-blue ground burst is visible. Subsequent samples show a curved bright shell, thin streaks, branching marks, scattered points and gray haze. By 1.45 seconds, the brightest area has contracted toward a dark ground mark. The overview shows similar presentations around 4.06 and 7.19 seconds. Sampling does not prove their exact repetition interval or that every occurrence uses identical parameters.

VysVFX's [my vfx showcase](https://www.tiktok.com/@vysdev/video/7690338692728147222) was downloaded through TikTok's native video control. [Video](../Media/TikTok/7690338692728147222.mp4), [samples](../Evidence/7690338692728147222-s3-overview-sheet.jpg). Sixteen overview images were inspected. Early samples show a small dark avatar amid green light, pointed lateral streaks and broad ground patterns. At 3.178 seconds, dark fragments sit against a dense green burst and curved bands. At 4.087 seconds the avatar silhouette remains readable near the bright center; 4.995 seconds is largely diagonal green streaking. The 5.903–8.627 samples show a compact bright form with curved loops against darker space. At 9.535 and 10.443 seconds, a tall green column meets a broad ground pattern. The final four samples are TikTok end cards, not additional effect poses. Studio chrome and watermarks remain visible. No continuous playback or sound analysis is claimed.

## Lightning: create contrast in time

An original SMASH lightning brief should distinguish a warning from the actual strike and the aftermath. First choose the power's meaning. Is this a precision bolt, an area storm, a charged weapon discharge or an incidental electrical accent? Give each a different hierarchy. A precision strike needs a clear point. A storm needs a readable region and sequence. An electrical punch needs the fist and target contact to remain understandable. The same cloud, pillar and ground scar should not be mandatory for every use.

For a proposed precision effect, begin with a restrained source cue. Use a small amount of directional activity to imply energy arriving from above. Keep the target indication stable enough to read while any atmospheric wisps move. At contact, allow one dominant value peak rather than several equally intense layers competing for attention. Immediately afterward, reduce the area occupied by opaque-looking brightness. Residual branches can suggest lingering power without resembling another active strike.

Separate layers by their job: source, path, contact, displacement and residue. This is an authoring model, not a demand for five separate emitters. One well-designed texture may perform several jobs; a complicated effect may require more. The number of components is less important than whether the viewer can identify the main event. Start with the smallest combination that explains the attack. Add a layer only when it contributes a distinct function visible at normal gameplay distance.

Use proposed timings as tunable hypotheses, not values copied from the reference. For an initial cosmetic prototype, one might make the main brightness peak substantially shorter than the total residue, then compare several versions in a duel. The gameplay strike time must remain tied to the authorized combat event. Do not stretch the actual damage window merely to match a prettier dissolve. For non-G lightning, a sharp pose accent must not become a hidden stun.

## Green energy: scale through shape and composition

A monochromatic effect can feel layered when its shapes perform different jobs. Build a vocabulary of compact core, wide radial gesture, thin orbiting line, sparse fragments and vertical release. Reserve the broadest form for the strongest beat. If the entire screen is already filled at the beginning, later escalation has nowhere to go. Leave a quieter interval or region so the next expansion is perceptible.

For SMASH, decide whether this language belongs to hard-light construction, a supernatural aura, an energy eruption or another specific power. The VysVFX clip does not identify a Green Lantern character, so it must not become a canon source for Lantern behavior. It can inspire contrast and scale. Lantern-specific construction should still be grounded in the chosen character's own footage, comics or established game kit.

A hard-light interpretation could use precise edges and deliberate assembly. A supernatural eruption could use irregular fragments and unstable contours. Both may be green, but color alone should not define them. Choose a characteristic beginning and ending: a construct can lock into a stable shape and dissolve along its structure; a surge can burst, scatter and fade. Those differences can preserve roster identity even when several heroes share similar hues.

Camera treatment needs the same discipline. A distant view can demonstrate how much space an effect occupies. A close view can reveal the caster's effort. A moving view can connect the two, but it must preserve orientation. Do not infer an exact orbital path from isolated screenshots. For future animation, block a simple camera route around a readable action axis and compare it with a static view before adding aggressive roll or focal changes.

## Non-mesh possibilities without pretending to know the source

Many useful visual jobs can be attempted without building a new mesh: a textured particle for a spark, a short trail for a moving tip, a beam for a controlled path, a UI accent for a local confirmation or a light for a brief environmental response. These are proposed Roblox techniques, not claims that either creator used them. Select a technique based on the required silhouette and viewpoint rather than treating non-mesh as a badge of quality.

A billboard can efficiently suggest a radial burst from a narrow range of views, yet look wrong when inspected from the side. A beam can communicate a directed arc yet require careful attachment motion to avoid mechanical-looking bends. A trail can record movement but cannot repair an incorrect hand path. A mesh may be justified when a shape must hold a clear three-dimensional profile through an orbit. Avoid forcing a two-dimensional representation to solve a problem that depends on volume.

Roblox documents particle color and transparency as lifetime sequences, along with properties affecting inherited velocity and time scaling. Those controls support temporal design, but do not supply a finished effect automatically. [ParticleEmitter API](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter). Use the official API to confirm behavior when implementing; these notes do not validate a particular runtime script.

## The background is part of the effect

Test the candidate against both Metropolis daylight and Gotham darkness. A glow that is distinct in a dark Studio test may lose its outer shape against pale stone. Increasing brightness until everything becomes white is a poor substitute for a clear contour. Consider a stronger silhouette, reduced overlap or a more selective accent. Conversely, a dark residue may disappear on asphalt; that may be acceptable if it is merely aftermath, but not if it marks continuing danger.

Keep the effect's connection to the floor convincing. The visual center should align with the intended hit location, and particles should not appear to originate below an unrelated surface. Check stairs, slopes and wall-adjacent contacts. A circular ground element should not float across a doorway or paint through a wall unless the power explicitly calls for that appearance. These are future test cases, not defects observed in the downloaded clips.

## Production review card

For each proposed effect, record the dominant shape, its gameplay meaning, the maximum intended viewing distance, the worst background, the source of the timing event and the cleanup behavior. Capture the same action with secondary layers disabled. If the stripped version is unreadable, decorative density will not reliably repair it. Then restore only layers that add scale, identity or useful feedback.

The acceptance question is not simply whether the effect looks expensive. It is whether players understand its direction, center and end while still enjoying the spectacle. Measure actual performance during a representative overlap; neither a short video nor an impressive screenshot proves optimization. The downloaded references remain study material, with attribution and evidence scope preserved.
