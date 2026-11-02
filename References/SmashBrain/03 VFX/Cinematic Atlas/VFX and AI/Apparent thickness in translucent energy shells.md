---
title: "Apparent thickness in translucent energy shells"
tags: [research, vfx, visual-design]
date: 2026-10-16
status: researched-guidance
implementation: false
---

# Apparent thickness in translucent energy shells

**Source basis:** Roblox distinguishes surface and volume emission. Neither option alone establishes convincing thickness; the proposed shell study addresses that artistic problem. [Roblox ParticleEmitterShapeStyle](https://create.roblox.com/docs/reference/engine/enums/ParticleEmitterShapeStyle)

A translucent dome can look like a painted bubble when its edge, interior and overlap all receive the same treatment. Apparent thickness comes from consistent visual cues: a firm rim, a softer inner face, selected internal flow and a readable contact with the ground. Decide whether the shell is a thin membrane, a deep energetic wall or a loosely contained field. The three materials should not share identical edge behavior merely because they use the same color.

For a membrane study, keep most of the surface quiet and concentrate deformation near impacts or folds. A thicker wall can carry a separated inner contour and a stronger side profile. A field can use discontinuous bands with an open center, allowing the volume to be inferred from moving landmarks. These are representation choices, not claims of physical refraction or volumetric rendering. Start with low-frequency structure and add only enough texture to prevent the surface from looking rigidly smooth.

The failure is a shell that appears thick outside but vanishes from inside, leaving the target with no indication of its boundary. The opposite failure is doubling all translucent surfaces, producing a dense screen obstruction when they overlap. Keep the inside/outside experience in the design sheet and preserve information parity. If concealment is an approved gameplay property, a visual cleanup cannot silently remove it for one participant. If the shell is decorative, avoid making it resemble an impassable collision wall.

Proposed validation places the camera outside, near the rim and inside, with a character on each side. Review the outline and ground contact separately from the inner texture. Compare a neutral background against existing bright and dark arena materials. Measure apparent thickness in captures as a visual proportion, not as actual collision depth. If the material requires a particular shader trick unavailable in the target workflow, return to the construction choice rather than inventing a supported API. A clear shell can be stylized and economical while still providing enough consistent depth evidence to feel substantial.

**Evidence scope:** Original production guidance grounded in the cited source; no authored effect, rendered preview, gameplay test or installed-tool compatibility pass is claimed.

Related: [VFX and AI index](INDEX.md) · [Luminous cores with readable internal structure](Luminous%20cores%20with%20readable%20internal%20structure.md) · [Dissolve as a moving frontier](Dissolve%20as%20a%20moving%20frontier.md) · [Procedural cross sections and taper preservation](Procedural%20cross%20sections%20and%20taper%20preservation.md) · [Existing study: Mesh effect thickness and material responsibility](../../Development%20Studies/VFX%20production/Mesh%20effect%20thickness%20and%20material%20responsibility.md)
