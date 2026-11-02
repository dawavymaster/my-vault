---
title: "Migration compatibility across versions"
tags: [development, production-and-release]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Migration compatibility across versions

Related: [Discipline index](INDEX.md) · [Rollback across code config and data](Rollback%20across%20code%20config%20and%20data.md) · [Source of truth and artifact lineage](Source%20of%20truth%20and%20artifact%20lineage.md) · [Data and persistence](../../../09%20Physics%20and%20Networking/SMASH%20Production/Data%20and%20persistence.md)

A schema or protocol migration may overlap with older running servers. Design the compatibility window explicitly: what old code can read, what new code writes and when obsolete fields may be removed. Renaming a field in one script is not a complete migration if another subsystem still expects the previous representation.

Roblox projects and versioned places provide the delivery context, but they do not automatically establish compatibility between application data formats. [Projects](https://create.roblox.com/docs/projects) The original SMASH recommendation is an expand, adopt and retire plan: support both representations where necessary, move writers deliberately, then remove the old path after evidence shows it is no longer required.

Test representative records from each relevant revision and malformed or partially populated records. Verify that retrying a migration does not repeat rewards, erase valid progress or make an older compatible reader fail. Keep the migration version and outcome in a concise audit trail. Do not run experiments against live player data during a documentation task. Pair the plan with rollback assumptions, because reverting code after writing a new schema may be unsafe. Acceptance includes a documented mixed-version period and a clear retirement condition, not merely one successful conversion in a developer's local fixture.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
