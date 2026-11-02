---
title: "Incident containment before broad repair"
tags: [development, production-and-release]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Incident containment before broad repair

Related: [Discipline index](INDEX.md) · [Rollback across code config and data](Rollback%20across%20code%20config%20and%20data.md) · [Configuration defaults and failed retrieval](Configuration%20defaults%20and%20failed%20retrieval.md) · [Open issues](../../../99%20Vault%20Administration/History/Open%20issues.md)

During an incident, the first task is to limit ongoing harm while preserving evidence. Identify the affected feature, players and data, then choose the smallest safe containment option. Disabling one faulty reward path may be more appropriate than changing unrelated combat or deleting broad state. The choice must follow actual evidence and authorized operational controls.

Roblox's Error Report supports examining failures by version and platform, while configs can support deliberately implemented feature controls. [Error Report](https://create.roblox.com/docs/production/analytics/error-report) [Experience configs](https://create.roblox.com/docs/production/configs) Neither guarantees that SMASH already has a safe kill switch. Inventory available controls before relying on them, and document what each one actually stops.

Record the incident start, known symptoms, current candidate explanation and containment action. Preserve relevant logs without collecting unnecessary personal data. Verify that containment works for new and already-running sessions and does not leave players trapped in an intermediate state. Then investigate and prepare a narrowly scoped repair with regression checks. Reopening requires evidence that the failure path is corrected and that any affected persistent state has a considered recovery plan. Avoid making speculative live changes merely to produce activity. A calm, explicit incident record helps distinguish what was known at each decision from conclusions reached afterward.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
