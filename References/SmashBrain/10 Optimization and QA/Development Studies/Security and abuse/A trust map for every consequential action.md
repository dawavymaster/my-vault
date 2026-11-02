---
title: "A trust map for every consequential action"
tags: [development, engineering, security-and-abuse ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# A trust map for every consequential action

## SMASH production guidance

Security review becomes concrete when it follows a valuable action from request to consequence. List the entry point, untrusted fields, authoritative facts, mutation owner and observable result for combat, shop purchases, pack opening, quest claims, hero selection and admin commands. Include world interactions and callbacks, not only named RemoteEvents.

For each path, ask what the client is allowed to choose and what the server must derive. A client can request an eligible hero; it cannot grant itself release access. A client can aim an attack; it cannot choose final damage or a G-only control effect. An authenticated user still supplies untrusted input, and a hidden menu is not an authorization boundary.

A failure occurs when one alternate path bypasses the shared validator. The ordinary shop button is safe, but a convenience equip command accepts any owned-looking identifier; the player remote checks cooldowns, but an admin test hook is callable publicly. Documenting only the main path leaves these gaps invisible.

Validate the trust map against current code by tracing each server entry point to its final mutation. Mark missing guards and duplicate implementations, then prioritize fixes by possible consequence and reachability. Keep this research separate from a vulnerability claim: no live server or script audit was performed here, so the map is a method and a project-specific checklist for future authorized inspection.

Basis: Client state and traffic must be treated as untrusted. [Security and cheat mitigation tactics](https://create.roblox.com/docs/scripting/security/security-tactics). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Security and abuse](INDEX.md), [Structural validation before expensive work](Structural%20validation%20before%20expensive%20work.md), [Release and entitlement gates on the server](Release%20and%20entitlement%20gates%20on%20the%20server.md), [Admin commands with narrow capabilities](Admin%20commands%20with%20narrow%20capabilities.md), [Remotes and events](../../../09%20Physics%20and%20Networking/SMASH%20Production/Remotes%20and%20events.md)
