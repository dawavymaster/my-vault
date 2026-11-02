---
title: "Accessibility choices before overload"
tags: [development, product, player-onboarding ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Accessibility choices before overload

A player who needs reduced motion, clearer text or quieter speech should be able to find those choices before the experience becomes overwhelming. At the same time, an opening screen full of settings can delay the first useful action. Design a short path to relevant preferences while preserving a direct route into play.

For SMASH, distinguish platform preferences from proposed in-game controls and verify which are already honored. Keep the approved visual baseline and prepare accommodations as explicit design states. Do not claim that a single toggle addresses every camera, effect, audio and typography concern.

Failure cases include a dramatic mandatory introduction before the player can reduce motion, a settings label too small to read, or turning off speech also removing essential combat cues. Another is losing a chosen preference at respawn because the setting is tied only to a temporary interface object.

Validate the first-session flow with larger text, reduced motion and sound-off scenarios in a future authorized test. Check that focus, control access and instructional meaning remain intact. Include changing a preference after entering the lobby and returning on another device. The proposal should make options discoverable and persistent where intended, while documenting remaining limitations honestly rather than declaring the whole experience accessible from a settings screenshot.

Research basis: [Roblox — Accessibility guidelines](https://create.roblox.com/docs/production/publishing/accessibility) — non-color cues and player accessibility preferences matter; [Roblox — Gamepad input](https://create.roblox.com/docs/input/gamepad) — gamepad support includes input detection and controller emulation. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [Player onboarding index](INDEX.md), [Skipping and resuming instruction safely](Skipping%20and%20resuming%20instruction%20safely.md), [Language-light instruction with precise meaning](Language-light%20instruction%20with%20precise%20meaning.md), [The first actionable moment](The%20first%20actionable%20moment.md)
