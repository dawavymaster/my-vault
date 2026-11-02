---
title: "Same-step interrupt arbitration"
date: 2026-10-24
tags: ["smash", "engineering", "applied-study", "studio-practice", "scheduling"]
status: research-study
implementation_tested: false
---

# Same-step interrupt arbitration

## Primary evidence and exercise boundary

Roblox's RunService reference distinguishes callbacks before and after physics simulation. That ordering is relevant when a game reads and changes state around a step, but it does not define SMASH's combat-priority policy. [RunService reference](https://create.roblox.com/docs/reference/engine/classes/RunService). Relevant simulation-event descriptions were read. This is an original arbitration exercise; no live combat timing was changed.

## The production failure

On one update, a fighter receives a hit, releases a charged ability, and reaches a recovery boundary. If three independent callbacks mutate state immediately, whichever callback runs first may decide the outcome accidentally. Reordering scripts can then change whether the player attacks, becomes interrupted, or regains control. A “fix” that adds a short wait simply relocates the race and can make animation feel twitchier.

Create a pure policy exercise that gathers candidate events for one authoritative decision boundary, evaluates them against a snapshot, and commits the selected outcome. Do not assume every event in the same rendered frame is simultaneous in gameplay. Preserve event sequence and the chosen simulation boundary. The exercise asks which order the game intends, not which order a particular machine happened to execute callbacks.

## Proposed policy table

List event categories, eligibility, priority, tie handling, and whether their effects can coexist. Death and actor replacement usually require different cleanup than a recoverable interrupt. A legal parry may invalidate an incoming consequence under the current approved design, but this note does not invent a wider parry window. Current M1, parry, X/C/V, and finisher rules must be read from the active contract rather than inferred from older blanket restrictions.

Use a stable sequence for genuine ties. Avoid selecting the winner by dictionary traversal or by a particle callback. Keep presentation events downstream of the committed decision. If a release loses arbitration, the local presentation needs a cancellation or continuation policy appropriate to that outcome; it should not finish a full attack while the server has already rejected the action.

```lua
-- Illustrative pseudocode, not a production scheduler.
local decision = resolveBoundary(snapshot, orderedCandidates, rulesVersion)
assert(decision.actorGeneration == snapshot.actorGeneration)
commitDecision(decision)
publishPresentationOutcomes(decision)
```

The important property is that `resolveBoundary` does not yield, query changing global state halfway through, or mutate the world while evaluating alternatives. External facts needed by the policy should be supplied deliberately. A spatial query and a later health check can represent different moments; document that distinction rather than calling the whole operation atomic.

## Adversarial cases

Permute callback arrival order while preserving the same declared event order and verify the decision remains the same. Then intentionally change the declared order and confirm the appropriate cases change. This guards against a test that always returns one answer regardless of input. Include release exactly on recovery, interrupt just before commitment, death after commitment, and replacement between collection and commit.

Add two attackers alternating legal hit attempts. Verify that the current recovery and control-return policy still prevents an unintended permanent lock. Do not extend control denial to make the exercise simpler. Include a rejected duplicate event, because duplicate delivery must not raise an event's priority by appearing twice in the candidate list.

## Expected behavior and evidence

The output should identify the winning transition, suppressed transitions with reasons, committed consequences, and presentation outcomes. A concise trace must explain why the player could or could not act at the boundary. Record the rules version and actor generation. A visual clip is useful for the resulting readability, but the arbitration trace establishes the policy decision.

An acceptance failure includes a different result after harmless callback registration order changes, multiple mutually exclusive terminal states, or a recovery event that restores input after the actor has already been replaced. A remaining uncertainty is how the pure policy integrates with the actual engine scheduling mode; that requires a later isolated Studio test.

## Claude task prompt

“Create the smallest arbitration table for this specific conflict, preserving current combat permissions. Show three event timelines and the expected winner before modifying code. Prove that dictionary order and duplicate callbacks cannot choose the result. Explain the losing action's animation exit and resource release separately.”

Related: [Resource reservation](01%20Two%20abilities%20spending%20the%20same%20resource.md) · [Input epochs](03%20Charge%20release%20across%20round%20boundaries.md) · [Index](INDEX.md).
