---
title: "Tool and plugin evaluation before adoption"
tags: [development, production-and-release]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Tool and plugin evaluation before adoption

Related: [Discipline index](INDEX.md) · [Source of truth and artifact lineage](Source%20of%20truth%20and%20artifact%20lineage.md) · [Dependency ordering and readiness gates](Dependency%20ordering%20and%20readiness%20gates.md) · [Required tools per job](../../Workflows/Required%20tools%20per%20job.md)

A new plugin should solve a named production bottleneck. Write down the current workflow, the expected improvement, the data or files the tool can access and the cost of removing it later. A long installed-tool list does not establish better quality, and a compelling demo does not prove compatibility with the current project.

Roblox's package and asset documentation illustrates why imported dependencies require ownership, permission and version attention. [Packages](https://create.roblox.com/docs/projects/assets/packages) [Assets and permissions](https://create.roblox.com/docs/projects/assets) Apply the same disciplined evaluation to authoring tools without pretending those pages endorse a particular plugin. Verify capabilities against the tool's own current primary documentation before recommending or installing it.

For a candidate, perform a small isolated round trip: create or modify one representative artifact, export it, inspect the output and confirm that the ordinary workflow can still open and maintain it. Record version, licensing requirements, external-service dependencies and any destructive defaults. Respect the user's explicit exclusions for installations and do not infer permission from research interest. For VFXForge or another already owned tool, first inspect the exact installed version and supported export contract. The decision should explain what the tool adds, what remains manual and what evidence supports adoption, rather than assuming every integration advertised on a marketplace will work in SMASH.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
