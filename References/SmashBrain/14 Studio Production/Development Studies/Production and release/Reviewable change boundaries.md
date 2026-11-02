---
title: "Reviewable change boundaries"
tags: [development, production-and-release]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Reviewable change boundaries

Related: [Discipline index](INDEX.md) · [Source of truth and artifact lineage](Source%20of%20truth%20and%20artifact%20lineage.md) · [Acceptance gates and owner handoff](Acceptance%20gates%20and%20owner%20handoff.md) · [Decisions](../../../99%20Vault%20Administration/History/Decisions.md)

A change should have a clear reason and a limited surface that can be reviewed. Describe the trigger, old behavior, intended new behavior and protected dependencies. Avoid mixing a visual improvement, architecture rewrite and economy adjustment merely because they touch the same hero or interface.

Roblox's version history supports inspecting and restoring revisions. [Version History](https://create.roblox.com/docs/projects/version-history) The production recommendation is to pair each candidate with a concise scope record and an evidence packet. A revision identifier alone does not explain why an unrelated system changed. Keep experiments and abandoned alternatives out of the final handoff unless they explain a necessary tradeoff.

For SMASH, a request to improve an impact effect should state whether it changes only presentation. Verify that damage, mobility, camera ownership and input behavior remain within existing approval. If implementation reveals a necessary dependency change, document it before expanding the patch. Compare current files before applying edits so concurrent work is preserved. During review, ask another reader to identify the affected player behavior from the description without reading the full conversation. If that is difficult, the scope may still be too broad or poorly explained. The result should be reversible and testable as a coherent unit, rather than a large collection of unrelated fixes.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
