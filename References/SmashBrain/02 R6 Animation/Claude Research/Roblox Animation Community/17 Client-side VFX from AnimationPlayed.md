---
title: "Client-side VFX from AnimationPlayed"
tags: [research, animation, roblox, vfx, replication, track-h, claude-campaign]
date: 2026-10-25
---

# Client-side VFX from AnimationPlayed

**Purpose:** record a community pattern for syncing effects to other players' animations without a remote round trip, and check it against the official replication rules.

## Mechanism (own words)

A 2023 thread (2648599) asked how to show effects on all clients exactly on an animation event without remotes, since a client → server → clients relay adds visible delay. The suggested pattern:

1. On each client, for every character, get its `Animator` and connect `Animator.AnimationPlayed`.
2. That event passes the new `AnimationTrack`. Identify it by `track.Animation.AnimationId`.
3. Connect that track's `GetMarkerReachedSignal(...)` and spawn the effect locally on the marker.
4. Connect new characters as they spawn and disconnect when characters are removed.

Why this works (official): `Animator` handles all animation replication. If a player's own client plays a track on its character's server-created Animator, the track replicates to the server and to other clients, so every client's Animator fires `AnimationPlayed` for it. Each client then gets the track's markers on its own timeline.

Limits:
- Replicated animation start times differ by each viewer's latency, so an effect is synced to the **animation each viewer sees**, which is the visual goal, not to server hit time.
- If an Animator was created on the client, its tracks do not replicate at all (official), and this pattern silently fails for other viewers.
- Distant characters may have animation evaluation throttled by LOD ([Animator LOD](20%20Animator%20LOD%20throttling%20for%20fighters.md)); markers on a throttled track may land on a later frame.

## Application to Smash Universe

- Good fit for cosmetic Forge emitters keyed to `Vfx` markers ([marker contract](16%20Markers%20parameters%20and%20the%20Moon%20cosmetic-name%20trap.md)): fist trails, step dust, whooshes.
- Not for damage, knockback or stun. Those stay server-side (Track K).
- The 2026 AJU Phase 2 announcement also recommends evaluating procedural animation locally on each client and replicating only small data (attributes or UnreliableRemoteEvent), the same philosophy.

## Failure checklist

- [ ] Animator created on the client (no replication).
- [ ] Connections never disconnected on character removal (leak).
- [ ] Gameplay outcome tied to a viewer-side marker.
- [ ] Effect also fired by a server remote, so it plays twice.

## Sources and what was read

- DevForum (lead): "Could someone explain how to replicate an animation event to all players?", https://devforum.roblox.com/t/2648599. Read.
- Roblox reference, Animator (AnimationPlayed, LoadAnimation replication rules): https://create.roblox.com/docs/reference/engine/classes/Animator. Read.
- Roblox staff announcement: "Avatar Joint Upgrade Phase 2", https://devforum.roblox.com/t/4656414. Read (client-local evaluation advice).

## Evidence limits

The pattern's poster said they had not tried it; the reasoning above follows the official replication text but is untested.

## Next exercise

Two-client local test: client A plays a clip with a `Vfx` marker; client B logs the marker time and the track's `TimePosition` when it fires.

Related: [Track H index](INDEX.md) · [Markers](16%20Markers%20parameters%20and%20the%20Moon%20cosmetic-name%20trap.md) · [Loading tracks once](19%20Loading%20tracks%20once%20and%20the%20Animator%20contract.md) · [D23 emit burst pattern](../../../03%20VFX/Claude%20Research/Nonmesh%20VFX%20Craft/23%20Emit%20burst%20and%20sequencing%20pattern.md)
