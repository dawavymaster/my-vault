---
title: "Error triage by player impact"
tags: [development, quality-assurance]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Error triage by player impact

Related: [Discipline index](INDEX.md) · [Minimal reproduction and state capture](Minimal%20reproduction%20and%20state%20capture.md) · [Static analysis and runtime evidence](Static%20analysis%20and%20runtime%20evidence.md) · [Open issues](../../../99%20Vault%20Administration/History/Open%20issues.md)

An error's frequency and its consequence are separate dimensions. One failure that loses a reward can matter more than many harmless warnings. Group reports by symptom, affected version, platform and player-visible outcome, then identify whether the problem blocks play, corrupts state, degrades feedback or simply adds diagnostic noise.

Roblox's Error Report provides client/server errors and filters including version and platform. [Error Report](https://create.roblox.com/docs/production/analytics/error-report) Use those views to locate patterns around a change, but inspect representative occurrences before assuming every message has the same cause. A repeated stack trace may be one root issue affecting many users; many different traces may share one missing dependency.

For each candidate incident, assign an owner, reproduction status and containment option. Preserve enough context to connect the error with a specific action without collecting unnecessary personal information. Do not suppress a warning merely to make a dashboard look clean. Verify whether a fix reduces the actual failed behavior as well as the message count. In the vault, distinguish reported, reproduced, fixed in a candidate and verified in the intended environment. The triage record should help the next contributor decide what to do, not bury urgent failures inside a chronological list of every log line.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
