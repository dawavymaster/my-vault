---
title: "Design change records that preserve intent"
tags: [development, product, game-design ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Design change records that preserve intent

A design proposal should preserve the reason for a change, not just its newest numbers. Record the observed problem, affected player decision, current verified behavior, proposed behavior and evidence that would justify acceptance. This prevents later researchers from treating an abandoned experiment or old export as current design authority.

For SMASH, every proposal should state whether it touches locomotion, G-only control effects, approved UI values, release availability or economy promises. Those are dependencies, not invitations to expand scope. When the problem is purely explanatory, consider a copy or feedback proposal before assuming the underlying mechanic must change.

Failure occurs when a tuning table is copied without its context, or when a visually impressive reference becomes an instruction to replace approved behavior. Another common problem is calling a change “balance” when its real aim is animation readability or platform accessibility; each requires different validation.

Validate the record by handing it to someone who did not attend the discussion. They should be able to identify what stays fixed, which uncertainty the proposed test resolves and what evidence would cause the team to reject the change. Link current source inspection separately from historical notes. Close the record with the actual result and remaining limitations only after work occurs, so research guidance never masquerades as a successful runtime test.

Research basis: [Roblox — Prototyping](https://create.roblox.com/docs/production/game-design/prototyping) — narrow prototypes investigate rules and edge cases. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [Game design index](INDEX.md), [Prototype questions before feature scope](Prototype%20questions%20before%20feature%20scope.md), [Roster slices for useful playtests](Roster%20slices%20for%20useful%20playtests.md), [Player choice and avoidable friction](Player%20choice%20and%20avoidable%20friction.md)
