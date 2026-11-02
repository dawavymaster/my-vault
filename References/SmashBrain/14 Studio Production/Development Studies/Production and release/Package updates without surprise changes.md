---
title: "Package updates without surprise changes"
tags: [development, production-and-release]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Package updates without surprise changes

Related: [Discipline index](INDEX.md) · [Dependency ordering and readiness gates](Dependency%20ordering%20and%20readiness%20gates.md) · [Reviewable change boundaries](Reviewable%20change%20boundaries.md) · [Blender pipeline](../../../05%20Models%20and%20Materials/Production%20Guides/Blender%20pipeline.md)

Reusable packages can improve consistency, but automatic propagation can also move an unreviewed change into several contexts. Identify where a package is used and whether each consumer expects the same behavior. A decorative prop and a gameplay-bearing door should not share an update policy merely because both are packaged models.

Roblox supports package version history, selective updates and automatic updates. [Packages](https://create.roblox.com/docs/projects/assets/packages) The proposed release policy selects the appropriate behavior per dependency. Record the intended revision in the feature manifest and evaluate a candidate in the contexts that depend on it. Do not assume a visually small package update is behaviorally small if it changes scripts, collision or attachment names.

Test the package in a representative arena, under a cinematic camera and in any system that queries its children. Check whether local overrides are intentional and whether updating preserves them as expected. Verify asset permissions separately, since packaging does not make restricted media universally usable. Before a broad update, identify the rollback revision and the owner who will approve integration. For SMASH, packages should help preserve tested contracts and shared visual quality, not become an invisible route around current project constraints or a reason to replace approved behavior without comparison.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
