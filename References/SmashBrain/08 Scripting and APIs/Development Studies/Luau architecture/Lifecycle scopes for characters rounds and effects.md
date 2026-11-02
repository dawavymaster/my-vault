---
title: "Lifecycle scopes for characters rounds and effects"
tags: [development, engineering, luau-architecture ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Lifecycle scopes for characters rounds and effects

## SMASH production guidance

Cleanup becomes unreliable when temporary resources have no clear owner. A connection created for one character may survive respawn and react to the next character; an effect attached to a retired bot may keep a whole model reachable. Define scopes that mirror real lifetimes: server session, match generation, actor generation and individual action. A shorter scope may borrow a longer-lived service, but must not keep it alive through an accidental callback chain.

Each scope should register its connections, scheduled work, temporary instances and state leases. Closing the scope should be safe to call again and should stop callbacks from mutating shared state even if those callbacks are already queued. Destroying a visual model alone is insufficient if a delayed function still holds the old target.

The revealing failure is a round transition during several active ultimates. Old timers finish in the new map and release camera or movement ownership belonging to new actions. Generation checks and explicit resource ownership address different halves of this problem; both are needed.

Investigate repeated spawn, death, spectator entry and map replacement cycles with counts of active scopes and registered resources. The counts should return to a known baseline after each cycle. Test cleanup after partially completed initialization as well as normal completion. Keep the existing temporary-object concept as the visual checklist while this note supplies the engineering lifetime model.

Basis: The task library exposes scheduled work and cancellation. [Task library](https://create.roblox.com/docs/reference/engine/libraries/task). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Luau architecture](INDEX.md), [Cancellation tokens across yielding operations](Cancellation%20tokens%20across%20yielding%20operations.md), [Event subscriptions with explicit ownership](Event%20subscriptions%20with%20explicit%20ownership.md), [Movement ownership leases across combat systems](Movement%20ownership%20leases%20across%20combat%20systems.md), [Temporary objects and interruption cleanup](../../../14%20Studio%20Production/Knowledge/Concepts/Temporary%20objects%20and%20interruption%20cleanup.md)
