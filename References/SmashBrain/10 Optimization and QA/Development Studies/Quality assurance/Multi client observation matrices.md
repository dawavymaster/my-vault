---
title: "Multi client observation matrices"
tags: [development, quality-assurance]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Multi client observation matrices

Related: [Discipline index](INDEX.md) · [Behavior oracles before automation](Behavior%20oracles%20before%20automation.md) · [Network adversity without changing rules](Network%20adversity%20without%20changing%20rules.md) · [Remotes and events](../../../09%20Physics%20and%20Networking/SMASH%20Production/Remotes%20and%20events.md)

A multiplayer event has several legitimate viewpoints. The attacker, target, bystander and late observer may receive different presentation, but they should not disagree about the authoritative outcome. Create a matrix with roles across columns and event stages down rows: request, acceptance, visible startup, contact, cancellation and cleanup.

Roblox's multi-client testing mode supports comparing client perspectives. [Studio testing modes](https://create.roblox.com/docs/studio/testing-modes) Use separate observations rather than treating the server view as a substitute for what a player sees. For one approved ability, note which cues are local predictions, which follow confirmation and which observers should never receive. This makes duplicate playback and missing cleanup easier to locate.

Run the sequence with a participant joining late, leaving during an effect and respawning while another client still watches. Include a rejected attack and compare whether anyone sees a damaging impact that did not occur. A local visual difference may be intentional, but it should be documented. Capture role and time with each screenshot or log; unlabeled windows quickly make evidence ambiguous. Preserve privacy boundaries for personal UI and rewards. The goal is consistent meaning across roles, not identical pixels on every screen or unnecessary broadcasting of all state to every participant.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
