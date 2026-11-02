---
title: "Security regression at interaction boundaries"
tags: [development, quality-assurance]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Security regression at interaction boundaries

Related: [Discipline index](INDEX.md) · [Risk based test selection](Risk%20based%20test%20selection.md) · [Multi client observation matrices](Multi%20client%20observation%20matrices.md) · [Remotes and events](../../../09%20Physics%20and%20Networking/SMASH%20Production/Remotes%20and%20events.md)

A visible button is not an authorization boundary. A client may request an action without using the intended UI, repeat it rapidly or provide stale and malformed values. A security regression test should begin with the server-owned rule: who may perform the action, in which state, against which object and with what allowed parameters.

Roblox's security guidance applies validation to client-triggered interactions, including more than remote calls. [Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary) The proposed SMASH suite tests harmlessly in a controlled environment: invalid targets, impossible timing, repeated requests and requests from a player outside the relevant match. Record expected rejection and ensure it leaves state unchanged.

Also test a legitimate request near each boundary so stronger validation does not break ordinary play. Inspect resource behavior under repeated rejection; a denied request should not create expensive temporary objects before it is denied. Avoid logging raw unbounded payloads or treating exploit detection as permission to collect unrelated player data. Keep authoritative damage, rewards and ownership server-controlled while presentation remains responsive. Passing these scenarios does not certify the whole game as secure, but it provides concrete evidence for the changed boundary and a repeatable check against future regressions.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
