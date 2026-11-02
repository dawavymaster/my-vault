---
title: Water momentum and frost deposition
tags: [research, vfx, non-mesh, water, frost, production-recipe]
date: 2026-10-16
status: researched-production-proposal
implementation: false
evidence: primary-source-text-reviewed
---

# Water momentum and frost deposition

## Intent and evidence boundary

Build an original non-mesh study in which water reads as moving mass and cold reads as a change in the environment. Aquaman and Poseidon are relevant released heroes; Superman's recorded freeze-breath identity provides a separate cold application. Sub-Zero is useful future research but is not in the current public sixty. This document proposes appearance studies, not new abilities, gameplay changes, or a roster expansion. Historical hero tables contain superseded controls and control denial; preserve current controls and the G-only restriction.

Martin Blasina's water-footstep breakdown separates surface, waves, falling drops and a growing water ring. It explicitly uses mesh particles. Jose Estrada's Storm Totem breakdown describes a splash mesh, opacity erosion, foam around eroded droplets, a shrinking torus ripple and residual-electricity sprites. These are creator descriptions of Unreal work, not proof that their results are non-mesh or directly reproducible through Roblox. The transferable question is which layer communicates movement, breakup or contact. No linked video, image or shader graph was visually inspected by this recipe author. [Water footstep breakdown](https://blasart.artstation.com/projects/klJ3Dd), [Storm Totem breakdown](https://joseestrada.artstation.com/projects/w6yvgY).

## Original layer specification

| Layer and job | Carrier and space | Orientation | Phase and failure to inspect |
|---|---|---|---|
| Directed liquid spine | A few native Beams between controlled world-space attachments | Curves follow the intended flow, with independent surface-facing decisions | Release through travel; crossed ribbons must not look like solid pipes |
| Breaking crest | Animated particle texture born near the spine's leading edge | Prefer a deliberate flow-relative layout; compare camera-facing sprites | Just after acceleration; repeated identical crests can expose an atlas loop |
| Heavy drops | Sparse particles released into world space | Velocity-relative streaks only while fast; rounder shape near the end | Separate after the crest; hovering drops read as magical dust |
| Contact foam | Short-lived particle bursts on verified contact supports | Broad shape aligned with the receiving surface where possible | Contact only; never emit from an assumed flat floor through stairs |
| Cold breath | Narrow initial stream broadening into light mist | Starts from the head's intended direction, not a random root axis | Anticipation then sustained release; face-obscuring white fog is a failure |
| Frost edge | Original crack or crystal-growth flipbook on a prepared planar display | Aligned to a known surface; no claim of arbitrary surface projection | Deposits after the cold front; must not imply a new damage region |

All visible effect layers in this prototype use particles, beams or original flat artwork. Transparent primitive carriers may support attachments or prepared graphic planes; they must be non-colliding and have explicit cleanup. Existing tridents and avatars remain their approved assets. A beam sheet cannot substitute for every solid water sculpture, and a planar frost mark cannot conform to an arbitrary curved avatar. Record those limitations before art approval.

## Construct momentum before sparkle

Choose one path and one event: for example, a practice trident moves through a water arc and stops against a target marker. Begin with the liquid spine alone. At release, the leading portion should advance before the breakup particles fill the old path. At the stop, the main mass should collapse or split while detached drops continue briefly. If every layer starts and stops simultaneously, the effect reads as a projected graphic switching on and off rather than a substance responding to motion.

Write the trajectory contract separately from the visual envelope. The trajectory provides origin, direction, speed history and contact pose. The envelope governs width, brightness, breakup and residue. AI may author a curve for each, but it must label their units and which event restarts them. A longer projectile path should not accidentally make each droplet live longer. A slower animation should not move the authorized contact time simply because a water flipbook was stretched.

Make water and frost distinguishable without relying only on cyan versus white. Water gets rounded lobes, falling droplets and smooth connected movement. Frost gets a thin advancing edge, angular internal detail, delayed deposition and little airborne residue. In a freeze-breath study, the cold stream can remain visually airy while the target surface gains a crisp, localized response. Do not wrap the opponent in an opaque ice shell or imply that movement has stopped when the gameplay event does not authorize a freeze.

The frost-growth artwork should have a stable origin and intentional propagation direction across cells. Ask the texture author for a sequence that branches from the impact side, leaves clear gaps, and loses brightness after growth. Do not ask for unrelated beautiful snowflake pictures. A consistent pivot is more important than the decorative complexity of a single frame. Keep the original authored atlas and its frame-order manifest so Claude can diagnose a backwards growth sequence rather than compensating with random rotation.

## Surface integration and camera limits

For contact, choose supports from actual verified surfaces in the future test scene. A raycast-based contact sample is a proposal for anchoring a display, not a license to make particles into hit detection. Separate the gameplay hit result from the cosmetic surface query. A cosmetic miss should suppress or simplify the foam instead of changing damage. When an endpoint moves from floor to wall, orient the contact layer to the new surface normal and verify the art's tangent direction; blindly reusing floor orientation produces a hovering horizontal splash.

Test a pale arena floor, dark wall, wet-looking background and busy architecture. The watery core should not disappear merely because its main texture is nearly transparent. Conversely, making it opaque white to survive every background destroys its material identity. Try a narrow readable contour plus a softer internal layer, then compare combined projected coverage. This is an original design hypothesis, not a universally correct blend prescription.

An overhead view exposes disconnected foam circles. A low view exposes flat frost planes and crossed beam cards. A view along the stream can erase the whole spine. Record the weakest angle. The right response may be a different arrangement or a clearly bounded use case, rather than multiplying sheets until they obscure the fighter.

## Reduced tier and acceptance

Preserve the source, traveling contour and contact response. First remove decorative microdroplets and secondary mist; simplify frost to one clear growth texture if necessary. Keep enough trajectory information to distinguish an advancing wave from a stationary aura. No particle count is adopted as a universal performance budget. Profile the actual overlap scenario later, including multiple watery effects against the same background.

Reject a candidate if water seems to originate from empty air, frost slides across a static target, drops follow the carrier after they should detach, or the target is unreadable throughout the recovery. Cancellation should stop new birth, then apply the separately chosen residue policy. An environmental frost mark must not persist indefinitely because the caster vanished before its cleanup callback ran.

## Claude authoring and critique prompt

“Read the linked water and carrier notes and inspect actual matching reference footage before implementation. Build one isolated original water-to-contact study and one cold-deposition variation with no imported visible custom mesh. Return a layer manifest, trajectory diagram, normalized-age envelopes, atlas provenance and the exact source/contact transforms. Show normal-speed footage from three gameplay-relevant angles, an effects-off comparison and the weakest-angle failure. Explain which source observations were actually viewed and which mechanisms are proposals. Keep water movement, cold deposition, damage authority and cancellation separate. Do not add freeze, stun, knockdown or locomotion changes. Revise the dominant material cue before adding more particles.”

## Related

- [Aquaman](../../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Aquaman.md) — water identity and current appearance context.
- [Superman](../../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Superman.md) — cold-breath application without roster invention.
- [Directed beam recipe](../../Design%20Recipes/03%20A%20directed%20beam%20with%20source%20travel%20and%20contact.md) — separate source, travel and contact.
- [Particle carrier motion](../../Engine%20and%20Lifecycle/01%20Specify%20particle%20birth%20and%20carrier%20motion%20separately.md) — detached drops and moving sources.
- [Flipbook contract](../../Engine%20and%20Lifecycle/04%20Flipbook%20lifetime%20and%20texture%20sampling%20change%20the%20performance.md) — growth sequence timing.
- [Particle shape study](../../Visual%20Studies/05%20Particle%20shape%20tests%20as%20controlled%20comparisons.md) — controlled birth-region experiments.
- [Shield contact](02%20Shield%20contact%20and%20refraction-like%20cues.md) — localized boundary response.
- [Weather integration](06%20Weather%20layers%20that%20respect%20the%20arena.md) — surface conditions and environmental hierarchy.
