---
title: "Clock domains for cooldowns deadlines and presentation"
tags: [development, engineering, networking ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Clock domains for cooldowns deadlines and presentation

## SMASH production guidance

A game has several kinds of time: server authority deadlines, local animation elapsed time, persistent calendar periods and estimates used to align clients. Mixing them creates subtle errors. Store cooldown expiry in the authoritative server's chosen time domain, and send enough information for the client to display remaining time. A client display reaching zero must not independently authorize a cast.

For cinematics, presentation can derive phase from a shared start timestamp rather than accumulating many local waits. For daily shop rollover, use the server's calendar policy rather than a device clock. Keep monotonic elapsed-time measurements separate from human-readable dates in logs. Document units beside every protocol field so seconds and milliseconds cannot silently mix.

A likely failure is subtracting a local process clock from a server timestamp. Another is treating clock synchronization as proof of a client's honesty. Even a useful shared estimate does not validate a remote command or justify historical hit acceptance. Existing GameClock notes should be compared with current source before replacing any clock service.

Validate late join, long frame pauses, device clock changes and a cinematic received after its start. Inspect whether countdowns converge and expired actions remain rejected. Measure clock-estimate error separately from network transit and render delay. A clock API can aid synchronization; it cannot promise every client displays an event on the exact same frame.

Basis: GetServerTimeNow supplies an approximate server clock on clients. [Workspace time reference](https://create.roblox.com/docs/reference/engine/classes/Workspace#GetServerTimeNow). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Networking](INDEX.md), [Cinematic synchronization with phase and cancellation](Cinematic%20synchronization%20with%20phase%20and%20cancellation.md), [Lag compensation as a bounded fairness decision](Lag%20compensation%20as%20a%20bounded%20fairness%20decision.md), [Sequence numbers and action identity](Sequence%20numbers%20and%20action%20identity.md), [Remotes and events](../../SMASH%20Production/Remotes%20and%20events.md)
