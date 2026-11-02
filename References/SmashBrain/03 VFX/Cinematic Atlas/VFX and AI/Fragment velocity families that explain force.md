---
title: "Fragment velocity families that explain force"
tags: [research, vfx, visual-design]
date: 2026-10-16
status: researched-guidance
implementation: false
---

# Fragment velocity families that explain force

**Source basis:** Roblox documents inward and outward particle emission relative to a shape. The force families below are an authored design, not inferred physics. [Roblox ParticleEmitterShapeInOut](https://create.roblox.com/docs/reference/engine/enums/ParticleEmitterShapeInOut)

Debris and sparks can imply enormous force without behaving like an indiscriminate shower. Divide fragments into families according to the story they tell: a few heavy carriers establish direction, medium fragments connect the carrier to the origin, and fine particles describe residual agitation. Give each family a different spatial spread and decay pattern. The distinction concerns visual motion; it does not authorize new physical debris, collision, knockback or map destruction in the live game.

Author a small number of representative trajectories before generating variation. A heavy carrier might travel decisively and settle into a clear arc. A medium family may spread around that direction with a shorter visible life. Fine sparks can separate quickly but should not outshine the contact they explain. Record the family name, trajectory envelope, scale range and final state in a motion sheet. Randomness should vary a recognizable action rather than create the action from nothing. Keep the dominant trajectory fixed while inspecting secondary distribution.

The failure case is a sequence in which every fragment has the same speed and lifetime, producing an expanding dotted sphere. A second failure is tiny bright particles that travel much farther than the approved attack and look like additional projectiles. Resolve this by changing their appearance or prominence, not by silently expanding combat reach. If decorative fragments can cross a character, they should not create a false contact flash or make the opponent appear to take an unconfirmed hit.

For a future check, render the three families in different diagnostic colors and inspect their positions at several normalized times. Plot the largest visible distance for each family as a design measurement, not a performance benchmark. Then restore final colors and ask whether the main force direction still reads when most fine particles are removed. Review the same shot without sound, because a strong impact sound can conceal weak motion design. Retain the chosen trajectory examples as reusable authored references, with enough variation to avoid an obvious repeated constellation on every cast.

**Evidence scope:** Original production guidance grounded in the cited source; no authored effect, rendered preview, gameplay test or installed-tool compatibility pass is claimed.

Related: [VFX and AI index](INDEX.md) · [Traveling pressure fronts across geometry](Traveling%20pressure%20fronts%20across%20geometry.md) · [Material transitions from flame to smoke to ash](Material%20transitions%20from%20flame%20to%20smoke%20to%20ash.md) · [Environmental response without fabricated destruction](Environmental%20response%20without%20fabricated%20destruction.md) · [Existing study: Emission space and inherited motion on moving heroes](../../Development%20Studies/VFX%20production/Emission%20space%20and%20inherited%20motion%20on%20moving%20heroes.md)
