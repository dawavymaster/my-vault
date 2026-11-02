---
title: "Skipping and resuming instruction safely"
tags: [development, product, player-onboarding ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Skipping and resuming instruction safely

Skipping instruction is a legitimate player choice, especially for someone returning on another device or joining friends. A skip should not leave the account in an ambiguous half-complete state or hide essential help permanently. Separate tutorial presentation progress from demonstrated skill and actual game unlocks.

For SMASH, a proposed flow should let players revisit concise guidance from an allowed context, without restoring the match-time M menu. Record which lessons have been shown, which actions have been demonstrated and which rewards have been granted. Those facts serve different purposes and should not be conflated.

Failure cases include skipping a reveal before a reward is saved, a reconnect restarting a lengthy introduction, or a partially completed movement lesson capturing controls in the lobby. Another is using skip as an irreversible declaration that the player will never need help again.

Validate interruption after every meaningful step: close, disconnect, device change, hero change and round transition. Check that the next session begins with coherent control ownership and an understandable route to help. Ask the player whether they feel free to continue playing. The ideal proposal preserves earned state and offers assistance when relevant, while allowing a confident player to reach the core experience without repeated compulsory explanations.

Research basis: [Roblox — Onboarding](https://create.roblox.com/docs/production/game-design/onboarding) — onboarding introduces essential actions and player goals; [Roblox — Data stores](https://create.roblox.com/docs/cloud-services/data-stores) — persistent inventory data and failed network writes require explicit handling. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [Player onboarding index](INDEX.md), [Hints that respond to demonstrated difficulty](Hints%20that%20respond%20to%20demonstrated%20difficulty.md), [Accessibility choices before overload](Accessibility%20choices%20before%20overload.md), [First-session goals and a clean stopping point](First-session%20goals%20and%20a%20clean%20stopping%20point.md)
