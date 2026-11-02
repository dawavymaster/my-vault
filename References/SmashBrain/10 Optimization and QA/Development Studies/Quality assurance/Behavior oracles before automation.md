---
title: "Behavior oracles before automation"
tags: [development, quality-assurance]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Behavior oracles before automation

Related: [Discipline index](INDEX.md) · [Risk based test selection](Risk%20based%20test%20selection.md) · [Test data and repeatable fixtures](Test%20data%20and%20repeatable%20fixtures.md) · [INDEX](../../../99%20Vault%20Administration/Rules/INDEX.md)

A test needs an independent definition of the correct result. If it merely repeats the same formula as the implementation, both can share the same mistake. Start with an approved rule expressed as observable behavior: which player may act, which outcome is accepted, what state changes and what must remain unchanged.

Studio's testing modes supply environments for exercising behavior. [Studio testing modes](https://create.roblox.com/docs/studio/testing-modes) They do not decide the acceptance rule. For SMASH, write an oracle for a non-G attack that explicitly checks the absence of stun and knockdown as well as the intended damage or presentation. Avoid relying only on an internal flag whose meaning may have drifted from actual movement restrictions.

Use a small sequence with known starting state, input and expected externally visible result. Include an invalid attempt so the test can demonstrate that rejection works. Where exact values are approved, record them from current authoritative configuration, not an old archive. For visual quality, use a reference comparison with stated viewing conditions rather than pretending every aesthetic judgment is binary. When a test fails, distinguish a changed requirement from a defect before updating the expectation. A green result becomes useful only when the reviewer understands what it proves, what assumptions it depends on and which important behaviors remain outside its scope.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
