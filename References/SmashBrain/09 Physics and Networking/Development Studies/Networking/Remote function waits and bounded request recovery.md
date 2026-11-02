---
title: "Remote function waits and bounded request recovery"
tags: [development, engineering, networking ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Remote function waits and bounded request recovery

## SMASH production guidance

A request-response interface looks convenient for menus, but a yielding network call can make the caller's lifetime depend on another machine. Do not make server progress, round completion or cleanup wait for a client callback. For long or fallible operations, an asynchronous request with an operation identifier and later result often makes cancellation and timeout behavior easier to inspect.

If an existing RemoteFunction remains appropriate, keep its work small and define what happens when the caller leaves or the underlying dependency fails. A client UI should distinguish pending, completed, rejected and unavailable rather than spinning forever. Retrying a request requires idempotency at the consequential service; a timeout does not prove that the server did nothing.

The failure case is a shop request that commits successfully, but its response arrives late. The player retries and pays twice because the UI equated no response with no transaction. Another is several yielded callbacks completing in a different order and replacing a newer screen state with an older result.

Proposed tests should delay replies, close the UI, respawn, disconnect and issue a second request before the first completes. Assert that stale results cannot alter the new view and committed transactions are deduplicated. Keep Theme089/Inked Steel visuals while making the underlying request state explicit; networking repair does not require redesigning the menu.

Basis: RemoteFunctions yield while awaiting their response. [Remote events and callbacks](https://create.roblox.com/docs/scripting/events/remote). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Networking](INDEX.md), [Sequence numbers and action identity](Sequence%20numbers%20and%20action%20identity.md), [Late join snapshots and incremental updates](Late%20join%20snapshots%20and%20incremental%20updates.md), [Idempotent transactions under ambiguous retries](../Data%20and%20services/Idempotent%20transactions%20under%20ambiguous%20retries.md), [Interface state before motion polish](../../../14%20Studio%20Production/Knowledge/Concepts/Interface%20state%20before%20motion%20polish.md)
