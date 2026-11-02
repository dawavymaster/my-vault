---
title: SlimTranscoderStatus — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/SlimTranscoderStatus.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/SlimTranscoderStatus.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SlimTranscoderStatus

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/SlimTranscoderStatus.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the backend transcoding state of a SLIM model, from upload through
transcoding to success or failure.


Describes the backend transcoding state of a SLIM model. The status progresses
as the model is uploaded to the content-delivery network and transcoded into
SLIM assets. The **DebugVisualizations** panel in the Developer Console can
color-code models by this status to surface which models have successfully
transcoded and which have failed.


## Items

### Unknown

The transcoding status has not yet been determined. This is the initial
state before the model has been queried. Shown as yellow in the debug tint
overlay.


**Value:** 0

### Transcoding

SLIM transcoding is currently in progress on the backend. The model is
expected to transition to Succeeded or Failed once transcoding completes.
Shown as blue in the debug tint overlay.


**Value:** 1

### Succeeded

Transcoding completed successfully and the SLIM assets are available for
streaming. Shown as green in the debug tint overlay.


**Value:** 2

### Failed

Transcoding did not complete successfully. Shown as red in the debug tint
overlay.


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
