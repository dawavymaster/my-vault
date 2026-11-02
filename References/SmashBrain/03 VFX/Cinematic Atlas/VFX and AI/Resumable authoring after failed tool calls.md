---
title: "Resumable authoring after failed tool calls"
tags: [research, vfx, ai-authoring]
date: 2026-10-16
status: researched-guidance
implementation: false
---

# Resumable authoring after failed tool calls

**Source basis:** Blender’s consulted development manual explains image-sequence rendering as recoverable output. The broader checkpoint and retry contract below is an original workflow proposal. [Blender development manual — Animation output](https://docs.blender.org/manual/id/dev/render/output/animation.html)

An interrupted computer or failed tool call should not force an AI assistant to reconstruct the entire effect from conversation memory. Divide authoring into durable stages: brief, source inventory, geometry or texture generation, export, inspection and integration readiness. Save a checkpoint after each completed stage with input hashes, output paths and actual status. A checkpoint records evidence of completion, not merely that a command was issued. Unknown outcomes need inspection before retrying a mutation.

Use revisioned output folders so an unfinished attempt cannot overwrite the only approved artifact. For image sequences, preserve individual completed frames and record missing indices. For a Blender build, save the generated script and its intended object ownership before execution, then inspect the actual scene result afterward. A retry should replace or reuse only objects belonging to that build revision. It must not broadly delete unrelated scene content because the previous selection state is unknown.

The failure case is a timeout followed by blindly running the same creation script again, doubling every object. Another is an operator error caused by context, followed by increasingly broad UI actions that alter the user's working scene. Prefer a small diagnostic that identifies the required mode, selection or capability. If the tool cannot provide reliable evidence, stop that dependent step and preserve the prepared artifacts for a later authorized continuation. Do not report a render or import complete just because a file path was requested.

For a proposed recovery drill, interrupt a disposable build between generation and export, then resume from the saved checkpoint. Confirm that completed artifacts retain their hashes, missing outputs are regenerated and no duplicate ownership remains. Inspect the final inventory rather than relying on the last success message. Record the installed tool version and any deviation from the original plan. This workflow is especially relevant after power loss: it makes unfinished work recoverable without pretending that automatic retries are always safe or that a saved prompt contains the full state of a creative application.

**Evidence scope:** Original production guidance grounded in the cited source; no authored effect, rendered preview, gameplay test or installed-tool compatibility pass is claimed.

Related: [VFX and AI index](INDEX.md) · [Geometry Nodes graph contracts and version probes](Geometry%20Nodes%20graph%20contracts%20and%20version%20probes.md) · [Simulation caches and baked output provenance](Simulation%20caches%20and%20baked%20output%20provenance.md) · [Offline lints for effect artifact readiness](Offline%20lints%20for%20effect%20artifact%20readiness.md) · [Existing study: Reusable effect objects need a complete reset contract](../../Development%20Studies/VFX%20production/Reusable%20effect%20objects%20need%20a%20complete%20reset%20contract.md)
