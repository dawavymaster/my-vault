---
title: "Actor generations prevent stale network actions"
tags: [development, engineering, networking ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Actor generations prevent stale network actions

## SMASH production guidance

A user account, a roster slot and a character incarnation are different identities. Network messages must distinguish them. A player can respawn with the same account and hero; a bot slot can be replaced by a human; a cinematic can retain an old rig after the slot is retired. An account or model name alone cannot identify which incarnation a message belongs to.

Assign a generation when an actor enters a meaningful new lifecycle and carry it through action identifiers, presentation handles and snapshots. Resolve the current actor record on the server, then compare the generation before applying a command. On clients, an old effect completion should release only the resources it owns, even if a newer actor has the same display name.

A failure occurs when a delayed aim or release message operates on the newly spawned character. Another is a late scoreboard update restoring a departed bot row because the old rig still exists for a finisher. Roster membership and rig lifetime must remain separate in the public state model.

Validate rapid death-respawn, hero selection changes, bot replacement, late join and arena transitions with delayed messages from each earlier context. Inspect both rejection reasons and visual cleanup. Do not reset a generation merely because a UI reconnects; identity should follow authoritative lifecycle events. This extends the existing historical bot-replacement design without claiming its current networking is verified.

Basis: Server checks must validate current request context. [Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Networking](INDEX.md), [Sequence numbers and action identity](Sequence%20numbers%20and%20action%20identity.md), [Late join snapshots and incremental updates](Late%20join%20snapshots%20and%20incremental%20updates.md), [Cancellation tokens across yielding operations](../../../08%20Scripting%20and%20APIs/Development%20Studies/Luau%20architecture/Cancellation%20tokens%20across%20yielding%20operations.md), [Arena AI](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Arena%20AI.md)
