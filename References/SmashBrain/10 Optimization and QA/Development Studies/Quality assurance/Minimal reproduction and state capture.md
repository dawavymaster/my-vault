---
title: "Minimal reproduction and state capture"
tags: [development, quality-assurance]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Minimal reproduction and state capture

Related: [Discipline index](INDEX.md) · [Multi client observation matrices](Multi%20client%20observation%20matrices.md) · [Timing defects and diagnostic interference](Timing%20defects%20and%20diagnostic%20interference.md) · [Open issues](../../../99%20Vault%20Administration/History/Open%20issues.md)

A useful bug report lets another person reach the failure without reconstructing an entire session from memory. Record the build, mode, hero, map, input method, starting state, action order and observed result. State what should have happened separately. Attach only the logs and captures needed to explain the divergence.

Roblox's debugger offers breakpoints, watched values and call-stack inspection. [Debugging](https://create.roblox.com/docs/studio/debugging) Use those tools after obtaining a repeatable scenario, then narrow the first point where state differs from expectation. A breakpoint can alter timing, so record whether the defect still appears with observation removed. For timing-sensitive failures, low-impact event traces may be a better next investigation.

Reduce the scenario carefully: remove unrelated actions one at a time while retaining the failure. If the bug disappears when a second client leaves, that dependency is evidence, not an inconvenience to omit. Preserve the original longer reproduction as a fallback. Include failed reproduction attempts with the changed condition so the investigator learns the boundary. Do not label a defect fixed because one retry succeeded. The acceptance test should reproduce the old failure on the old revision where possible and show the intended behavior on the candidate, including the neighboring cases that were most likely to regress.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
