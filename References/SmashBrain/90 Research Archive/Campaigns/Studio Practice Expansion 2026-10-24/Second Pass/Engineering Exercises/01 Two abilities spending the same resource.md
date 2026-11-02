---
title: "Two abilities spending the same resource"
date: 2026-10-24
tags: ["smash", "engineering", "applied-study", "studio-practice", "resources"]
status: research-study
implementation_tested: false
---

# Two abilities spending the same resource

## Primary evidence and exercise boundary

Luau's union-type documentation describes tagged records that can distinguish successful and failed results. This supplies a language mechanism for explicit outcomes; it does not supply transactional gameplay semantics. [Luau union and intersection types](https://luau.org/types/unions-and-intersections/). The scenario, algorithm, and tests below are original proposed SMASH work. The pseudocode is illustrative and has not been run in Studio.

## The production failure

A player has exactly enough meter for one move. Two eligible requests arrive close together. Both read the same available amount, both begin preparing assets, and both later spend the meter. The obvious symptom is negative meter, but simply clamping it to zero hides the fact that two moves were admitted. A second variant charges once, cancels twice, and refunds twice. A third variant refunds a move after its damaging consequence already committed.

This exercise extends broad ability-state guidance by making the resource reservation itself a reviewable object. Work with an isolated synthetic resource, not a real player's currency or progression. Define the cost snapshot, reservation identity, action identity, and transition table before implementing helpers. A reservation can be pending, committed, or released. Repeated release of the same identity must be harmless; a new action must not inherit a previous reservation.

## Proposed implementation reasoning

Keep the eligibility check and reservation creation in one non-yielding authoritative section. Availability is balance minus pending reservations. The resource amount and cost must be finite and within the authored domain. Resolve the cost from the accepted move definition rather than from client data. After reservation, asynchronous presentation preparation may continue, but it cannot acquire a second reservation by retrying the same admitted action.

That boundary must have one actual state owner. Non-yielding code in separate Actors is not a universal cross-worker transaction. Route contested reservations through the same serial owner, or prove a different coordination contract explicitly. Include a fresh legitimate request after each rejected duplicate so an overbroad lock cannot masquerade as correct conservation.

```lua
-- Illustrative policy pseudocode; omitted helpers are not Roblox APIs.
local held = ledger:reserve(actionId, costVersion, cost)
if held.kind == "denied" then return held end
-- Any yielding preparation happens after the reservation exists.
if not actionStillValid(actionId) then
    ledger:release(actionId, "cancelled-before-commit")
    return
end
ledger:commit(actionId) -- duplicate commit returns the prior outcome
```

Decide exactly what commitment means for the move. A cast may consume its cost at admission even if it misses, while another action may reserve until a charge threshold. These are design choices, not universal refund rules. Encode the permitted transitions so cancellation after commitment cannot accidentally return the full cost. Partial refunds, if approved, need their own explicit operation identity and bounded amount.

## Adversarial timeline

Start with ten synthetic units and two requests costing seven. Pause request A after reservation, admit B, then resume A. The expected result is one reservation and one denial, with no negative availability. Next, cancel A twice before commitment: balance returns to ten once. Repeat after commitment: the authored refund policy applies once, not whatever the cleanup function happens to do.

Inject a definition update between reservation and commitment. The reserved action retains its accepted cost version unless the design explicitly cancels it. A newly admitted action may use the new version. This prevents one action from reserving a cheap cost and committing an unrelated expensive definition. Replace the actor before preparation finishes and verify that the old reservation resolves without granting the replacement actor a free move.

## Evidence and acceptance

Capture a compact ledger with initial balance, reservation transitions, final balance, and rejected reasons. Assert conservation: starting resources plus authorized grants minus committed costs plus authorized refunds equals final resources. Pending reservations must also reconcile with availability. A pass must include the denied request receiving a clear terminal outcome rather than remaining stuck in preparation.

Do not use successful visual playback as proof of a correct ledger. Conversely, a correct ledger does not prove the animation's anticipation or contact is good. Preserve current BZ1-based locomotion, unchanged flying characters, and the current scoped control rules throughout any later integration. This research changes none of them.

## Claude task prompt

“Inspect the current meter owner and demonstrate the two-request race with an isolated ledger fixture. Propose one non-yielding reservation boundary, one explicit refund policy, and a conservation assertion. Show the result for duplicate cancel, late completion, and definition change. Keep unrelated ability timing unchanged and label all unexecuted checks.”

Related: [Same-step arbitration](02%20Same-step%20interrupt%20arbitration.md) · [Typed move compiler](04%20Compiling%20move%20definitions%20before%20play.md) · [Index](INDEX.md).
