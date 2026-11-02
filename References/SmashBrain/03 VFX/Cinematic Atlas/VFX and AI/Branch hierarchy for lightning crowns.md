---
title: "Branch hierarchy for lightning crowns"
tags: [research, vfx, visual-design]
date: 2026-10-16
status: researched-guidance
implementation: false
---

# Branch hierarchy for lightning crowns

**Source basis:** Roblox Beam uses attachment-oriented curve handles. The branching hierarchy proposed here would require multiple authored connections or another representation. [Roblox Beam reference](https://create.roblox.com/docs/reference/engine/classes/Beam)

A lightning crown needs a hierarchy of connections if it is to look energetic rather than like uniformly distributed wire. Design one dominant route, a few secondary forks and sparse short-lived twigs. The main route explains where energy travels; the forks explain instability. Their brightness, persistence and thickness should differ enough that the viewer can follow the action through the busiest frame. A crown surrounding a character should also leave room for the face, hands and pose that identify its owner.

Build the primary path from deliberate landmarks before introducing branching. Preserve the endpoints and major bends while allowing bounded local displacement. Branches should emerge from chosen regions along that route, not from arbitrary points that suggest unrelated sources. Consider a sequence in which the main path establishes first, secondary branches flare around a contact beat, and fine twigs extinguish before the central afterglow. The exact phase durations must follow the approved action; they are not copied from a still image.

A failure occurs when all branches flicker independently every frame. The resulting visual vibration can obscure both travel and scale, and a sampled screenshot may look stronger than the continuous motion. Another is repeated branch patterns that make a supposedly volatile effect look stamped. Preserve stable identity at the major path level while varying only secondary structure between casts. Do not claim that a seeded offline construction makes engine particle simulation identical across devices; the reproducible artifact and runtime behavior are separate evidence levels.

For validation, prepare a diagnostic version showing the primary route alone, then add forks and twigs in stages. Compare silhouettes at gameplay size and inspect normal-speed playback for flicker dominance. Use several fixed seeds to expose weak arrangements rather than selecting one fortunate example. Record whether viewers can identify the intended source and destination when the crown overlaps another bright power. If the answer is unclear, reduce branch competition or shorten twig persistence before adding more glow. A successful crown feels unstable locally while remaining decisive globally.

**Evidence scope:** Original production guidance grounded in the cited source; no authored effect, rendered preview, gameplay test or installed-tool compatibility pass is claimed.

Related: [VFX and AI index](INDEX.md) · [Asymmetric silhouette grammar for violent energy](Asymmetric%20silhouette%20grammar%20for%20violent%20energy.md) · [Energy transfer joints and contact sockets](Energy%20transfer%20joints%20and%20contact%20sockets.md) · [Beam compilers with endpoint and gradient validation](Beam%20compilers%20with%20endpoint%20and%20gradient%20validation.md) · [Existing study: Beam tangents and moving endpoint stability](../../Development%20Studies/VFX%20production/Beam%20tangents%20and%20moving%20endpoint%20stability.md)
