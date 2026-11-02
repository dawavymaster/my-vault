---
title: "Language-light instruction with precise meaning"
tags: [development, product, player-onboarding ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Language-light instruction with precise meaning

Visual instruction can reduce reading burden, but a symbol is not automatically universal. An arrow may indicate movement, attention or selection depending on placement. Pair a clear visual demonstration with concise text when the consequence matters, especially for purchases, readiness and actions that consume a resource.

For SMASH, use the approved comic caption style and actual control symbols for the current device. Keep hero names and gameplay terms consistent across cards, HUD and lessons. A future localization pass should translate complete instructional meaning, rather than assembling fragments around an English key name or word order.

Failure cases include an arrow pointing to the player's own character instead of the destination, a gesture tutorial that assumes touch while a controller is active, or a shortened translation losing the word that explains a restriction. A visual-only lesson can also be inaccessible when its important cue has insufficient contrast.

Validate each instruction by asking a newcomer to demonstrate its meaning without reading additional help. Then review translated versions with fluent readers and test longer strings inside the approved chrome. Include error and unavailable states, where precise wording matters most. Record whether confusion comes from language, visual placement or the underlying rule before replacing text with more animation.

Research basis: [Roblox — Localization](https://create.roblox.com/docs/production/localization) — automatic and manual translation are supported workflows; [Roblox — Onboarding techniques](https://create.roblox.com/docs/production/game-design/onboarding-techniques) — contextual instruction and timed hints are onboarding techniques. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [Player onboarding index](INDEX.md), [Teaching movement while preserving locomotion](Teaching%20movement%20while%20preserving%20locomotion.md), [Accessibility choices before overload](Accessibility%20choices%20before%20overload.md), [Cooldown hints and failed attempts](Cooldown%20hints%20and%20failed%20attempts.md)
