---
title: "Staging parity and deliberate differences"
tags: [development, production-and-release]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Staging parity and deliberate differences

Related: [Discipline index](INDEX.md) · [Dependency ordering and readiness gates](Dependency%20ordering%20and%20readiness%20gates.md) · [Configuration snapshots between rounds](Configuration%20snapshots%20between%20rounds.md) · [Public release](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Public%20release.md)

A staging environment is useful only when its differences from production are understood. Record ownership, permissions, data namespaces, enabled features, player counts and service availability. A test can pass because staging omits exactly the integration that causes the production failure.

Roblox experience configs distinguish staged values from published values. [Experience configs](https://create.roblox.com/docs/production/configs) The proposed SMASH practice is to maintain a parity sheet rather than assume a staging copy is equivalent. Keep production player data isolated, but exercise representative schemas and failure responses. A safer environment should still reproduce the behavior being evaluated.

Before a release candidate is accepted, list the differences that could affect the changed feature. For an audio update, permissions may be critical; for a reward change, data and receipt handling matter; for a cinematic, actual client rendering and network conditions matter. Recheck the candidate against the intended experience context where authorized. Do not silently publish, transfer ownership or change live configuration as part of a research task. The handoff should state which checks were completed in staging and which remain dependent on owner-controlled production verification. This keeps a successful local test from being presented as broader evidence than it provides.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
