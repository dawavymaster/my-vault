---
title: Poison acid and smoke with different visual grammar
tags: [research, vfx, non-mesh, poison, gas, readability, production-recipe]
date: 2026-10-16
status: researched-production-proposal
implementation: false
evidence: primary-source-text-reviewed
---

# Poison acid and smoke with different visual grammar

## Decide what the material means before choosing green

Poison is a gameplay or narrative meaning, acid suggests a substance interacting with a surface, and smoke describes an airborne material appearance. They should not become three presets distinguished only by hue. Joker's documented laughing-gas identity provides a released-hero application for this study. Do not assign literal toxic chemistry to Venom because of the character's name, and do not invent a new poison status or damage-over-time mechanic. Existing hero tables may contain superseded knockdown descriptions; only current authorized gameplay can decide those behaviors.

Jacob Stenberg's Poison Slash VFX page describes a three-hit poison-element combo, a distinctive final fan-of-knives beat and reuse of the same master material for other elemental instances. The written evidence establishes a reusable authoring setup and combo context, not the underlying shader values or the behavior of each visible layer. No video or image was viewed in this recipe track. The original proposal below asks how to preserve a distinctive material and gameplay message when a shared technical framework is reused. [Creator project](https://jacobstenberg.artstation.com/projects/9ergnQ).

## Original material grammar and layer manifest

For the gas variant, use rolling connected lobes, open gaps and slow edge breakup. For an acid-like variant, use directed droplets, brief surface spread and a localized reactive edge. For ordinary smoke, remove the language of a persistent danger boundary unless the game actually assigns one. These are artistic hypotheses to test, not chemical simulation claims. Joker's exact color and approved gas behavior must be inspected before applying the proposal.

| Layer and job | Carrier and space | Orientation | Phase and failure |
|---|---|---|---|
| Release puff | Particle burst at a verified nozzle, canister or effect source | Initial direction follows source; later drift is independent | Establishment; an origin inside the torso looks accidental |
| Gas lobes | Several restrained particle birth regions in world space | Compare camera-facing texture readability with spatial separation | Sustain; aligned planes or excessive overlap become a wall |
| Danger edge | Deliberately authored sparse contour on verified supports | Ground-relative and matched to authorized area language | Active hazard only; decorative drift must not redefine range |
| Acid-like drops | Sparse directional particles released from source | Travel-relative streak to shorter terminal shape | Travel and contact; floating bubbles alone do not communicate liquid |
| Surface reaction | Original short flipbook on a prepared contact plane | Follows contact normal and stays localized | After contact; do not claim actual material dissolution |
| End-state cue | Controlled thinning and a final loss of boundary emphasis | Shares the same spatial contract as the active layer | Expiry; pretty residue must not advertise a hazard that has ended |

No new visible custom mesh is imported. Hidden primitive carriers and prepared display planes can support native particles, beams and original artwork. A non-mesh cloud made from sprites is not a physically simulated volume. A surface reaction texture does not destroy or deform the map. The visual design must remain honest about those capabilities, especially when a prompt uses words such as corrosive, volumetric or dissolving.

## Separate a cloud's interior from its gameplay boundary

If the existing attack has a persistent area, obtain its approved shape and lifetime from current implementation during a later authorized task. The cloud interior may drift and break apart artistically; the useful boundary should remain understandable. If a decorative tendril extends well beyond the dangerous area, make it weak enough that players do not read it as the true edge. If the dangerous area persists after most interior particles disappear, keep a clear residual state cue until the actual expiry.

Do not use a large number of opaque puffs to solve this mismatch. A dense interior makes the near edge visible by hiding everything behind it, including the opponent. Instead, first design the cloud in silhouette as a small set of lobes with meaningful holes. Distribute layers at different depths and heights while reserving a sightline through the body region. This arrangement must be checked from the opponent's view; the caster's view alone often hides the worst occlusion.

Give each lobe a phase offset with a reason. The release side can be stronger initially, while the outer region appears later. A few slow fluctuations suggest internal movement; unrelated high-frequency scale changes resemble flicker. AI should author a bounded family of envelopes rather than generating an independent random curve for every particle property. Review both the composite cloud and each layer alone to find which curve produces sudden density spikes.

## Make the acid variant a separate contact story

Acid-like material can be suggested through a focused stream of droplets, a sharp localized spread, a short reactive edge and residual staining artwork where allowed. It should not simply inherit the gas variant's rising puffs. At contact, the droplets stop following the source and the reaction belongs to the receiving surface. On static supports, keep the established world contact pose. On an approved moving support, store the contact relative to that support and update its world pose from the support transform. Source movement must not drag either mark. If the support disappears or streams out, fade or omit the mark according to the surface-contact contract; do not leave it floating at a stale transform or invent a new contact. The mark ends on its own short lifetime in either case.

Use a simple clean surface and a normal marker in the fixture. First test floor contact, then a wall and an inclined plane. Apply the [surface-contact and support-loss contract](../Engine%20and%20Lifecycle/02%20Surface%20effects%20need%20contact%20frames%20and%20missing-hit%20policies.md) to each fixture. If the same texture reads equally well on all three without changing orientation, verify that it is not merely facing the camera. A reaction that slides with the viewpoint is especially damaging because it makes a supposedly physical material look like a screen overlay. Do not claim that an arbitrary ground mesh is receiving projected decals unless the chosen renderer actually supports the implemented placement method.

The reaction must not imply destruction that never occurs. A texture can fade, crack or bubble, but that does not mean the map surface has lost collision or the target has taken a new status. Keep cosmetic contact and authoritative damage as separate events. A missing cosmetic support should produce a reduced effect or no mark, never a changed combat result.

## AI texture and timing authoring

Specify three separate texture families: cloud lobe, droplet silhouette and surface-reaction sequence. Each needs different shape evolution. A cloud lobe can expand while breaking into softer gaps; a droplet can elongate then compress; a reaction can propagate from contact and disappear. Asking for “poison VFX texture, AAA” supplies none of those constraints. Ask for original masks with transparent padding, stable frame bounds and a declared propagation direction, then inspect the actual output rather than trusting the prompt.

Build the atlas manifest before connecting the runtime. Name start, growth, breakup and empty cells if an atlas is used, and verify that the intended mode and lifetime reproduce that order. A random start frame can be useful for ambient variation but can destroy the logic of a contact reaction that must begin at its center. Keep animation decisions attached to the layer's job. The first-pass flipbook note supplies the engine contract; this recipe supplies the material-specific acceptance criteria.

## Failure tests and reduced tier

Test two neighboring clouds, the camera entering one, a target moving through the edge, the caster disappearing, and cancellation just before expiry. Check a pale map and a dark map without changing approved lighting. A cloud can look dramatic in a black preview box while vanishing on concrete or covering an entire phone screen. Record actual projected coverage and the length of time the opponent is difficult to see; do not substitute an object count for that observation.

The reduced tier keeps the correct region cue, release event and end-state transition. Remove tiny bubbles and secondary interior turbulence first. For acid-like contact, preserve the droplet direction and one small response, omitting secondary vapor. If a lower tier must choose between decorative volume and readable hazard duration, keep duration and region understandable. No new stun, knockdown, slow or visual impairment is authorized by this research.

## Claude construction and critique prompt

“Inspect the actual Joker gas reference and current authorized attack state before implementation. Create a non-mesh gas appearance fixture and a separate acid-like material study; do not claim the latter is an approved hero move. Return layer jobs, coordinate spaces, boundary authority, texture provenance and phase curves. Show the opponent through the effect, a moving camera, expiry and cancellation. Reject color-only differentiation, opaque walls, camera-stuck contact art, false hazard range, new statuses and orphaned residue. Explain whether each proposed improvement changes material identity, readability or cost, and test one such change at a time.”

## Related

- [Joker](../../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Joker.md) — existing gas identity and historical ability context.
- [Hellfire and smoke recipe](../../Design%20Recipes/01%20Hellfire%20tongues%20and%20detached%20smoke.md) — detached smoke without copying fire behavior.
- [Particle birth and carriers](../../Engine%20and%20Lifecycle/01%20Specify%20particle%20birth%20and%20carrier%20motion%20separately.md) — source versus world-space cloud.
- [Flipbook lifecycle](../../Engine%20and%20Lifecycle/04%20Flipbook%20lifetime%20and%20texture%20sampling%20change%20the%20performance.md) — contact sequence order.
- [Performance and quality tiers](../../Engine%20and%20Lifecycle/06%20Measure%20non-mesh%20cost%20without%20erasing%20the%20attack.md) — overlap and silhouette costs.
- [Camera-background study](../../Visual%20Studies/02%20Abyss%20Blitz%20and%20the%20camera-background%20test.md) — foreground/background contrast.
- [Water and frost](01%20Water%20momentum%20and%20frost%20deposition.md) — distinct material grammars.
- [Weather integration](06%20Weather%20layers%20that%20respect%20the%20arena.md) — ambient smoke must not impersonate hazards.
