---
title: RolloutState — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/RolloutState.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/RolloutState.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# RolloutState

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/RolloutState.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A three-phase rollout state used to opt in or out of engine features.


Several [Workspace](../classes/Workspace.md) properties use `RolloutState` to support a
three-phase rollout pattern, where a feature is initially opt-in (`Default`
equals disabled), then opt-out (`Default` equals enabled), and finally always
on. `Default` always tracks the current engine-wide phase.


## Items

### Default

Uses the engine-wide rollout default, which changes as the feature
progresses through its rollout phases.


**Value:** 0

### Disabled

Opts out of the feature regardless of the engine-wide rollout phase.


**Value:** 1

### Enabled

Opts in to the feature regardless of the engine-wide rollout phase.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
