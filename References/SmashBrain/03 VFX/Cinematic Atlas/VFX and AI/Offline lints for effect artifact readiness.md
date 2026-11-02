---
title: "Offline lints for effect artifact readiness"
tags: [research, vfx, ai-authoring]
date: 2026-10-16
status: researched-guidance
implementation: false
---

# Offline lints for effect artifact readiness

**Source basis:** Blender’s API documentation distinguishes operator execution status from returned scene objects. File and artifact validation must therefore inspect actual results. [Blender Python API — Using Operators](https://docs.blender.org/api/main/info_gotchas_operators.html)

Many preventable effect failures can be detected before opening a live project. An offline lint can check that required files exist, identifiers are unique, dimensions match the declared atlas layout and timelines use explicit units. It can also detect missing end states, unresolved anchors and dependencies that have no recorded origin. These checks do not judge beauty, but they remove avoidable ambiguity from the handoff and make later engine testing more focused.

Define a readiness report with separate categories: structure, resources, lifecycle, compatibility assumptions and visual review status. A file passing structural validation should not automatically become approved. For a flipbook, verify cell divisibility, frame count and consistent image format. For geometry, inspect declared bounds, material names and expected coordinate conventions using an appropriate offline reader. For a generated script, validate syntax with the correct language tool where available; a plain text search is not a substitute for parsing. Do not install a new tool merely to make a report appear complete.

The failure case is a lint that checks only filenames and misses a zero-byte export or a mismatched revision. Another is a checker that repeats the generator's assumptions so both agree on the same mistake. Add independent fixtures with deliberately missing frames, duplicate layer IDs and unsupported schema versions. Separate measured values from user-provided claims in the report. A declared particle budget is not an observed rendering cost, and an image's pixel dimensions do not establish its apparent quality at gameplay distance.

For the proposed workflow, run the lint on a copied artifact bundle, preserve its machine-readable output and attach a short human explanation of failures. Fix only the affected dependency or field, then rerun the relevant checks. Keep unresolved engine permissions, asset availability and device performance visible as not tested. The report should help a later specialist decide what evidence is still needed, not serve as a decorative green badge. A useful automated check narrows uncertainty precisely while respecting the limits of what static files can prove.

**Evidence scope:** Original production guidance grounded in the cited source; no authored effect, rendered preview, gameplay test or installed-tool compatibility pass is claimed.

Related: [VFX and AI index](INDEX.md) · [Effect manifests with stable identifiers and explicit units](Effect%20manifests%20with%20stable%20identifiers%20and%20explicit%20units.md) · [Resumable authoring after failed tool calls](Resumable%20authoring%20after%20failed%20tool%20calls.md) · [Regression galleries and evidence-based promotion](Regression%20galleries%20and%20evidence-based%20promotion.md) · [Existing study: Asset readiness and honest visual fallbacks](../../Development%20Studies/VFX%20production/Asset%20readiness%20and%20honest%20visual%20fallbacks.md)

<!-- atlas:lab -->
## Executed companion experiment

[Offline VFX brief validator](../../../90%20Research%20Archive/Campaigns/Cinematic%20VFX%20Atlas%202026-10-15/Research%20lab/AI%20VFX%20briefs%20-%20an%20offline%20validation%20experiment.md) demonstrates declaration checks and deliberate failures. It does not render or export an engine effect.
<!-- /atlas:lab -->
