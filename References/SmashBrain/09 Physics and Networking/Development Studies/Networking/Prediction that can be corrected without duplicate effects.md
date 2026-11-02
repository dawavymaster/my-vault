---
title: "Prediction that can be corrected without duplicate effects"
tags: [development, engineering, networking ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Prediction that can be corrected without duplicate effects

## SMASH production guidance

Responsive feedback may begin before the server confirms a command, but prediction must remain reversible. For a future SMASH networking investigation, classify feedback by consequence: local button response and a provisional windup can be predicted; damage, rewards, control effects and opponent reactions require authoritative resolution. Keep the predicted action linked to the eventual accepted or rejected command identifier.

Reconciliation should compare state, not blindly replay the entire action. On acceptance, promote the provisional effect or align its phase; on rejection, stop it cleanly and restore the correct input state. A confirmed effect arriving after a predicted one must not produce a second sound, camera impulse or cooldown animation. Preserve the owner's existing move feel while evaluating any prediction strategy.

The difficult failure is a predicted movement that carries the local actor through a wall before rejection. Cosmetic prediction has lower correction cost than arbitrary physical prediction. Any movement prediction proposal needs a separate authority and collision study, including the current Roblox networking mode and approved movement controller.

Validate with rejection caused by cooldown, death, hero change and round transition under simulated latency. Compare local responsiveness with correction magnitude and duplicate feedback counts. Include another observer's view, since an attractive local result can still look wrong remotely. No prediction framework was installed or tested in this research pass.

Basis: RemoteEvents support asynchronous command communication. [Remote events and callbacks](https://create.roblox.com/docs/scripting/events/remote). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Networking](INDEX.md), [Combat intent as the network contract](Combat%20intent%20as%20the%20network%20contract.md), [Remote fighter interpolation without changing move timing](Remote%20fighter%20interpolation%20without%20changing%20move%20timing.md), [Result events after authoritative mutation](../../../08%20Scripting%20and%20APIs/Development%20Studies/Luau%20architecture/Result%20events%20after%20authoritative%20mutation.md), [Confirmed outcomes and visual feedback](../../../14%20Studio%20Production/Knowledge/Concepts/Confirmed%20outcomes%20and%20visual%20feedback.md)

<!-- development:bridge -->
## Cross-discipline consequence

[Audio event timing and visual contact](../../../12%20Audio%20and%20Voice/Development%20Studies/Audio/Audio%20event%20timing%20and%20visual%20contact.md) — Predicted motion and confirmed impact need separate sound/event ownership.
<!-- /development:bridge -->
