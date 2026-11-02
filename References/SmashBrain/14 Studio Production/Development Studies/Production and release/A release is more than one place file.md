---
title: "A release is more than one place file"
tags: [development, production-and-release]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# A release is more than one place file

Related: [Discipline index](INDEX.md) · [Source of truth and artifact lineage](Source%20of%20truth%20and%20artifact%20lineage.md) · [Rollback across code config and data](Rollback%20across%20code%20config%20and%20data.md) · [Public release](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Public%20release.md)

A release can depend on scripts, uploaded assets, configuration, persistent data and documentation. Saving one place revision does not automatically capture the exact combination a player experienced. Create a release manifest that identifies each dependency and states which ones are immutable, externally updated or still awaiting permission checks.

Roblox describes projects as collections of places, assets, settings and other resources. [Projects](https://create.roblox.com/docs/projects) Use that scope when planning SMASH delivery. Include the place revision, relevant asset IDs, package revisions, configuration snapshot and data compatibility expectations. Keep candidate, tested and published states separate. A file named final is not sufficient evidence that it reached players.

Before an owner-controlled release, trace one feature from source artwork through exported asset, imported object, script reference and runtime event. Verify that the manifest resolves to the tested combination. If an asset changes independently, record the new dependency and repeat affected checks rather than assuming the place version covers it. The manifest should also identify protected behavior and unresolved limitations. This produces a concrete handoff that another developer can inspect and restore, while avoiding broad claims that the entire game is backed up merely because a single local copy exists.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
