---
title: "Test doubles and service failure boundaries"
tags: [development, quality-assurance]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Test doubles and service failure boundaries

Related: [Discipline index](INDEX.md) · [Test data and repeatable fixtures](Test%20data%20and%20repeatable%20fixtures.md) · [Evidence labels and test completion](Evidence%20labels%20and%20test%20completion.md) · [Data and persistence](../../../09%20Physics%20and%20Networking/SMASH%20Production/Data%20and%20persistence.md)

A simulated service response can make a failure reproducible, but it also narrows what the test proves. Clearly identify which component is real and which is replaced. A fake successful save can test downstream UI handling; it cannot establish that the actual persistence service stores data correctly under contention.

Roblox's testing documentation distinguishes execution contexts, and its analytics documentation notes published-game requirements for event delivery. [Studio testing modes](https://create.roblox.com/docs/studio/testing-modes) [Custom events](https://create.roblox.com/docs/production/analytics/custom-events) Use those limitations to choose the test layer. Keep a local test for formatting, validation or state transitions, then a separate integration check for actual service behavior where the environment permits it.

For SMASH, define representative failure responses such as timeout, unavailable asset, malformed optional configuration and repeated completion. Ensure the test double follows the real contract closely enough to exercise recovery. Include a case where a late success arrives after the caller has canceled. Do not invent unsupported error codes or guarantee exact timing from a mock. The test report should list substitutions beside results so another developer cannot mistake a simulated pass for a live service verification. When the service contract changes, update both the adapter and the fixtures; otherwise a comfortable test suite can preserve an obsolete assumption.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
