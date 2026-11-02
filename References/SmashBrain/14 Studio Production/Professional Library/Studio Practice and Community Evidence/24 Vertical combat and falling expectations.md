---
title: Vertical combat and falling expectations
date: 2026-10-24
tags: [smash, professional-library, physics, maps, combat]
type: applied-study
implementation: false
---

# Vertical combat and falling expectations

Evidence context: [Roblox performance guidance](https://create.roblox.com/docs/performance-optimization/improve) (selected primary technical sections); [Riot 2XKO production and balance account](https://2xko.riotgames.com/en-us/news/dev/2xko-live-balance-philosophy/) (previously read primary historical studio account). See [source boundaries](SOURCES.md). Methods and examples below are original proposals, not measured SMASH outcomes.

Vertical movement changes more than height. It changes visibility, approach time, contact expectations, escape routes, and the consequences of a missed action. A dramatic launch or aerial attack therefore needs a complete vertical contract. This study proposes design checks and evidence requirements; it does not set SMASH's gravity, fall damage, or movement values.

Describe the phases separately: takeoff, ascent, apex, descent, landing, and recovery. Identify who controls each phase and which decisions remain available. A character that looks airborne may still be constrained by a cinematic, while an ordinary jump may remain fully interactive. The visual presentation should not imply control that the rules do not provide. Preserve current scoped control limits rather than inventing a general airborne stun rule.

For a hypothetical Hulk leap, identify the intended landing information before polishing the arc. Can the player understand where the move will resolve? Can opponents identify the relevant danger? Does a small height difference change the result? If the landing position becomes invalid, the design needs a defined response. Do not force the actor through geometry merely to preserve the authored camera path.

Separate physical plausibility from game consistency. A stylized trajectory can be convincing if its acceleration, posture, and consequences agree. A mathematically familiar arc can still feel wrong if the body pose suggests a different force or if landing has no weight. Do not use real-world gravity as an automatic quality certificate. The selected game rules and character fantasy should guide the intended behavior, then tests should check consistency.

Test vertical cases that challenge assumptions: attacking uphill, descending toward a moving target, landing near an edge, and interruption before takeoff. The actual set depends on the inspected move. Record what the test can establish and avoid treating one flat-ground take as proof of aerial robustness. Include camera visibility because a correct trajectory can still be unreadable from a constrained viewpoint.

Pass when the phases, control, destination, and recovery are understandable in the selected contexts. Fail when height changes silently alter eligibility, when a landing cue lies about contact, or when the camera conceals a teleport. The production record should identify which vertical rules are authoritative and which visual choices are merely presentation so future animation changes do not rewrite physics accidentally.

**Prompt:** Define the vertical phases, their owners, and available decisions. Review pose and trajectory agreement, invalid landing behavior, and edge cases. Preserve current movement and combat rules. Distinguish stylized plausibility from tested physical behavior.

Related:
- [[07 Root trajectory and body pose agreement]]
- [[23 Arena routes as contests for useful positions]]
- [[12 Camera collision and composition bailout]]
- [Competence benchmarks](BENCHMARKS.md)
- [Applicability hub](INDEX.md)
