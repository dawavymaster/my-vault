---
title: "Design accessible impact and record quality evidence"
date: 2026-10-16
tags: [vfx, non-mesh, accessibility, photosensitivity, visual-quality, evidence]
status: researched-production-guidance
implementation: false
---

# Design accessible impact and record quality evidence

## Evidence and limits

An effect is not polished if its impact depends on repeatedly obscuring play, uncontrolled screen motion, or a visual treatment that some players cannot tolerate. Accessibility belongs in the effect's initial design and its final evidence, rather than appearing as a warning after the artwork is finished. This study proposes a review framework. It is not medical advice, a compliance certification, a flash-analysis result, or a tested accessibility feature in SMASH.

[Microsoft Xbox Accessibility Guideline 118](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/118) calls for evaluating games for photosensitive triggers even when flashing was not intentional. It discusses luminance changes, saturated red changes, and high-contrast spatial patterns, and favors removing problematic content over relying on warnings. [W3C's explanation of WCAG 2.2 criterion 2.3.1](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html) discusses frequency together with general and red flash thresholds, combined areas, viewing scale, and looping content. WCAG is a web standard; using its reasoning here does not establish a Roblox certification or a universal safe recipe.

## Evaluate the composite rather than the isolated emitter

A designer can space one ability's flashes conservatively while three nearby players produce a rapid combined sequence. Bloom, environmental lighting, camera movement, and an overlay can further change the final image. Therefore inspect representative composite gameplay, including overlapping abilities and repeated actions, not only each effect's solo preview. Record the camera, graphics setting, scene lighting, display dimensions, and overlap scenario so the evidence can be reproduced.

Do not reduce the review to a single frequency number. A rule such as “each emitter flashes fewer than three times” ignores area, intensity, red transitions, other effects, and the difference between an emitter event and the screen's actual light-dark sequence. Likewise, making a texture small in world units does not guarantee a small screen footprint when the camera approaches. The assessment must concern what the player sees under the intended viewing conditions.

An automatic frame-difference tool can help find candidate moments for review, but its output needs a defined method and limitations. A simple average-brightness script cannot certify photosensitivity safety: small intense regions can disappear in a global average, and color-sensitive criteria require more than grayscale differences. Record any tool's version, settings, input capture, and result. If only manual review occurred, say so. Do not transform a list of proposed checks into a completed analysis through confident wording.

## Preserve force through shape and timing

Strong impact can come from a readable anticipation, a decisive contact pose, a short directional accent, and a controlled decay. It need not use alternating full-screen white and black frames. Explore a narrow impact shape near contact, a brief silhouette emphasis, or a strong change in spatial extent with restrained luminance. These are art proposals to compare visually, not guaranteed substitutes for every character fantasy. The goal is to retain recognizable power while reducing unnecessary screen disruption.

Design the reduced-flash variant alongside the main version. Keep the same attack source, direction, contact time, and recovery meaning. Reduce optional global exposure changes and repeated peaks rather than removing all useful cues. A player selecting the variant should still be able to distinguish charge from release and hit from miss. Avoid making accessibility a competitive disadvantage by hiding an important warning that remains available in the default version.

Treat reduced motion separately from reduced flashing. Removing a white pulse does not remove camera shake, rapid zoom, or spinning backgrounds. Conversely, a stable camera can still show high-contrast flicker. Define independent presentation decisions where the existing settings architecture permits them. This note does not authorize redesigning Theme089/Inked Steel or adding unrequested menus; implementation should integrate with the approved interface and settings flow once that work is authorized.

## Make cues redundant without making clutter

Color should reinforce an identity rather than carry all information alone. A dangerous release can differ from a harmless residual through silhouette, temporal phase, location, and motion direction. An orange and a green glow with identical shape and timing may become difficult to distinguish under some viewing conditions. Explore specific shape vocabularies: a narrow directional beam, a widening contact fan, or a contained charge ring. Review them at ordinary combat distance and with nearby character colors.

Redundancy does not mean adding every channel at maximum strength. A sound, outline, ring, screen flash, camera shake, and text message for one minor contact can overwhelm the hierarchy. Choose the minimum combination that communicates the needed event, then scale emphasis with importance. If audio is part of the acceptance test, actually review it and identify the recording; a silent contact sheet cannot certify sound synchronization. If no audio was reviewed, keep that evidence field explicitly empty or pending.

Occlusion deserves its own scenario. Smoke that beautifully conveys mass can hide an attack origin or cover a player's feet. Test the target's perspective, not just the cinematic spectator angle. Quality reduction should remove optional obscuring layers before it removes critical direction. A through-wall highlight is not an accessibility substitute unless the game intentionally permits that information. Coordinate presentation with the visibility rules rather than solving readability by revealing hidden opponents.

## Build a practical evidence ladder

Begin with a written hypothesis: for example, the release should read as one decisive hit while the fighter remains trackable. Then capture the clean animation, world-only effects, optional screen treatment, reduced variants, and concurrent scene. Compare the same action and camera where possible. Describe the exact failing interval and visible symptom. “Feels professional” is a useful ambition but not an acceptance result; “the target remains identifiable during the release in these reviewed views” is a bounded observation.

Label evidence by method. Source documentation supports API behavior. A still frame supports composition at one moment. Sampled frames support only the sampled moments. Continuous playback supports rhythm over the viewed interval. Audio review supports claims about sound. A profiler capture supports performance in the captured configuration. An offline experiment can test a model or schedule without establishing engine rendering behavior. This separation allows useful partial progress while preventing accidental overclaiming.

Include adverse conditions: several simultaneous releases, a bright environment, a dark environment, camera proximity, low graphics quality, low frame rate, first-use loading, and cancellation mid-accent. The test matrix should be selected from likely play, not inflated with redundant cases. Each failure needs an owner and a proposed change. For instance, a lingering overlay belongs to presentation ownership; a missing cue after preload belongs to readiness; a false contact belongs to synchronization or authority. Do not fix every problem by reducing particle count.

## Claude production gate

Ask Claude to deliver an evidence ledger with claims, method, file or capture reference, scenario, outcome, and limitations. Require it to state which accessibility variants exist and which remain proposals. Forbid the words perfect, universally safe, zero bugs, and fully optimized as completion claims without a bounded meaning and evidence. Quality is improved by observable corrections, not by repeating those adjectives in a prompt.

Before approval, verify that reduced presentation preserves essential timing, cancellation removes the effect's owned screen contribution, other active effects survive cleanup, and ordinary attacks do not add control denial. The G-only rule, approved locomotion, and established UI remain in force. The deliverable is a traceable design and test record that another agent can continue honestly. This note supplies research and planned checks; it does not certify the current game's effects or any future implementation.

## Related

- [Screen effect ownership](03%20Own%20screen%20feedback%20lights%20and%20highlights%20without%20hijacking%20the%20scene.md) governs aggregate emphasis and restoration.
- [Texture alpha contract](01%20Texture%20alpha%20is%20a%20production%20contract%20not%20a%20glow%20fix.md) checks source silhouettes before brightening them.
- [Readiness and fallback](04%20Prepare%20assets%20and%20streamed%20targets%20before%20the%20effect%20deadline.md) preserves essential cues when optional assets fail.
- [Approved effect intent](05%20Replicate%20approved%20effect%20intent%20without%20trusting%20cosmetic%20claims.md) keeps recipient quality variants semantically fair.
- [Existing non-mesh cost measurement](../../Engine%20and%20Lifecycle/06%20Measure%20non-mesh%20cost%20without%20erasing%20the%20attack.md) separates measured performance from claims.
- [Aura readability recipe](../../Design%20Recipes/02%20A%20charge%20aura%20that%20preserves%20the%20fighter.md) gives an occlusion-sensitive scenario.
- [Reference-first visual acceptance](../../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md) defines actual media review and evidence receipts.
