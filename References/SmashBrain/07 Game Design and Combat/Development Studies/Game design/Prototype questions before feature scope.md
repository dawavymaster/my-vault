---
title: "Prototype questions before feature scope"
tags: [development, product, game-design ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Prototype questions before feature scope

A prototype should answer a risky question before the team pays for a complete feature. “Build a training arena” is a scope statement; “Can a newcomer learn the difference between a blocked hit and a miss?” is an investigable question. Choose the smallest representation that can reveal the uncertainty.

For SMASH, paper states can test round explanations or shop comprehension, while combat feel eventually requires an authorized playable comparison. Do not mistake a paper timing exercise for evidence that latency or animation works. Keep a list of assumptions deliberately omitted from the prototype, including current hero versions and platform-specific input behavior.

Failure cases include polishing a throwaway experiment until removing it feels wasteful, or using placeholder behavior that violates the owner's rules and then treating it as the new baseline. A prototype that adds regular-move stun cannot validate the approved G-only control model.

Before running a future test, write what observation would support the idea, what would reject it and what would remain inconclusive. Keep the original comparison available. Record participant familiarity and the exact task they attempted. End with a decision: proceed to a narrower implementation proposal, revise the question, or stop. A prototype earns its value by reducing uncertainty, including when the answer is that the feature should not be built.

Research basis: [Roblox — Prototyping](https://create.roblox.com/docs/production/game-design/prototyping) — narrow prototypes investigate rules and edge cases. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Local foundation: [Controlled comparisons and useful conclusions](../../../14%20Studio%20Production/Knowledge/Concepts/Controlled%20comparisons%20and%20useful%20conclusions.md) — uses the existing comparison discipline to define a small prototype.

Related: [Game design index](INDEX.md), [The repeatable fight decision loop](The%20repeatable%20fight%20decision%20loop.md), [Roster slices for useful playtests](Roster%20slices%20for%20useful%20playtests.md), [Design change records that preserve intent](Design%20change%20records%20that%20preserve%20intent.md)
