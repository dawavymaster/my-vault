---
title: "Architecture - Engine Reference Hub"
date: "2026-10-24"
tags: ["godot", "reference-hub", "architecture"]
note_kind: "index"
implementation_tested: false
---

# Architecture

This hub groups 8 whole imported source pages by their documented subject or class family. Use their actual cross-references to follow dependencies; this grouping does not assert Roblox API equivalence. Import status remains automated and unreviewed at page level. Original SMASH transfer exercises are linked from the library index.

- [2D coordinate systems and 2D transforms](../Reference/engine_details/architecture/2d_coordinate_systems.md) — documentation-page
- [Common engine methods and macros](../Reference/engine_details/architecture/common_engine_methods_and_macros.md) — documentation-page
- [Core types](../Reference/engine_details/architecture/core_types.md) — documentation-page
- [Godot's architecture overview](../Reference/engine_details/architecture/godot_architecture_diagram.md) — documentation-page
- [Internal rendering architecture](../Reference/engine_details/architecture/internal_rendering_architecture.md) — documentation-page
- [Object class](../Reference/engine_details/architecture/object_class.md) — documentation-page
- [Unit testing](../Reference/engine_details/architecture/unit_testing.md) — documentation-page
- [Variant class](../Reference/engine_details/architecture/variant_class.md) — documentation-page

Related: [Library index](../INDEX.md).

## SMASH applicability

**Original transfer guidance:** Read architecture pages to understand ownership, subsystem boundaries, and where engine work occurs. Transfer the questions about dependency and lifetime rather than recreating Godot internals in Luau. A small explicit component contract is more useful than a broad engine-inspired rewrite.

Applied exercise: [01 Scene contracts without path coupling](../Bridge%20Studies/01%20Scene%20contracts%20without%20path%20coupling.md).

Related: [Library index](../INDEX.md) · [Bridge study index](../Bridge%20Studies/INDEX.md).
