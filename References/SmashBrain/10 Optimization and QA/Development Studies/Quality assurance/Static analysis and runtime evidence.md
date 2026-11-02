---
title: "Static analysis and runtime evidence"
tags: [development, quality-assurance]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Static analysis and runtime evidence

Related: [Discipline index](INDEX.md) · [Behavior oracles before automation](Behavior%20oracles%20before%20automation.md) · [Error triage by player impact](Error%20triage%20by%20player%20impact.md) · [Code map](../../../08%20Scripting%20and%20APIs/SMASH%20Production/Code%20map.md)

Static analysis and playtesting answer different questions. A type warning can reveal a possible invalid value before execution; a runtime test shows what happened in a particular scenario. Neither replaces the other. Record existing diagnostics before a change so newly introduced findings can be separated from unrelated historical issues.

Roblox's Script Analysis reports static errors and warnings, while Output records runtime messages and errors. [Script Editor](https://create.roblox.com/docs/studio/script-editor) Use this division to make review concrete. A clean analysis result does not establish network correctness, cleanup or good visual timing. A successful playthrough does not establish that an unvisited branch handles a missing value safely.

For a candidate change, inspect diagnostics in the affected scripts and exercise the branches implied by the new inputs. If an analysis suppression is proposed, state the invariant that makes it safe and how that invariant is checked. Avoid changing broad unrelated typing conventions while fixing a narrow defect unless required. Capture unexpected runtime errors with context and source, then reproduce the smallest relevant case. The final validation note should say which diagnostics were checked, which scenarios ran and what remains untested. Do not reduce quality to a count of zero messages if warnings were hidden or the code path never executed.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
