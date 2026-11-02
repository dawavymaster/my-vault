---
title: "Grapple eligibility as a readable contract"
tags: [development, product, combat-design ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Grapple eligibility as a readable contract

A grapple targeting indicator promises that a specific movement can occur. The owner’s notes require grapple heroes to grapple and to zip only when the aim-assist circle is white. A research review should investigate whether that visual state consistently matches actual eligibility, without replacing grapples with generic dashes.

Define eligibility in terms of the current implementation: valid surface or target, reach, obstruction, character state and any cooldown. Keep those checks distinct from cosmetic aim assistance. When the indicator is unavailable, the player should have enough information to adjust aim or position rather than repeatedly pressing Q without explanation.

Failure cases include the circle showing valid before a wall moves into the path, a target disappearing between request and acceptance, or a successful zip ending inside geometry. A second type of failure is an overly sticky target that pulls the player toward a different object than the one they intended.

Validate sweeps across edges, thin props, moving targets and range boundaries. Record indicator color, selected endpoint, authoritative acceptance and landing position together. Test with low frame rates and network variation because stale eligibility can be more visible there. The proposal should improve agreement between preview and outcome, not silently increase reach or bypass the current grapple rules to make every attempt succeed.

Research basis: [Roblox — Raycasting](https://create.roblox.com/docs/workspace/raycasting) — raycasts query geometry along a defined direction and length; [Roblox — Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary) — server validation is required for consequential client requests. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Local foundation: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) — preserves the explicit white-circle grapple condition.

Related: [Combat design index](INDEX.md), [Non-damaging mobility and combat value](Non-damaging%20mobility%20and%20combat%20value.md), [Target selection during crowded fights](Target%20selection%20during%20crowded%20fights.md), [Cooldown clarity after rejected actions](Cooldown%20clarity%20after%20rejected%20actions.md)
