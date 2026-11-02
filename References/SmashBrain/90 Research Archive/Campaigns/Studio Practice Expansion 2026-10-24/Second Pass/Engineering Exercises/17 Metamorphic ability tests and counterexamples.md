---
title: "Metamorphic ability tests and counterexamples"
date: 2026-10-24
tags: ["smash", "engineering", "applied-study", "studio-practice", "testing"]
status: research-study
implementation_tested: false
---

# Metamorphic ability tests and counterexamples

## Production failure

A combat test expects the exact number returned by the same helper that the implementation uses. Both contain the same coordinate-frame bug, so every test passes. Another suite exercises only one arena position and one event order. The move fails when the entire fight is translated or when two independent requests arrive in a different order.

This exercise uses relationships between test cases when writing an exact oracle is difficult. It also includes independent simple oracles where possible. The objective is to expose hidden assumptions and produce small counterexamples, not to generate a huge number of meaningless green tests.

## Source evidence

Riot's [Determinism in League of Legends: Implementation](https://www.riotgames.com/en/news/determinism-league-legends-implementation), June 20, 2017, discusses controlling time, ordering, and asynchronous behavior for reproducible simulation. The metamorphic properties below are original test designs; they are not presented as Riot's exact test suite or as a guarantee of Roblox physics determinism.

## Original SMASH adaptation

A metamorphic relation states how an outcome should change when inputs are transformed. If a purely geometric melee fixture is translated by the same world-space offset, contact membership should remain the same. If actor and target labels are consistently renamed, resource conservation should remain the same. If an already accepted request is duplicated, its permanent consequence should not occur twice.

Every relation needs assumptions. Arbitrary rotation is not valid for a world with fixed downward gravity unless gravity and other directional fields rotate too. Translating a scene across a map boundary can legitimately change streaming or environment behavior. State what is held constant and test only the domain where the relation is supposed to apply.

Keep the test oracle independent. A sphere-sphere contact fixture can use the simple distance relationship directly instead of calling the same broadphase function as production. A resource test can compare totals before and after rather than reusing the spend helper to predict the result. The independent representation may be simpler and slower because it exists to challenge the implementation.

## Concrete exercise

Start with one admitted strike against one target in an isolated mathematical model. Run it at the origin, then translate both actors and all relevant geometry. Compare target identity, resource delta, and phase outcome, while allowing positions to translate. If a result changes, reduce the offset and geometry until the smallest failing case is found.

Next create two independent actions on different actors. Permute their input order and compare each actor's final state. This property is valid only if the actions truly share no contested resource or interaction. Add a contested-target version that intentionally requires a declared arbitration rule; it should not be expected to commute blindly.

Duplicate a request, a cancellation, and a visual cleanup event separately. Mechanical requests should follow the actual idempotency policy, while cosmetic cleanup should tolerate repeated terminal calls. Include a fresh request after the duplicate so a system cannot pass by rejecting every future action from that player.

## Counterexample reduction

When a generated case fails, preserve its seed, inputs, implementation revision, and property name. Then reduce actor count, event count, geometry complexity, and numeric magnitude while keeping the failure. A five-event reproduction is far more actionable than an unexplained ten-thousand-event trace.

Do not keep only the random seed if the generator algorithm can change. Store the concrete minimized input as well. Re-running a seed under a different generator version may produce a different scenario. Bind the fixture to its generator and schema revisions, and make the counterexample human-readable.

For floating-point comparisons, specify absolute or relative tolerance according to the quantity and scale. An enormous universal epsilon can hide a real collision error; exact equality can reject harmless numerical variation. Separate discrete outcomes, such as which actor was hit, from approximate values, such as a computed point on a surface.

## Scope and acceptance

Use this method first on pure policy and geometry functions, then add engine integration tests for behavior the pure model cannot represent. Do not label a mathematical fixture as a multiplayer or physics engine test. A fixed-step custom model may be reproducible even when the live assembly simulation is not bitwise identical.

A pass includes at least one intentionally broken implementation that the property catches, one valid transformed case, and one documented non-applicable case. This checks whether the test has discriminatory power. A property that always passes because both sides call the same flawed helper is not meaningful verification.

## Claude task prompt

“Choose three invariants from the actual ability contract and state their assumptions. Build independent simple oracles or metamorphic relations, include an intentionally broken implementation, and minimize a failing case. Preserve concrete inputs and revisions. Distinguish pure model evidence from engine, multiplayer, and visual quality evidence.”

Related: [Support frames](12%20Release%20from%20rotating%20supports%20and%20gravity.md) · [Resource conservation](01%20Two%20abilities%20spending%20the%20same%20resource.md) · [Index](INDEX.md).
