---
title: Horror design with readable uncertainty
date: 2026-10-24
tags: [smash, professional-library, genre-horror, design, optimization]
type: applied-study
implementation: false
---

# Horror design with readable uncertainty

Evidence context: [Microsoft XAG 117](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/117) (primary accessibility guideline text); [Roblox performance guidance](https://create.roblox.com/docs/performance-optimization/improve) (selected primary technical sections); [Valve playtesting presentation](https://cdn.fastly.steamstatic.com/apps/valve/2009/GDC2009_ValvesApproachToPlaytesting.pdf) (previously read primary presentation text). See [source boundaries](SOURCES.md). Methods and examples below are original proposals, not measured SMASH outcomes.

Horror depends on uncertainty, but uncertainty about the game rules is different from uncertainty about the threat. A useful horror prototype lets the player understand what they are trying to do while remaining unsure about danger, timing, or consequences. This is a reusable genre exercise, not a proposal to turn SMASH into a horror game or a claim about a particular commercial title's production methods.

Define a loop such as investigate, interpret a clue, choose a route, risk exposure, and reach temporary safety. Decide which information is intentionally withheld and which must remain reliable. If a door looks usable but has no interaction feedback, the result may be confusion rather than tension. A threat can remain mysterious while the player's controls, objectives, and recovery options are understandable.

Prototype one corridor with two routes and a clue that changes their perceived risk. Use simple geometry and a restrained audio plan before detailed art. Ask players what they believe the clue means and what they think will happen next. Do not explain the intended fear response beforehand. A startled reaction alone does not establish sustained tension or meaningful choice; observe whether the player forms and revises a useful hypothesis.

Review accessibility without assuming that stronger discomfort is always better horror. Offer appropriate control over optional camera motion, visual distractions, and audio presentation while preserving the information needed to play. Avoid treating photosensitivity or motion discomfort as desirable intensity. The exact settings require scoped testing and do not constitute a medical assurance. Important objectives should not depend on one sensory channel without a considered alternative.

Optimization should protect timing and atmosphere rather than maximize decorative density. Measure lighting, sound activity, repeated logic, and scene complexity under the actual encounter. A stall at the wrong moment can destroy suspense or make a threat unfair. Compare the same route and event sequence before and after a change. Preserve essential cues when reducing environmental detail or optional effects.

QA should include repeated attempts, a player who misses the clue, returning to a previously visited area, and interruption during a scripted event. Check that the experience does not become unwinnable because the player chose an unexpected but reasonable path. Repeated failure should provide enough information to support learning without exposing every mystery immediately. Respect the player's ability to pause or leave where the game's structure permits it.

Pass when the intended uncertainty produces understandable decisions and the technical presentation supports the planned rhythm. Fail when progress depends on guessing an invisible rule, when every scare uses the same pattern, or when performance spikes become accidental punishment. Record observed reactions without claiming universal fear or engagement.

**Prompt:** Separate intended mystery from unclear rules. Build one clue-route-threat prototype, test player interpretation, and preserve essential cues under a measured lower-cost presentation. Review accessibility and recovery without removing the intended atmosphere.

Related:
- [[28 Reduced-motion presentation equivalents]]
- [[30 Performance experiments with comparable scenes]]
- [[32 Recruitment blind spots in player research]]
- [Competence benchmarks](BENCHMARKS.md)
- [Applicability hub](INDEX.md)
