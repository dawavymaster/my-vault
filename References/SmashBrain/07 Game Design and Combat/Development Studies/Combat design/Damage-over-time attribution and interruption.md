---
title: "Damage-over-time attribution and interruption"
tags: [development, product, combat-design ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Damage-over-time attribution and interruption

Damage over time separates the action that caused an effect from the later moments that apply damage. That separation creates questions about attribution, eligibility and cleanup. Decide whether the effect persists through attacker departure, victim respawn, hero replacement or round end, using verified current rules before proposing changes.

For SMASH, a future audit should identify the originating combatant, move category and instance of the effect. Basic attacks and abilities may follow different historical balance paths, so classification must be explicit. A recurring visual effect should not imply repeated accepted damage when the victim is protected or the round has ended.

Failure cases include a defeated attacker receiving credit for an unrelated later effect, damage attaching to a new character instance after respawn, or several copies of one status bypassing an intended stacking rule. A lingering regular effect must not acquire stun or knockdown merely because it shares code with G.

Validate event histories with overlapping sources, cleansing if supported, death, reconnection and a final tick near the round cutoff. Compare health changes, assist attribution, sound and visual persistence. Include a case where the effect remains visible but damage is correctly rejected. The final design record should make the distinction understandable and specify cleanup ownership, rather than relying on an arbitrary timer to erase every edge case.

Research basis: [Roblox — Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary) — server validation is required for consequential client requests. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [Combat design index](INDEX.md), [Confirmed hits versus predicted contact](Confirmed%20hits%20versus%20predicted%20contact.md), [Simultaneous attacks and trade expectations](Simultaneous%20attacks%20and%20trade%20expectations.md), [Control denial audit for regular attacks](Control%20denial%20audit%20for%20regular%20attacks.md)
