---
title: "EP42 Lossy cosmetic streams without stale visual resurrection"
date: 2026-10-25
tags: [smashbrain, engineering, performance, session006]
review_state: primary-source-synthesis-with-bounded-offline-models
---

# EP42 Lossy cosmetic streams without stale visual resurrection

## The narrow source contract

Roblox describes UnreliableRemoteEvent as unordered, unreliable communication suited to ephemeral or continuously changing data. Lost messages are not resent. Its documented payload ceiling is 1,000 bytes; some types are encoded and compressed, so a hand-count of source values does not establish transmitted size. These facts support a delivery choice, not a promise of lower latency for every scene. [Official class description](https://create.roblox.com/docs/reference/engine/classes/UnreliableRemoteEvent).

## Original SMASH adaptation

Consider a continuous energy aura whose brightness and aiming direction update while an approved ability is active. Its evolving presentation can tolerate missing intermediate values. Activation permission, hit adjudication, cooldown expenditure, cancellation ownership and any essential opponent telegraph need their own authoritative contract. Putting all of those into one unreliable message is not an optimization: it changes what the game can guarantee.

Use an already authorized activation identifier and generation. An unreliable update may change the current cosmetic sample only when that identifier is still active. It must not create a new activation because its sequence looks newer. Otherwise a delayed update can reopen a finished cutscene, restore an obsolete beam, or make a respawned character display a previous life's effects. This differs from merely comparing sequence numbers within one live stream.

For each active stream, retain the last accepted sequence, the current display sample and the termination state. Reject duplicates and older samples. Reject expired and implausibly future samples using a declared common clock domain. Only then advance the accepted sequence. An expired packet with sequence 100 must not suppress a fresh packet with sequence 9 when 8 was the last useful accepted sample. This is a policy for replaceable presentation, not a general rule for ordered gameplay transactions.

The accompanying Python receiver deliberately receives its generation at construction. A packet cannot change it. Closing the receiver is terminal. A new activation gets a new externally authorized receiver. This bounded model does not solve synchronization, authorization transport, registry cleanup, sequence rollover or client trust. In production, constrain the number of active stream records and remove them under the same activation owner that owns the effect. Do not add a second global registry with indefinite retention.

## Concrete delivery experiment

The executed synthetic sequence delivers samples 8, 6, expired 12, then fresh 9. Accepted presentation moves from value 80 to 90; it never regresses to 60 or jumps to 120. The discarded high sequence does not poison the next useful update. A missing sequence gap is legal. Separate tests prove that a packet from the next generation cannot authorize itself and that close prevents later resurrection.

To extend this into a real pilot, capture server sequence, authoritative generation, send clock, receive clock mapping, decision reason and displayed sample. Add controlled loss and reorder at the test harness, with the true arrival order retained. Compare essential information at the opponent view. A smoother attacker screenshot does not establish that the opponent received a readable charge warning. This session did not connect to a remote, measure serialization or simulate a real network.

## Optimization choices that preserve the scene

Prefer sending a compact state sample at an intentional cadence over sending every authoring key. Keep procedural interpolation local where it preserves the intended effect. Never silently compress away a discontinuity such as a direction reversal or phase transition; designate those as phase information and establish their delivery needs separately. Cap extrapolation duration. If updates stop, fade or hold according to the phase contract rather than inventing an indefinitely growing beam.

If current updates exceed the documented payload limit, first inspect redundant state, strings and unnecessary recipients. Do not split a single required atomic decision into unrelated unreliable fragments and assume they will reunite. Record the measured delivery size through a supported capture or leave it unknown. The offline model's scalar payload has no relationship to Roblox's wire encoding.

## Failure signatures and acceptance

Reject a candidate if old generations affect the new character, a terminated effect restarts, sequence rejection hides valid fresh data, or a clock-domain mismatch makes every packet appear expired. Acceptance requires stable terminal cleanup, bounded stream state, useful presentation under declared loss, and unchanged authoritative outcomes. Keep the same approved nonmesh effect design, locomotion and gameplay rules during the comparison.

## Claude task prompt

Inspect one existing continuously updated cosmetic effect. Identify which messages establish authority and which merely replace presentation. Propose the smallest receiver change that prevents stale updates without changing its authored look. Show a reordered and expired trace, an interrupted activation, a respawn and a next-generation packet. Name the clock mapping and unresolved transport evidence. Do not replace damage, cooldown or hit confirmation with an unreliable message, and do not claim a network speedup from this offline witness.

Related: [EP43 Cost admission before expensive combat work](EP43%20Cost%20admission%20before%20expensive%20combat%20work.md), [EP24 Late assets must not replay missed impacts](EP24%20Late%20assets%20must%20not%20replay%20missed%20impacts.md), [EP17 Effect completion is not successful completion](EP17%20Effect%20completion%20is%20not%20successful%20completion.md), [Delivery and contact witness guide](Tools/Delivery%20and%20contact%20witness%20guide.md), [INDEX](INDEX.md)
