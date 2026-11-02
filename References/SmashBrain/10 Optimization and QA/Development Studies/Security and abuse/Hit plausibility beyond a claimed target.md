---
title: "Hit plausibility beyond a claimed target"
tags: [development, engineering, security-and-abuse ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Hit plausibility beyond a claimed target

## SMASH production guidance

A client naming a target is a suggestion, not evidence of a hit. The server should validate the accepted action, actor state, target eligibility, plausible reach and relevant obstruction policy before applying damage. Use the move's approved geometry and timing; a broad universal distance tolerance can accidentally buff every attack.

Separate candidate discovery from final acceptance. A client may help identify a likely opponent for responsiveness, but the server resolves the current actor incarnation and checks whether the action could affect it. Target protection, lobby state, team rules and cinematic ownership must be considered alongside spatial checks. Only G may produce stun or knockdown even when a non-G impact looks dramatic.

A failure occurs when an old target Instance remains alive as a cinematic remnant and is accepted as the current roster actor. Another is trusting a touch event from client-owned physics without checking the attack context. Query filters also matter: cosmetic debris should not randomly block a valid strike, while actual cover must not be ignored accidentally.

Validate targets behind cover, beyond reach, newly respawned, protected, retired and in another arena. Compare server query records with the approved move's intended volume. For latency compensation, use an explicit bounded policy rather than enlarging every hitbox until complaints disappear. No current hit validator was modified or runtime-tested in this pass.

Basis: Client-owned touch reports require server validation. [Network ownership](https://create.roblox.com/docs/physics/network-ownership). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Security and abuse](INDEX.md), [Finite numbers units and range validation](Finite%20numbers%20units%20and%20range%20validation.md), [Lag compensation as a bounded fairness decision](../../../09%20Physics%20and%20Networking/Development%20Studies/Networking/Lag%20compensation%20as%20a%20bounded%20fairness%20decision.md), [Projectiles with separate visual and hit lifetimes](../../../09%20Physics%20and%20Networking/Development%20Studies/Networking/Projectiles%20with%20separate%20visual%20and%20hit%20lifetimes.md), [Arena combat and counterplay](../../../14%20Studio%20Production/Knowledge/Topics/Arena%20combat%20and%20counterplay.md)
