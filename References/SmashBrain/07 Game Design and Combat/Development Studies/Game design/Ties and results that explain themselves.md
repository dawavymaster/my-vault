---
title: "Ties and results that explain themselves"
tags: [development, product, game-design ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Ties and results that explain themselves

A result screen should settle the round's story. Specify the winning condition, tie treatment, credit attribution and participation eligibility before designing the celebration. If a mode resolves equal scores using another measure, players need a concise explanation; a hidden tiebreaker feels arbitrary even when computed consistently.

For a SMASH proposal, present three distinct concepts: placement, contribution and rewards. A player can lose placement while making useful progress. Keep those meanings separate in wording and layout so an earned reward is not mistaken for winning. Use the existing Theme089/Inked Steel hierarchy rather than introducing a new visual language for exceptional cases.

Failure cases include two clients celebrating different winners, a disconnected leader disappearing from the final order, or a delayed assist changing scores after the victory announcement. Another is a grand celebration for a nearly empty round that suggests a competitive achievement the match did not support.

Validate with a table of final events occurring around the cutoff: simultaneous defeats, a G ending after the timer, a departure and a late score confirmation. Define which authoritative snapshot determines the result, then ensure the displayed totals refer to that snapshot. Ask a reviewer unfamiliar with the rules to explain why the displayed winner won. Any explanation requiring hidden developer knowledge indicates missing product information.

Research basis: [Roblox — UI and UX design](https://create.roblox.com/docs/production/game-design/ui-ux-design) — information hierarchy should support the current player decision; [Roblox — Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary) — server validation is required for consequential client requests. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [Game design index](INDEX.md), [Round phases as player promises](Round%20phases%20as%20player%20promises.md), [Participation and contribution rewards](Participation%20and%20contribution%20rewards.md), [Ending a session without punishment](Ending%20a%20session%20without%20punishment.md)
