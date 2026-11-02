---
title: Combat contracts and legal state transitions
tags: [studio-playbook, combat, authority, state-machines, engineering]
date: 2026-10-17
status: researched-decision-guidance
implementation: false
---

# Combat contracts and legal state transitions

## Begin with the promise players can observe

Before writing a move, describe its promise: which input begins it, which actor owns it, when its threat exists, which targets it can affect, when control returns and what cancels it. Keep this description independent of a camera animation. A cinematic may make one impact look enormous, but it does not silently extend the damage window or create extra hits. Conversely, shortening a visual for performance must not leave an invisible damaging interval behind.

For SMASH, the initial contract must explicitly preserve the G-only control rule and the specifically approved punch slowdown with its very short tail. Keep that narrow exception at its approved behavior; it is not permission for sustained denial. Ordinary abilities can have authorized damage and presentation without forcing the opponent's location, rotation or input state. An old hero document saying pull, launch or pin does not override the current owner preference. Record the conflict and propose an allowed interpretation before implementing anything. Self-directed movement is a separate permission requiring the existing locomotion contract; it does not imply permission to carry another actor along.

## One action identity, several distinct responsibilities

Propose an action record containing a server-assigned identity, actor identity and generation, immutable move definition version, start reference, phase, cancellation reason and outcome ledger. A client's input sequence can correlate a predicted animation with that record, but it is not trusted proof of acceptance. Actor generation changes on replacement or respawn so a delayed callback cannot mutate the next character that happens to use the same player name.

Separate five responsibilities: input interpretation, eligibility, authoritative consequences, presentation and cleanup. They may live in existing modules rather than five new services. The important boundary is that a presentation callback cannot create an unauthorized health change, and cleanup cannot create a second consequence. Typed records make responsibilities reviewable, but runtime validation still guards the external boundary. The primary security guidance requires contextual, structural, value and rate validation of client-triggered requests; numbers can also be nonfinite. [Roblox client/server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary).

Use the existing [state transition guidance](../../../08%20Scripting%20and%20APIs/Development%20Studies/Luau%20architecture/State%20machines%20for%20legal%20combat%20transitions.md) to decide legal transitions. Do not add independent booleans until combinations such as attacking plus dead plus owns-camera have an unambiguous meaning. Keep orthogonal presentation fades outside the authoritative combat state where possible. A character can recover from a move while an optional spark fades; it need not remain mechanically occupied until every particle disappears.

## Commit rules must survive interruption

For every consequence, define an exact commit point and duplicate policy. A single-hit action might accept at most one outcome per action-target pair, whereas an intentionally periodic attack needs a tick identity and authored maximum. Choosing the first structure for every move would accidentally delete intended repeated hits; choosing the second without bounds would permit runaway damage. The definition, not a particle count or animation event repetition, specifies the allowed cardinality.

Check eligibility again at commitment when earlier work yielded. A character can die while a resource loads, leave during a target lookup or lose ownership while a cinematic starts. The earlier successful check is then stale. A useful implementation trace distinguishes request received, admitted, committed, cancelled and released. Those are not synonyms for a single boolean success value.

Acquire movement, camera and temporary physics ownership through explicit lifecycle contracts. Cleanup should release the resource only if the original action still owns it. Restoring a saved WalkSpeed indiscriminately can overwrite a newer ability or a respawn controller. A generation-safe release avoids this class of error, but it still needs correct integration with the project's existing owners. Reuse [movement leases](../../../08%20Scripting%20and%20APIs/Development%20Studies/Luau%20architecture/Movement%20ownership%20leases%20across%20combat%20systems.md) and [cancellation after yields](../../../08%20Scripting%20and%20APIs/Development%20Studies/Luau%20architecture/Cancellation%20tokens%20across%20yielding%20operations.md).

## Timing is a contract, not a collection of waits

Express authored phases using one chosen simulation timeline and half-open intervals such as active during `[start, end)`. This prevents a boundary sample from belonging to two adjacent windows. If a tick crosses multiple scheduled cues, process the relevant interval with deduplication instead of checking whether floating-point time equals a marker. Define whether an already missed cosmetic cue should be skipped, shortened or reconstructed. The authoritative consequence must use its own explicit policy.

Choose the clock according to the actual runtime architecture; the [networking guide](02%20Network%20authority%20prediction%20and%20trust.md) includes the mode gate. Do not use a client wall clock to establish a server cooldown. Do not copy a wall-time timer into replayed simulation without examining its rewind behavior. Presentation playback can consume authoritative progress without becoming the authority for that progress.

## Competency scenario: a late callback meets a new life

Construct a future isolated fixture that admits action A, delays its presentation resource, replaces the actor, starts action B and then resumes A's callback. Record the two generations and the resource owners before and after each event. Pass requires that A cannot apply damage, reposition the new actor, stop B's animation, release B's camera or restore obsolete movement settings. B must still complete normally. Rejecting both actions is not a useful pass.

If the new actor moves unexpectedly, investigate stale references and ownership checks immediately before mutation. If B loses its camera only when A finishes, inspect unconditional cleanup. If the old effect remains forever, inspect whether cancellation invalidated work without also releasing its resources. The evidence packet should include the event ordering and owned instances, not simply a screenshot of the final character.

## Competency scenario: an apparently harmless knockback

Run every non-G move against a cooperating target who continuously attempts locomotion. Disable optional camera movement for diagnosis. Trace target root displacement, orientation, movement ownership and controller state around contact. Pass requires no authored forced target translation, rotation, anchoring or unauthorized denial introduced by the move, while the permitted damage remains correct. Verify the specifically approved punch slowdown and its short tail separately rather than mistakenly deleting it or extending it to unrelated moves. Natural collision response must also be reviewed if the move creates new physical objects that materially shove or trap the target.

When a violation appears only with VFX enabled, examine collision and constraints on effect instances. When it appears only for a particular hero, compare that hero's handler against the central move permission table. An animation labeled hit reaction is still a control violation if it drives the real opponent's root. Do not conceal the result by renaming the operation stagger or cinematic alignment.

## Efficient implementation handoff

Ask Claude for one transition table, one consequence ledger example and one cancellation trace before a substantial patch. This is more informative than a long declaration that the system will be polished. Existing behavior should be preserved unless the user requested its change. Prefer a local correction over replacing the architecture because a generic template seems cleaner.

The final review should answer: who can cause the consequence, why this state permits it, how duplicates are recognized, what happens after every yield, and which fixture proves recovery. If any answer is only the client told us, the contract is incomplete. These are proposed competency tests; none were run against the live game during this research.

Related: [Index](INDEX.md) · [Secure request recipe](../../../08%20Scripting%20and%20APIs/Development%20Encyclopedia/Engineering%20Recipes/01%20Secure%20ability%20requests%20and%20a%20measurable%20rejection%20budget.md) · [Timeline intervals](../../../08%20Scripting%20and%20APIs/Development%20Encyclopedia/Engineering%20Recipes/11%20Timeline%20intervals%20keep%20R6%20contact%20and%20VFX%20on%20one%20clock.md) · [Luau specialist](../../../14%20Studio%20Production/Agents/Luau%20Architecture%20Specialist.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md).
