---
title: "Combat design development index"
tags: [development, product, index]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Combat design

Production questions for SMASH Universe. These are researched proposals, not evidence of current live behavior. Owner-approved locomotion, G-only stun/knockdown and Theme089/Inked Steel remain constraints. Source pages were read on 2026-10-15; older creator articles are version-scoped design explanations. Tests below are proposed investigations, not completed runs.

- [Attack timelines as an evidence table](Attack%20timelines%20as%20an%20evidence%20table.md) — Combat tuning becomes unreliable when input time, visible contact and accepted damage are described as one event.
- [Control denial audit for regular attacks](Control%20denial%20audit%20for%20regular%20attacks.md) — The G-only stun and knockdown rule must be evaluated by effect, not by variable name.
- [Hit geometry and visible attack promises](Hit%20geometry%20and%20visible%20attack%20promises.md) — An attack's visible footprint is a promise about where danger exists.
- [Confirmed hits versus predicted contact](Confirmed%20hits%20versus%20predicted%20contact.md) — Fast feedback and trustworthy feedback are different requirements.
- [Recovery windows that remain actionable](Recovery%20windows%20that%20remain%20actionable.md) — Recovery creates a cost for committing to an attack, but a theoretical opening is not useful if an opponent cannot perceive or reach it.
- [Block and parry outcome vocabulary](Block%20and%20parry%20outcome%20vocabulary.md) — A defensive action needs a distinct explanation for starting too early, starting too late, facing the wrong way and successfully reducing or rejecting damage.
- [Input buffering and unintended commitments](Input%20buffering%20and%20unintended%20commitments.md) — Input buffering can help players act smoothly after recovery, but it can also execute an intention that is no longer valid.
- [Cooldown clarity after rejected actions](Cooldown%20clarity%20after%20rejected%20actions.md) — A cooldown communicates both availability and the cost of a previous action.
- [G initiation and victim participation](G%20initiation%20and%20victim%20participation.md) — A cinematic G affects more than its user.
- [Outnumbered fights and stacked pressure](Outnumbered%20fights%20and%20stacked%20pressure.md) — Free-for-all combat changes the cost of every commitment because a third fighter can enter at any moment.
- [Non-damaging mobility and combat value](Non-damaging%20mobility%20and%20combat%20value.md) — A movement action can have substantial combat value without dealing damage.
- [Grapple eligibility as a readable contract](Grapple%20eligibility%20as%20a%20readable%20contract.md) — A grapple targeting indicator promises that a specific movement can occur.
- [Damage-over-time attribution and interruption](Damage-over-time%20attribution%20and%20interruption.md) — Damage over time separates the action that caused an effect from the later moments that apply damage.
- [Projectile cover and line-of-sight rules](Projectile%20cover%20and%20line-of-sight%20rules.md) — Players need to understand whether a projectile is blocked by the cover they can see.
- [Target selection during crowded fights](Target%20selection%20during%20crowded%20fights.md) — Target assistance should help the player express an intention, not secretly replace that intention.
- [Simultaneous attacks and trade expectations](Simultaneous%20attacks%20and%20trade%20expectations.md) — Two attacks can appear simultaneous while arriving at the authoritative system in different orders.
- [Hit stop without hidden gameplay locks](Hit%20stop%20without%20hidden%20gameplay%20locks.md) — The owner wants fast, punchy combat with short beats rather than prolonged slow motion.
- [Cosmetic parity in competitive readability](Cosmetic%20parity%20in%20competitive%20readability.md) — A cosmetic can change competitive behavior without changing a damage value.

Related: [Development home](../../../14%20Studio%20Production/Knowledge/Development/INDEX.md), [Knowledge home](../../../14%20Studio%20Production/Knowledge/INDEX.md), [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)

Project context: [Control and feedback history](../../SMASH%20Systems/Camera%20and%20controls.md), [G-only control and locomotion constraints](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md). Historical notes locate decisions and systems; they are not current-code verification.

<!-- development:specialist -->
## Specialist and cross-discipline work

[Combat Design Specialist](../../../14%20Studio%20Production/Agents/Combat%20Design%20Specialist.md) applies this research with focused retrieval, deliverables and a competency challenge. Use [Production routes](../../../14%20Studio%20Production/Knowledge/Development/Production%20routes.md) when a problem spans multiple disciplines.
<!-- /development:specialist -->

<!-- motion-atlas-topic-routes -->
## Related source and production routes

- [Character comparisons](../../../14%20Studio%20Production/Motion%20Atlas/Production%20Bridges/05%20Character%20identity%20survives%20the%20same%20movement%20problem.md)
- [Character profiles](../../../04%20Characters%20and%20Pop%20Culture/Motion%20Atlas/Character%20Combat%20Profiles/INDEX.md)
<!-- /motion-atlas-topic-routes -->
