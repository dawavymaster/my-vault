---
title: FinishRecordingOperation — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/FinishRecordingOperation.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/FinishRecordingOperation.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# FinishRecordingOperation

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/FinishRecordingOperation.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls how [ChangeHistoryService:FinishRecording()](../classes/ChangeHistoryService.md) completes or
discards a recording session.


Controls what [ChangeHistoryService:FinishRecording()](../classes/ChangeHistoryService.md) does when a
plugin ends a recording. Pass [FinishRecordingOperation.Commit](FinishRecordingOperation.md) to push
recorded changes onto the undo/redo stack,
[FinishRecordingOperation.Append](FinishRecordingOperation.md) to merge them with the previous entry
when possible, or [FinishRecordingOperation.Cancel](FinishRecordingOperation.md) to discard them.


## Items

### Cancel

Cancels the recording, automatically undoing any work in progress.


**Value:** 0

### Commit

Commits the recorded work.


**Value:** 1

### Append

Commits the recorded work and merges with the previous recording if
possible.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
