---
title: "Source of truth and artifact lineage"
tags: [development, production-and-release]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Source of truth and artifact lineage

Related: [Discipline index](INDEX.md) · [A release is more than one place file](A%20release%20is%20more%20than%20one%20place%20file.md) · [Reviewable change boundaries](Reviewable%20change%20boundaries.md) · [Project constraints and evidence freshness](../../Knowledge/Concepts/Project%20constraints%20and%20evidence%20freshness.md)

A project can accumulate several plausible versions of the same feature: a Blender source, exported mesh, imported object, historical script dump and current live script. Identify which artifact is authoritative for each decision. The source model owns editable geometry; the current game determines present runtime behavior; the vault records intent, evidence and approved constraints.

Roblox's project model distinguishes places and reusable assets. [Projects](https://create.roblox.com/docs/projects) The proposed lineage record connects them without pretending they are interchangeable. For a changed asset, store its source path, export settings, output identifier, imported destination and the code or configuration that refers to it. Preserve enough version information to reproduce the import later.

Validate a lineage record by starting from the runtime reference and tracing backward to the exact source revision. If the chain stops at an ambiguous filename, resolve that ambiguity before replacing anything. Do not overwrite current scripts with a historical export just because its name resembles the desired system. When two assistants work concurrently, record ownership and compare current state immediately before integration. This prevents a well-intended art update from silently restoring old combat behavior. A useful knowledge base makes these boundaries searchable, so future work begins from current evidence instead of the longest available transcript.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
