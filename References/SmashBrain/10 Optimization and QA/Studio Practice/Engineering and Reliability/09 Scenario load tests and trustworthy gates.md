---
title: "Scenario load tests and trustworthy gates"
tags: [studio-practice, engineering, reliability, original-synthesis]
date: 2026-10-24
status: researched-production-guidance
implementation: false
---

# Scenario load tests and trustworthy gates

## Evidence and scope

Keith Gunning's **Scalability and Load Testing for VALORANT** (Riot Games, 2020-12-15) separates platform-load simulation from game-server simulation and organizes virtual users around realistic scenarios. Jim Merrill's **Automated Testing for League of Legends** (Riot Games, 2016-02-26) describes conditional waits and a staging process for test reliability. [Load-testing article](https://www.riotgames.com/en/news/scalability-and-load-testing-valorant) · [Automated-testing article](https://www.riotgames.com/en/news/automated-testing-league-legends).

Review mode: both article bodies read. No test farm, paid load service, public traffic generator, or live test was created. The scenarios below are original SMASH proposals.

## Original SMASH adaptation: test a journey, not random noise

A random ability spammer can reveal some crashes, but it does not reproduce the important sequence of joining, selecting a character, loading assets, entering combat, dying, respawning, and receiving rewards. Define a small set of legitimate player journeys and their expected outcomes. Keep abuse testing separate so its traffic distribution does not masquerade as normal demand.

Distinguish three test layers. Pure decision tests exercise small deterministic logic without a world. Integration scenarios exercise real components and event ordering. Visual reviews judge silhouette, rhythm, contact, camera, and clarity. Passing one layer does not substitute for the others. A scripted test can prove that an animation started, but cannot by itself prove that the animation looks grounded or matches the reference.

For every scenario, define setup, action sequence, expected state, timeout, cleanup, and evidence capture. A conditional wait should name the condition being observed. A timeout is a diagnostic boundary, not an instruction to declare success after enough seconds. If a fixture cannot establish its setup, report setup failure distinctly from a failed gameplay assertion.

## Concrete scenario pack

The first proposed journey is a cold join followed by a single short ability and a clean exit. The second is repeated legal combat across several respawns, looking for stale actors and resource growth. The third joins during an existing cinematic and verifies that the newcomer receives a coherent current presentation rather than every past cue. The fourth combines overlapping effects with UI and a respawn to expose realistic peak contention.

A separate persistence fixture should simulate ambiguous write outcomes without making real purchases. A separate invalid-request fixture should prove bounded rejection cost. These scenarios share a report format but should not all require launching a full multiplayer place. Keeping their scope small makes failures faster to interpret and cheaper for Claude to review.

For Blender work, use a corresponding artifact journey: open the saved scene, resolve the intended action, evaluate the reference frames, export the named selection, reopen or import the output, and compare the resulting contact sheet. A successful export process is only one stage. Missing textures, changed axes, clipped camera framing, or a different active action can still make the delivered result wrong.

## A trustworthy gate must earn its authority

New tests should initially report without blocking unrelated work until their own reliability is understood. When a test fails intermittently, classify the cause as a product defect, test defect, environmental problem, or unresolved. Do not quietly rerun until green and erase the first failure. Also do not leave a known noisy test as a permanent gate that teaches everyone to ignore the suite.

Attach every result to a candidate identity and test version. A pass from yesterday's export does not validate today's modified rig. Record skipped tests as skipped and unsupported environments as untested. The gate should express a specific promise, such as no stale camera owner after interruption, rather than an unmeasurable label such as professional quality achieved.

## Acceptance checks and Claude handoff

Demonstrate that a deliberate small defect causes the relevant fixture to fail with a useful reason, then restore the fixture. This checks that the test is actually sensitive to its intended failure. Verify teardown after a failed assertion so one scenario cannot contaminate the next. Keep a compact failure packet containing build identity, scenario, first failed expectation, relevant trace, and representative visual evidence.

Ask Claude to choose the smallest scenario that could disprove its change, then explain what remains outside that scenario. This keeps usage focused while preserving engineering honesty. The strongest test report is specific enough for another developer to reproduce without reconstructing a long conversation.

Related: [Performance](04%20Performance%20budgets%20and%20worst%20moments.md) · [Build identity](10%20Blender%20artifact%20identity%20and%20review%20gates.md) · [Save fencing](06%20Save%20fencing%20and%20durable%20awards.md) · [Index](INDEX.md).
