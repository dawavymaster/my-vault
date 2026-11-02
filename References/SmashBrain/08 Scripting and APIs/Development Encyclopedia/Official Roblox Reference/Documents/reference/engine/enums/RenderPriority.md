---
title: RenderPriority — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/RenderPriority.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/RenderPriority.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# RenderPriority

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/RenderPriority.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A list of standard reserved values in BindToRenderStep.


A list of standard reserved values in BindToRenderStep.

See [RunService:BindToRenderStep()](../classes/RunService.md) for the proper usage, as the enum
itself isn't used.


## Items

### First

The lowest reserved priority level; callbacks run before all other
standard priorities.


**Value:** 0

### Input

Runs after `First`; intended for input-processing callbacks.


**Value:** 100

### Camera

Runs after `Input`; intended for camera-update callbacks.


**Value:** 200

### Character

Runs after `Camera`; intended for character-response callbacks.


**Value:** 300

### Last

The highest reserved priority level; callbacks run after all other
standard priorities.


**Value:** 2000

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
