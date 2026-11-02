---
title: "Grapple anchors as authored route opportunities"
tags: [development, art, world-design]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Grapple anchors as authored route opportunities

Roblox raycasting supports filtered target investigation and surface information. [Official raycasting tools](https://create.roblox.com/docs/workspace/raycasting).

SMASH's owner rules distinguish grapple heroes from ordinary dash heroes, and Spider-Man and Batman zip only when the approved white aim-assist cue is valid. World design should therefore identify useful anchor opportunities without assuming every visible ledge is reachable. Historical range values in notes must be checked against current scripts before any implementation decision.

For each proposed anchor region, inspect approach visibility, destination clearance, camera behavior and the next movement choice. An anchor that carries the hero to a tiny trapped shelf is less useful than one that reconnects to a readable route. Keep decorative cornices separate from intended traversal affordances where their appearance would otherwise mislead players. The map should communicate likely opportunities without inventing a new ability or extending reach.

The failure case is a valid-looking roof edge that produces no cue, or an accepted anchor whose destination places the avatar inside an awning. Another is an anchor visible only from one narrow angle, making ordinary navigation feel inconsistent. For future validation, test a grid of approach positions with the actual approved targeting behavior and supported hero versions. Record valid, invalid and obstructed cases together with the visible cue state. Review the landing from the player camera rather than just inspecting the anchor point. Any change to targeting rules remains separate from the art and route proposal.

Related: [Discipline index](INDEX.md) · [Clearance envelopes for walking turning and dashing](Clearance%20envelopes%20for%20walking%20turning%20and%20dashing.md) · [Vertical routes need readable landing and exit space](Vertical%20routes%20need%20readable%20landing%20and%20exit%20space.md) · [Energy barrier walls and ceiling as one readable boundary](Energy%20barrier%20walls%20and%20ceiling%20as%20one%20readable%20boundary.md)

## Sources and evidence scope

- [Roblox - Raycasting](https://create.roblox.com/docs/workspace/raycasting)

<!-- development:bridge -->
## Cross-discipline consequence

[Contextual Q movement instruction](../../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Player%20onboarding/Contextual%20Q%20movement%20instruction.md) — Instruction depends on the actual eligible geometry and hero movement context.
<!-- /development:bridge -->
