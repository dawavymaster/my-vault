---
title: "Replay resistance for claims and completions"
tags: [development, engineering, security-and-abuse ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Replay resistance for claims and completions

## SMASH production guidance

A valid request can become abusive when replayed outside its original context. Bind consequential claims to a server-issued operation, actor or profile session, and the relevant round or period. A client-generated sequence can help organize requests, but it cannot establish that a reward was earned. The server needs its own evidence of the completed event.

For quests, use period and objective identity; for campaign results, use a run identity; for combat, use an accepted action and confirmed outcome. Deduplication state should be scoped to the lifetime of the consequence. Short-lived combat presentation history and durable purchase receipts need different retention policies.

A failure occurs when a reward endpoint accepts a previously valid round identifier after the player reconnects, granting the same completion again. Another is clearing all duplicate history on respawn even though the persistent operation remains retryable. Conversely, retaining an unbounded table of every rejected message can become a memory problem.

Validate a request repeated immediately, after acknowledgment loss, after respawn, after rejoin and after a period rollover. Confirm the original committed result can be returned safely where appropriate, while an unrelated new operation remains possible. Record why a duplicate was suppressed. This note concerns defensive protocol design and does not provide a bypass technique or assert a live exploit exists.

Basis: Update callbacks can support stable per-key deduplication decisions. [GlobalDataStore reference](https://create.roblox.com/docs/reference/engine/classes/GlobalDataStore). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Security and abuse](INDEX.md), [Idempotent transactions under ambiguous retries](../../../09%20Physics%20and%20Networking/Development%20Studies/Data%20and%20services/Idempotent%20transactions%20under%20ambiguous%20retries.md), [Sequence numbers and action identity](../../../09%20Physics%20and%20Networking/Development%20Studies/Networking/Sequence%20numbers%20and%20action%20identity.md), [Daily and weekly rollover without double claims](../../../09%20Physics%20and%20Networking/Development%20Studies/Data%20and%20services/Daily%20and%20weekly%20rollover%20without%20double%20claims.md), [Daily and weekly quests](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Daily%20and%20weekly%20quests.md)
