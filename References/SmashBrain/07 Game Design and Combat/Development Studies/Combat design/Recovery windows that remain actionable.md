---
title: "Recovery windows that remain actionable"
tags: [development, product, combat-design ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Recovery windows that remain actionable

Recovery creates a cost for committing to an attack, but a theoretical opening is not useful if an opponent cannot perceive or reach it. Evaluate recovery as a relationship between spacing, facing, available movement and the defender's own action startup. Avoid declaring a universal duration before observing those dependencies.

For SMASH, preserve approved locomotion while testing whether a missed regular move gives the opponent a meaningful choice. That choice may be repositioning, escaping or starting an attack; it need not be a guaranteed damaging punish. G sequences need their own rules because they alone may stun or knock down.

Failure cases include an attack whose movement always carries it beyond retaliation, a visually finished animation that still rejects inputs, or an active damage region lingering after the attacker appears safe to approach. Shortening all recovery can make the game busy while removing the reason to anticipate opponents.

Validate from multiple starting distances and approach angles. Have the defender attempt several responses after a clearly missed action, then record which were accepted and which were realistically perceivable. Repeat with network variation and different input devices. The proposed change should name the specific mismatch, such as unreadable end state or unreachable spacing, rather than treating every complaint about slowness as a request to erase commitment.

Research basis: [Riot — Quick Gameplay Thoughts, September 1, 2022](https://www.leagueoflegends.com/en-us/news/dev/quick-gameplay-thoughts-9-1/) — exciting player moments can conflict with opponent counterplay; [Roblox — Studio testing modes](https://create.roblox.com/docs/studio/testing-modes) — device and network simulation support controlled testing. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Local foundation: [Startup threat and recovery as promises](../../../14%20Studio%20Production/Knowledge/Concepts/Startup%20threat%20and%20recovery%20as%20promises.md) — tests whether an apparent opening is reachable and perceivable.

Related: [Combat design index](INDEX.md), [Attack timelines as an evidence table](Attack%20timelines%20as%20an%20evidence%20table.md), [Non-damaging mobility and combat value](Non-damaging%20mobility%20and%20combat%20value.md), [Block and parry outcome vocabulary](Block%20and%20parry%20outcome%20vocabulary.md)
