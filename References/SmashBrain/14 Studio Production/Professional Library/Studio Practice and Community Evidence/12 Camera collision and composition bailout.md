---
title: Camera collision and composition bailout
date: 2026-10-24
tags: [smash, professional-library, cutscenes, camera, robustness]
type: applied-study
implementation: false
---

# Camera collision and composition bailout

Evidence context: [Roblox performance guidance](https://create.roblox.com/docs/performance-optimization/improve) (selected primary technical sections); [Derek Lieu trailer article](https://www.derek-lieu.com/blog/2023/4/9/tell-show-repeat-the-2nd-easiest-game-trailer-to-make) (previously read primary practitioner text). See [source boundaries](SOURCES.md). Methods and examples below are original proposals, not measured SMASH outcomes.

A cinematic camera that works only in one empty test scene is a staging prototype. Arena geometry, actor spacing, and interruptions can make its intended path pass through walls or frame the wrong subject. The production task is to define what the camera should do when its preferred composition becomes impossible. A graceful alternative is more valuable than a spectacular path with no failure behavior.

Describe the shot's essential information before describing its coordinates. Does it need to show both actors, the direction of a projectile, or the scale of an impact? Then list optional qualities such as a low angle, a fast orbit, or a foreground obstruction. When geometry conflicts with the shot, preserve the essential information first. This creates a basis for a fallback rather than improvising arbitrary camera offsets.

For a hypothetical Hulk special near a wall, the preferred camera might sit behind the defender. If that position is obstructed, a side angle may preserve contact and scale better than forcing the camera through the wall. The fallback should be planned with actor visibility and screen direction in mind. It should not unexpectedly reverse the perceived attack direction or expose unfinished scenery that the main path concealed.

Separate camera placement from camera ownership. A valid alternate position still needs a clear owner, entry, completion, and cancellation path. On respawn or rejected start, the system should return to the appropriate normal camera behavior. This note does not assert the current implementation or provide a tested algorithm. It specifies the evidence needed before calling an adaptive camera robust.

Test a small geometry set: open ground, a wall behind either actor, a corner, and a height difference relevant to the move. Include a target that becomes invalid before the cinematic begins. Record whether the shot is adapted, rejected, or replaced by a simpler presentation. An honest rejection may be better than forcing a composition that hides contact or violates movement constraints.

Pass when essential action information survives the selected adverse setups and camera control returns correctly. Fail when the only proof is a single exported camera curve, when an obstruction is hidden with excessive zoom, or when cancellation leaves the player in a cinematic view. Keep the preferred shot and fallback decisions in the same production record so a future visual upgrade does not remove robustness accidentally.

**Prompt:** Define the shot's essential information, preferred composition, and geometry failure cases. Propose a simple fallback that preserves action direction. Separate placement from ownership and cleanup. Provide test cases without claiming that unrun camera logic works.

Related:
- [[11 Eyelines and screen direction in paired shots]]
- [[07 Root trajectory and body pose agreement]]
- [[28 Reduced-motion presentation equivalents]]
- [Competence benchmarks](BENCHMARKS.md)
- [Applicability hub](INDEX.md)
