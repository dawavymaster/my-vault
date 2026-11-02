---
title: "Projectile cover and line-of-sight rules"
tags: [development, product, combat-design ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Projectile cover and line-of-sight rules

Players need to understand whether a projectile is blocked by the cover they can see. Separate the aiming ray, visible projectile path and damage query; those may be different in an implementation, but they should communicate one coherent rule. A shoulder camera can see past an edge while the character's attack origin remains obstructed.

For SMASH research, list the intended treatment of walls, thin decoration, terrain, barriers and other characters. Do not assume every transparent object is non-blocking or every detailed mesh matches its visible shape. Existing hero attacks may have different authorized rules, which must be version-scoped rather than normalized by guesswork.

Failure cases include firing through a corner because only the camera origin was checked, hitting an invisible collision shell beyond the visible wall, or showing a projectile continue after damage has already been rejected. A decorative trail can also imply a wider danger area than the actual projectile.

Validate from both sides of cover at several heights and angles. Include shooting while moving, spawning behind cover and firing near the arena boundary. Record the predicted aim point, attack origin, first obstruction and accepted target. Review at normal speed to determine whether the failure is visible to a player. Fixing geometry queries and fixing misleading presentation are different implementation tasks.

Research basis: [Roblox — Raycasting](https://create.roblox.com/docs/workspace/raycasting) — raycasts query geometry along a defined direction and length. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [Combat design index](INDEX.md), [Hit geometry and visible attack promises](Hit%20geometry%20and%20visible%20attack%20promises.md), [Target selection during crowded fights](Target%20selection%20during%20crowded%20fights.md), [Confirmed hits versus predicted contact](Confirmed%20hits%20versus%20predicted%20contact.md)
