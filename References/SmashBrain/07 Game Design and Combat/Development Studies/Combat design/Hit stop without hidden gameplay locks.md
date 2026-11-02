---
title: "Hit stop without hidden gameplay locks"
tags: [development, product, combat-design ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Hit stop without hidden gameplay locks

The owner wants fast, punchy combat with short beats rather than prolonged slow motion. Hit stop can be discussed as a presentation technique, but its scope must be explicit: pausing a visual layer, delaying an attacker, freezing a victim or changing the whole simulation are different behaviors. Only G may stun or knock down in SMASH.

A proposed regular-hit treatment should therefore avoid converting a visual accent into a victim control lock. Consider whether sound, pose contrast, a brief effect peak or a camera accent can communicate impact within approved behavior. Preserve existing locomotion and do not restart reverted smoothing experiments under a new name.

Failure occurs when each hit is individually brief but repeated hits make the defender effectively motionless. Another failure is a local pause that lets collision continue invisibly, so damage occurs at a pose the player cannot see. Camera shake can also hide the opponent's next action while technically leaving controls enabled.

Validate ordinary and rapid-hit sequences from both players' views. During the accent, test movement and defense acceptance as well as visible motion. Compare a presentation-only candidate against the current baseline at normal speed. Record whether impact feels clearer and whether the next threat remains readable. A successful result must satisfy both questions; added punchiness alone is insufficient if it compromises the control boundary.

Research basis: [Riot — Clarity in League](https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/) — recognition, effect hierarchy and hitbox readability are clarity concerns; [Riot — Quick Gameplay Thoughts, September 1, 2022](https://www.leagueoflegends.com/en-us/news/dev/quick-gameplay-thoughts-9-1/) — exciting player moments can conflict with opponent counterplay. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [Combat design index](INDEX.md), [Control denial audit for regular attacks](Control%20denial%20audit%20for%20regular%20attacks.md), [Attack timelines as an evidence table](Attack%20timelines%20as%20an%20evidence%20table.md), [Outnumbered fights and stacked pressure](Outnumbered%20fights%20and%20stacked%20pressure.md)
