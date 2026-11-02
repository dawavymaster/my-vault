---
title: K27 Remote delivery guarantees
tags: [research, combat, networking, remotes, roblox]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K27 Remote delivery guarantees

**Purpose:** the exact promises each Roblox remote type makes, because combat code silently depends on them (ordering of Block press and release, cue arrival, spam behavior).

## Mechanism (from the current docs)

Guarantees apply per connection and per direction (server to one client, or one client to server).

**RemoteEvent: reliable and ordered.**
- Messages arrive in firing order, **including across different RemoteEvent instances** (A, B, A arrives as A, B, A).
- When a client exceeds the throttle, the server **processes the excess later rather than dropping it**, still in order.
- Messages with no connected handler are queued (limited count and memory) and delivered once a handler connects.
- Ordering is about when handlers **start**; a handler that yields lets the next message begin.

**RemoteFunction:** reliable; the caller yields; no guaranteed order relative to RemoteEvents. A server invoking a client can hang forever if the client never returns.

**UnreliableRemoteEvent:** no delivery or order guarantee, no ordering relative to other remotes. Dropped if the payload exceeds **1,000 bytes**, if a client exceeds the throttle (dropped, not delayed), or if no handler is connected (discarded immediately). Add a sequence number or timestamp and ignore older messages when order matters.

**Throttle:** about **500 requests per second per client**, shared across all remotes of the same type (all RemoteEvents share one budget; all UnreliableRemoteEvents share another).

**Arguments:** non-string table keys become strings; mixed array/dictionary tables are not allowed; metatables are stripped; functions are not sent; instances the receiver cannot see arrive as nil; table identity is not preserved.

**Remotes versus property/attribute changes:** no ordering guarantee. A server that sets an attribute then fires a remote may have the client see either first.

## Application to Smash Universe

- Because reliable remotes queue rather than drop, a spammer cannot make the engine discard their own messages; the server's own limiter decides ([K29](K29%20Token%20bucket%20rate%20limits%20per%20action.md)). The export drops excess actions after 40 per second but always lets "Block false" through, which is correct: a dropped release would leave a fighter blocking forever.
- Block press then release is ordered on one remote; keep both on the same reliable remote.
- Never yield inside the `OnServerEvent` combat handler (WaitForChild, task.wait); later intents start before it finishes.
- A combat cue that arrives before the stun attribute is normal; clients must tolerate either order ([K33](K33%20Attributes%20versus%20remotes%20for%20combat%20state.md)).
- Use unreliable remotes only for replaceable data ([K31](K31%20Unreliable%20remotes%20for%20cosmetic%20traffic.md)).

## Failure checklist
- Using a RemoteFunction invoked on a client from the server.
- Unreliable payload near 1 KB (silent drops).
- Handler that yields before reading arguments.
- Mixed tables in payloads.

## Sources
- [Remote events and callbacks](https://create.roblox.com/docs/scripting/events/remote): read delivery guarantees, throttling, argument limitations.
- [RemoteEvent](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent) and [UnreliableRemoteEvent](https://create.roblox.com/docs/reference/engine/classes/UnreliableRemoteEvent) references (read).
- [Attributes: replication order](https://create.roblox.com/docs/scripting/attributes) (read).

## Evidence limits
The 500 per second figure is documented as approximate.

## Next exercise
Grep combat handlers for `WaitForChild` or `task.wait` inside `OnServerEvent` callbacks.

Related: [K Combat Systems Engineering](INDEX.md) · [K28 Combat remote schema](K28%20Combat%20remote%20schema.md) · [Remote function waits and bounded request recovery](../../../09%20Physics%20and%20Networking/Development%20Studies/Networking/Remote%20function%20waits%20and%20bounded%20request%20recovery.md)
