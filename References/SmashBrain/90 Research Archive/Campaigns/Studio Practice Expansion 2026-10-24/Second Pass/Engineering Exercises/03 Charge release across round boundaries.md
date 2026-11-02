---
title: "Charge release across round boundaries"
date: 2026-10-24
tags: ["smash", "engineering", "applied-study", "studio-practice", "networking"]
status: research-study
implementation_tested: false
---

# Charge release across round boundaries

## Primary evidence and exercise boundary

Roblox documents UnreliableRemoteEvent as unordered and unreliable, intended for ephemeral or continuously changing information. This makes it unsuitable as the sole record of a required charge-release transition. [UnreliableRemoteEvent reference](https://create.roblox.com/docs/reference/engine/classes/UnreliableRemoteEvent). The description was read in the official Markdown reference. The protocol below is original, illustrative, and untested.

## The production failure

A player holds an ability while a round ends. The next round starts, or the character respawns, before the release message arrives. A handler keyed only by player identity interprets that old release as belonging to the new character. Another implementation forgets a lost release and charges forever. A third queues the release behind a menu and unexpectedly attacks when the menu closes.

Give each input lifecycle a scope: connection session, round epoch, actor generation, action identity, and input sequence. Not every field needs to be sent verbatim if the server can derive it, but the server's internal record must distinguish them. The request to start a charge establishes a specific charge instance. Updates and release refer to that instance rather than to “whatever is currently charging.”

## Proposed lifecycle

Model idle, charging, committed, cancelled, and expired outcomes. The server determines the allowed maximum duration and resource rules. Client hold updates can improve presentation, but they do not extend the authoritative maximum indefinitely. A release for an unknown or terminal charge returns a bounded result; it does not create a new charge implicitly.

Bind the charge to the authenticated sender at admission and check that ownership before accepting later messages. A guessed charge identifier must not let another player release someone else's action. The abbreviated guard below demonstrates epoch checks only; it is not a complete network validation layer.

```lua
-- Illustrative protocol guard; validation helpers are project-specific.
if request.roundEpoch ~= currentRoundEpoch then return "old-round" end
local charge = charges[request.chargeId]
if not charge or charge.actorGeneration ~= currentActorGeneration then
    return "stale-charge"
end
return resolveRelease(charge, serverNow, acceptedDefinition)
```

Choose what happens on focus loss, device disconnection, menu entry, and actor replacement. These are not all equivalent to a deliberate release. A cancellation may be safer than firing an attack the player no longer intends, but the choice belongs in the action contract. Keep an explicit client presentation exit so an expired charge does not leave a glowing pose or looped sound behind.

## Adversarial exercise

Use a synthetic sequence with start in round seven, round transition to eight, new actor creation, then old release. Expected behavior: the new actor does not attack and the old charge reaches a terminal state exactly once. Repeat with release duplicated, release arriving before its start is admitted, and start rejected for insufficient resources. The presentation must not display a confirmed charge for a denied start.

Simulate the disappearance of optional hold updates. The server still reaches its authored expiration or maximum-charge policy. Then simulate delayed confirmation and ensure the local charge object is reconciled rather than replaced by a second loop. Test that a fresh valid charge immediately after the stale release still succeeds; globally disabling input is not a meaningful safety pass.

## Expected behavior and quality implications

Record the entire lifecycle with start identity, epoch, accepted definition, terminal reason, and the time control returned. The animation should transition from the actual outcome, not merely from the physical button's current state. A player who cancels during anticipation should not snap through a full release pose just because the clip contains one.

For R6, review the cancel pose and recovery in a fixed camera. The rigid limbs need a deliberate route back to the approved locomotion, rather than an abrupt track stop that exposes a mismatched torso pose. Preserve the BZ1-based default movement and unchanged flying characters. The exercise is about command lifetime; it is not permission to replace locomotion or expand crowd control.

## Acceptance and Claude prompt

A pass requires all stale messages to be inert with respect to the new round and actor, each charge to terminate, and legitimate fresh input to remain responsive. The report must distinguish a dropped optional update from a missing required transition. No claim of reliability should be made merely because a local test delivered every message in order.

“Inspect the current charge lifecycle and define its epoch boundaries. Build a table for late start, late release, duplicate release, focus loss, death, and round transition. Give each case a mechanical result and an authored animation exit. Demonstrate the smallest isolated fixture before touching the live input path.”

Related: [Interrupt arbitration](02%20Same-step%20interrupt%20arbitration.md) · [Late-join state](18%20Late-join%20snapshots%20with%20a%20gap%20recovery%20path.md) · [Index](INDEX.md).
