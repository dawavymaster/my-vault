---
title: "Authority epochs after a predicted impact"
date: 2026-10-25
tags: [smashbrain, research, engineering, combat, authority]
review_state: original-synthesis-primary-docs
runtime_tested: false
---

# Authority epochs after a predicted impact

## Production question and evidence

A punch appears to connect locally, the attacker dies, and the server receives a delayed request. The engineering question is not whether the animation looked convincing. It is which character lifetime and accepted action could legitimately change the target's state. Roblox documents that client-owned physics cannot be trusted as proof of a valid contact, including client-triggered `Touched` reports. The security guide requires server-side context and payload validation. These are narrow factual anchors, not a complete combat design. Sources: [Network ownership](https://create.roblox.com/docs/physics/network-ownership) and [Client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary), Roblox Creator Hub, accessed 2026-10-25.

## Original SMASH adaptation

Use three separate identities in the proposed review model: account/player, character generation, and activation. A respawn changes generation even when the player object survives. An activation belongs to one generation and receives one authoritative decision. A cosmetic prediction may exist before that decision, but must not imply that damage, resource spending, control locks, or rewards have already been accepted. An identifier scoped only to a player makes a delayed callback from the previous body look current.

The practical failure is often subtler than a double remote. The first action schedules a camera return and a target release. The player respawns and begins another move. The old release callback removes a shared lock or destroys the new camera controller. Generation checks therefore belong at delayed work boundaries, not only at request admission. Cleanup is allowed to finish old work, but it must name and release only the resources owned by that old activation. Rejecting every old-generation callback would also be wrong: it could prevent necessary cleanup.

Maintain an outcome ledger that can answer whether a request was accepted, rejected, already answered, or no longer meaningful in the current session. Repeating a request should return the existing outcome or a defined rejection; it must not replay its side effects. A damage application identity should identify an individual application, for example activation plus strike ordinal plus target generation. A move that intentionally hits several targets must not reuse one globally deduplicated damage identity and silently suppress the second target.

Prediction reconciliation needs an explicit visual policy. If the server rejects a predicted hit, stop extending the hit reaction and fade local embellishment without inventing another damage event. If an accepted impact arrives late, select a bounded presentation response appropriate to the current pose. Rewinding the attacker into a dead character's animation is not a valid correction. The policy should be authored with animation direction, because abrupt cancellation can be technically correct and still look broken.

## Concrete review exercise

Construct a table with event sequence, authority clock, player, generation, activation, decision and side effect. Include: generation 12 starts an action; the action is rejected; generation 12 retires; generation 13 spawns; delayed generation-12 damage arrives; old cleanup arrives. Expected behavior is no rejected damage, no current-generation resource changes, and successful release of only the obsolete action's resources. The isolated trace auditor in this folder checks a deliberately smaller version of this contract. It does not prove that a Roblox server emits a complete or authentic ledger.

Adversarial variants should change the order of arrival while retaining authority order, repeat identical requests, reuse activation text across two generations, omit the original decision, and interrupt between acceptance and the first impact. Separate malformed payload rejection from legitimate stale work. Do not punish a player merely because an outdated packet arrives after respawn.

## Failure signatures and acceptance

Look for damage after cleanup, a new avatar losing controls when an old action ends, duplicate resource expenditure, and client-only hit sparks that cause a reward. A passing review has one accepted decision per activation, no effects for rejected decisions, generation-scoped resources, and explicit terminal outcomes. It also records the remaining ambiguity: a clean ledger cannot detect events the collector never logged.

Current owner timing rules are inputs to this review, not values to normalize away. Ordinary control limits and the specifically approved Spider-Man X carry exception must be represented separately. Preserve the approved locomotion and flying behavior; this study proposes an audit boundary, not a movement rewrite.

## Claude task prompt

“Read current combat ownership rules and inspect the actual activation lifecycle. Produce a generation/activation/resource ownership table for one move. Trace a delayed impact across death and respawn. Propose the smallest correction supported by evidence; do not change animation, locomotion, damage or approved timing to make the ledger pass. Mark every unobserved transition as unknown.”

Related: [EP04 Replicated animation and local pose correction](EP04%20Replicated%20animation%20and%20local%20pose%20correction.md), [EP08 Pooled effects and delayed expiry races](EP08%20Pooled%20effects%20and%20delayed%20expiry%20races.md), [EP12 Auditing a synthetic authority ledger](EP12%20Auditing%20a%20synthetic%20authority%20ledger.md), [Batch index](INDEX.md)
