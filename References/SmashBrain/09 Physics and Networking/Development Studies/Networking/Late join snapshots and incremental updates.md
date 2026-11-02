---
title: "Late join snapshots and incremental updates"
tags: [development, engineering, networking ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Late join snapshots and incremental updates

## SMASH production guidance

A new client cannot reconstruct a match reliably from events that happened before its listeners existed. Give it a current snapshot containing the match generation, phase, relevant roster and authoritative deadlines, then reconcile subsequent updates using a revision. Keep historical one-shot effects out of the snapshot unless their current phase still matters to the joining player.

Define the boundary between snapshot capture and incremental updates. The client may buffer updates while applying the snapshot, then ignore revisions already represented by it. Avoid sending an entire internal server table; expose a deliberately small public view. Inventory, permission and moderation data should not become public merely because the same actor record contains them.

The failure case is a late joiner applying a stale snapshot after a newer round-start message. They see the wrong map or countdown while the server considers them in the next match. A revision without a generation can also collide after a restart. The client should reject snapshots from an older context and request a fresh view through a bounded recovery path.

Proposed tests join during voting, map readiness, active FFA, results and a cinematic. Delay the snapshot and interleave updates deliberately. Confirm the player receives their own selected hero and zero inherited bot score, and that current public-release restrictions remain enforced on the server.

Basis: Remote messages communicate updates across client and server. [Remote events and callbacks](https://create.roblox.com/docs/scripting/events/remote). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Networking](INDEX.md), [Sequence numbers and action identity](Sequence%20numbers%20and%20action%20identity.md), [Actor generations prevent stale network actions](Actor%20generations%20prevent%20stale%20network%20actions.md), [Interest management by gameplay relevance](Interest%20management%20by%20gameplay%20relevance.md), [Match flow](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Match%20flow.md)
