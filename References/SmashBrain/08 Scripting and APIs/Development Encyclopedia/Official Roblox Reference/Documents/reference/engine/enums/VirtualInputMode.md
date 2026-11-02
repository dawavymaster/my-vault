---
title: VirtualInputMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/VirtualInputMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/VirtualInputMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# VirtualInputMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/VirtualInputMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the current operational state of a [VirtualInputManager](../classes/VirtualInputManager.md).


Describes the current operational state of a [VirtualInputManager](../classes/VirtualInputManager.md). The
service reports a value from this enum to indicate whether it is idle,
actively capturing input events, or replaying a previously captured sequence.
Transitions are driven by calls to `StartRecording()`, `StopRecording()`,
`StartPlaying()`, and `StopPlaying()`.


## Items

### None

The [VirtualInputManager](../classes/VirtualInputManager.md) is idle and neither recording nor playing
back input.


**Value:** 0

### Recording

The [VirtualInputManager](../classes/VirtualInputManager.md) is actively capturing input events into a
sequence.


**Value:** 1

### Playing

The [VirtualInputManager](../classes/VirtualInputManager.md) is replaying a previously recorded input
sequence.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
