---
title: "Beam tangents and moving endpoint stability"
tags: [development, art, vfx-production]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Beam tangents and moving endpoint stability

Beam curvature depends on attachment orientation and curve sizes, not just the two endpoint positions. [Roblox beam geometry](https://create.roblox.com/docs/effects/beams).

A SMASH beam must explain where power originates and where it terminates while the hero moves. Record a local emission axis at the hand or device, plus the intended target anchor. Then decide whether the beam should be straight, bowed or deliberately unstable. An accidental curve produced by a rotating attachment can make the beam appear to miss even though its endpoint is correct.

Keep the core and surrounding arcs conceptually separate. The core establishes the connection; optional arcs can vary around it. If every strand wanders independently, the player's eye loses the stable path. At close range, check whether the start cap cuts through the hand and whether the beam width overwhelms the source prop. At long range, check that curvature does not create an unrelated loop through scenery.

A failure occurs when a character turns and the beam's tangent flips, producing a sudden kink while both endpoints remain stationary. A future validation should move each endpoint independently, rotate the source through its supported range and shorten the beam nearly to contact. Review front, side and oblique views with endpoint markers visible. Test missing or removed endpoints as a separate lifecycle case. The beam's visible curve should never be treated as proof of a corresponding curved hit path unless gameplay has independently defined and verified that behavior.

Related: [Discipline index](INDEX.md) · [Assigning one visual responsibility to each effect layer](Assigning%20one%20visual%20responsibility%20to%20each%20effect%20layer.md) · [Beam texture motion across changing lengths](Beam%20texture%20motion%20across%20changing%20lengths.md) · [Ground effects on slopes and broken surfaces](Ground%20effects%20on%20slopes%20and%20broken%20surfaces.md)

## Sources and evidence scope

- [Roblox - Beams](https://create.roblox.com/docs/effects/beams)
