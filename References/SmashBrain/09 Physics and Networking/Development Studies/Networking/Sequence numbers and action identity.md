---
title: "Sequence numbers and action identity"
tags: [development, engineering, networking ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Sequence numbers and action identity

## SMASH production guidance

Repeated or delayed messages need an application-level identity even when the transport is reliable. Give an action a server-recognized identifier within an actor generation, and use a bounded sequence for successive input phases. A press, aim update and release should belong to the same action rather than being interpreted as unrelated requests that happen to arrive nearby in time.

Specify which messages replace previous state and which represent one-time transitions. A newer aim sample can supersede an older sample; an accepted purchase or confirmed hit cannot simply be dropped because a later cosmetic message arrived. Keep sequence spaces scoped by purpose so a high-rate aim stream does not invalidate a low-rate control command.

A failure occurs when a release is retried after an acknowledgment is lost. Without deduplication, it may start another cast; with overly broad deduplication, it may suppress a genuinely new cast after respawn. Include actor generation and retain only the bounded history needed for the protocol's retry window.

Proposed validation should replay accepted messages, swap adjacent aim samples, delay an old release into a new round, and wrap or reset the local sequence through a documented policy. Check both authoritative outcomes and acknowledgment behavior. The protocol should converge to a clear state rather than leave the client waiting indefinitely for a request the server has already discarded.

Basis: Different remote types lack a shared ordering guarantee. [Remote events and callbacks](https://create.roblox.com/docs/scripting/events/remote). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Networking](INDEX.md), [Combat intent as the network contract](Combat%20intent%20as%20the%20network%20contract.md), [Unreliable streams for replaceable presentation state](Unreliable%20streams%20for%20replaceable%20presentation%20state.md), [Actor generations prevent stale network actions](Actor%20generations%20prevent%20stale%20network%20actions.md), [Remotes and events](../../SMASH%20Production/Remotes%20and%20events.md)
