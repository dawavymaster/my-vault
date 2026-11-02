---
title: "Aftermath uses a separate clock from the main streak"
date: 2026-10-16
tags: [vfx, directional, contact, offline-experiment]
status: offline-tested-runtime-untested
---

# Aftermath uses a separate clock from the main streak

The orange aftermath is not an extension of the cyan streak's opacity curve. It is a separate group of nine original fragment trajectories with explicit births, ages and endings. This separation allows the timing experiment to expose a real ordering problem: in the delayed variant, aftermath starts before the contact accent. If every layer had been shifted together, the whole action would simply have moved later, and the comparison would not reveal the relationship the study intended to test. Independent clocks are therefore both an authoring capability and a source of possible mistakes.

For the recorded seed, fragment births range from approximately 0.4751 to 0.4995 seconds. They begin at the declared contact point and travel into the approach-side half-plane. Their angles vary around the leftward direction, while a small downward acceleration bends their paths over age. Each visible fragment is a short soft capsule between its head and a velocity-derived tail. This creates a compact residue fan rather than a circular burst. The construction is analytic and deliberately simple; it does not simulate material fracture, conserve energy or prove that a wall would eject debris in those directions.

The primary streak reaches the boundary at 0.450 seconds and fades over the next 0.220 seconds. It is absent by 0.675 in the diagnostic samples. Individual fragment lifetimes end between about 0.7667 and 0.9219 seconds for this seed. A global cleanup gate at 1.050 seconds is an additional upper bound, not the normal endpoint of every layer. This distinction matters: a global deletion time should not be the only reason an effect eventually disappears. Each component should have an understandable natural ending before a final safeguard clears any remaining contribution.

The native sequence contains blank samples at 0.975, 1.050 and 1.125 seconds. Tests also evaluate the exact global cleanup time and later times directly, rather than relying only on those stored frames. A separate test checks that no aftermath fragment is active before the declared onset. The renderer records births and lifetimes in its state, allowing a surviving orange mark to be traced to a particular identity. This is stronger evidence than saying that the final contact sheet looks empty, but it remains an offline image lifecycle check rather than an instance-destruction or memory-leak test.

Visually, the small orange marks support the idea of a consequence after contact on the dark background. They are weak on the light background and become sparse very quickly. Their value should therefore be judged in relation to the intended shot, not from their mere presence in the manifest. A later isolated experiment could vary fragment lifetime while keeping births and motion fixed, testing whether the aftermath clarifies the result or looks like another activation. No such revision was performed here. The current evidence establishes separate phase ownership and clean disappearance, while leaving force, material identity, scene lighting and runtime cleanup unresolved.

Evidence: [Birth and ending times](Artifacts/timeline-evidence.json) · [Complete aligned sequence](Artifacts/sequence-aligned.png) · [Cleanup checks](Artifacts/validation.json)

Related: [Layer-isolated comparisons reveal what a timing revision changed](Layer-isolated%20comparisons%20reveal%20what%20a%20timing%20revision%20changed.md) · [A contact-looking image is not a verified runtime hit](A%20contact-looking%20image%20is%20not%20a%20verified%20runtime%20hit.md) · [Existing production context](../../../02%20R6%20Animation/Cinematic%20Atlas/Procedural%20motion%20lab/Clean%20endings%20can%20pass%20while%20contact%20storytelling%20remains%20incomplete.md)
