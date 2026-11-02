---
title: "Lag compensation as a bounded fairness decision"
tags: [development, engineering, networking ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Lag compensation as a bounded fairness decision

## SMASH production guidance

Accepting a client's historical view can make attacks feel fairer to that player while making dodges feel worse to the defender. Any lag compensation proposal needs an explicit fairness policy before an implementation. Define which attacks qualify, which historical facts are recorded, how old a request may be, and how current world changes affect evaluation. Do not treat client timestamps as trustworthy evidence.

For SMASH, start with a narrow diagnostic study of one existing attack family. Record server-observed positions and action states with generations, then compare uncompensated and proposed historical queries offline. Keep the approved move ranges, cooldowns and G-only stun/knockdown rule unchanged. A historical hit must still pass permission, alive-state and action legality checks.

A failure occurs when rewind evaluates an old target body after that actor respawned, or ignores a wall created after the recorded position. Another is granting unlimited rewind to a client claiming extreme delay. Bound history and policy deliberately, and record which uncertainty caused a rejection.

Validate paired attacker and defender scenarios: crossing cover, dashing out of range, dying during transit, changing arena and simultaneous attacks. Compare disagreement rates and player-visible outcomes, not just the attacker's hit percentage. This is a proposed application policy, not a claim that Roblox automatically supplies a complete fighting-game rewind system or that the current game uses one.

Basis: Client timing and context require server validation. [Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Networking](INDEX.md), [Clock domains for cooldowns deadlines and presentation](Clock%20domains%20for%20cooldowns%20deadlines%20and%20presentation.md), [Combat intent as the network contract](Combat%20intent%20as%20the%20network%20contract.md), [A latency laboratory for combat disagreements](A%20latency%20laboratory%20for%20combat%20disagreements.md), [Arena combat and counterplay](../../../14%20Studio%20Production/Knowledge/Topics/Arena%20combat%20and%20counterplay.md)
