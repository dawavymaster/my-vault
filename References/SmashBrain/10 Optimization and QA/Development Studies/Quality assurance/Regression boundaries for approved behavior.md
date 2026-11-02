---
title: "Regression boundaries for approved behavior"
tags: [development, quality-assurance]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Regression boundaries for approved behavior

Related: [Discipline index](INDEX.md) · [Visual regression with matched conditions](Visual%20regression%20with%20matched%20conditions.md) · [Cancellation matrix for temporary features](Cancellation%20matrix%20for%20temporary%20features.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)

An improvement can accidentally replace a behavior the owner already approved. Establish protected references before reviewing the change: current locomotion, approved UI art and interaction, existing control mapping and the G-only stun/knockdown rule. These are constraints on the proposed implementation, not optional aesthetic suggestions.

Roblox's version history provides revisions that can support comparisons when the correct baseline is identified. [Version History](https://create.roblox.com/docs/projects/version-history) An old exported script or research note is not automatically that baseline. Inspect current implementation for future code work and record the revision used. A historical screenshot may show intent but cannot prove every current interaction detail.

For a narrow VFX or audio change, verify that movement speed, camera return, input availability and damage outcomes remain as approved. Test non-G actions for indirect control denial through constraints, anchoring, forced animation or blocked input, rather than checking only a named stun flag. For UI, compare state behavior as well as appearance. If a requested improvement genuinely requires changing a protected behavior, make that conflict explicit before implementation. Keep the vault record focused on what changed and what was verified so later contributors can distinguish a new approval from an accidental drift or an untested research proposal.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
