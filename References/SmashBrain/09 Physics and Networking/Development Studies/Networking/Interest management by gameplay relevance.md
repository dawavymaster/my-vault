---
title: "Interest management by gameplay relevance"
tags: [development, engineering, networking ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Interest management by gameplay relevance

## SMASH production guidance

Broadcasting every cosmetic event to every client spends bandwidth and attention on information they cannot use. Define audiences by gameplay relevance: the acting player, nearby observers, cinematic participants, spectators and global match viewers. Server authority remains global where required, but presentation can be scoped. Do not use distance alone when a spectator camera or ultimate needs information from another location.

For SMASH, distinguish arena combat from lobby activity and distant pre-placed maps. A local sound or debris cue should not create a jumble across unrelated fights. A scoreboard update may need the whole roster, while a weapon trail usually needs only relevant observers. Audience decisions should use server-known match and spectator state.

A failure appears when a client moves into range halfway through a sustained effect and never saw its start. Either send current phase on relevance entry or design the effect to tolerate missing its beginning. Another is leaking private data through a convenient global broadcast. Audience selection belongs beside the payload contract, not as an afterthought in rendering code.

Validate with participants in the lobby, separate arena regions and spectator mode. Count recipients and messages, then inspect whether observers still receive all necessary threats and confirmations. This note concerns application messages; it does not authorize enabling streaming or changing the owner's preference that maps remain visibly loaded.

Basis: Remote APIs support targeted client delivery. [Remote events and callbacks](https://create.roblox.com/docs/scripting/events/remote). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Networking](INDEX.md), [Late join snapshots and incremental updates](Late%20join%20snapshots%20and%20incremental%20updates.md), [Bandwidth budgets based on scene consequences](Bandwidth%20budgets%20based%20on%20scene%20consequences.md), [Cinematic synchronization with phase and cancellation](Cinematic%20synchronization%20with%20phase%20and%20cancellation.md), [Remotes and events](../../SMASH%20Production/Remotes%20and%20events.md)
