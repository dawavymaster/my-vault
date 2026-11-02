---
title: "Test data and repeatable fixtures"
tags: [development, quality-assurance]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Test data and repeatable fixtures

Related: [Discipline index](INDEX.md) · [Behavior oracles before automation](Behavior%20oracles%20before%20automation.md) · [Minimal reproduction and state capture](Minimal%20reproduction%20and%20state%20capture.md) · [Data and persistence](../../../09%20Physics%20and%20Networking/SMASH%20Production/Data%20and%20persistence.md)

A repeatable test needs a known starting state. Define the minimum fixture: character, approved configuration, match state, inventory or progression values when relevant, and the objects the scenario depends on. Keep test accounts and synthetic records clearly separate from production player data. Do not silently reset live progress to make a reproduction easier.

Roblox's testing modes provide different client/server execution contexts. [Studio testing modes](https://create.roblox.com/docs/studio/testing-modes) Build fixtures to match the question: a local presentation test may use a small isolated scene, while a persistence or authority test needs the appropriate service and server context. Document any substituted dependency so success is not overstated.

For SMASH, use fixtures that exercise both ordinary and boundary states, such as a valid target and a target removed immediately before completion. Record the fixture revision with the test result. Avoid overfitting the setup to the implementation by constructing impossible state that bypasses the real entry path unless the purpose is explicitly robustness testing. Restore the test environment after the run and verify no callbacks or temporary objects survive. When a result depends on randomized choices, record the sequence or seed where controllable. Reproducibility should make failures easier to investigate without pretending that one fixture represents every player history.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
