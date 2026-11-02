---
title: "Safe areas and combat control reservations"
tags: [development, product, ui-and-accessibility ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Safe areas and combat control reservations

The visible screen is not entirely available for custom controls. Platform UI, device cutouts and default touch controls can occupy important edges. Treat those areas as constraints when placing SMASH's raised ability buttons, health region and temporary notices. A screenshot with no platform overlays is an incomplete layout test.

Build a proposed occupancy map for each supported input situation. Reserve space for movement and camera gestures, then place persistent combat information where it remains legible during actual play. The owner has removed the M MENU button and old top match banner; do not restore them as a convenient layout shortcut.

Failure cases include a cooldown label hidden under a thumb, a close button under platform chrome, or subtitles overlapping a temporary scoreboard. A component can fit mathematically while still blocking the player's view of an incoming threat. Occupancy therefore includes visual obstruction as well as clickable bounds.

Validate with screenshots of representative combat moments, then future device simulation and physical-device checks. Include the player list, chat where applicable, a G scene and a long localized notification. Mark conflicts by priority: action access, survival information, context and decoration. Resolve ownership of shared space instead of repeatedly moving each new overlay into the last empty corner. Preserve the approved visual language while making those reservations explicit.

Research basis: [Roblox — Position and size UI objects](https://create.roblox.com/docs/ui/position-and-size) — cross-platform layouts must account for reserved control zones; [Roblox — Studio testing modes](https://create.roblox.com/docs/studio/testing-modes) — device and network simulation support controlled testing. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [UI and accessibility index](INDEX.md), [Touch intent and simultaneous actions](Touch%20intent%20and%20simultaneous%20actions.md), [Notification priority during combat](Notification%20priority%20during%20combat.md), [Subtitle lanes and audio independence](Subtitle%20lanes%20and%20audio%20independence.md)
