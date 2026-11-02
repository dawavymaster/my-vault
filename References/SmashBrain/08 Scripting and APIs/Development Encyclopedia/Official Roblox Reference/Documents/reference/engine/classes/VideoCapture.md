---
title: VideoCapture — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/VideoCapture.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VideoCapture.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# VideoCapture

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VideoCapture.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A child class of [Capture](Capture.md) for videos.


A child class of [Capture](Capture.md) for videos.


**Inherits:** [Capture](Capture.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

## Properties

### VideoCapture.FilePath

Requires `RobloxScript` security. The local file system path to the
recorded video file.


Requires `RobloxScript` security; experience scripts cannot read it even
when they hold the [VideoCapture](VideoCapture.md) object. Absolute path on the
user's device to the video file this capture represents: the temporary
file while recording is in progress, or, after
[PromptSaveCapturesToGallery()](CaptureService.md),
the permanent gallery location. Defaults to an empty string until a
recording has produced a video file.


**Type:** string

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Capture"]

### VideoCapture.TimeLength

The length of the recorded video, in seconds.


Duration of the video capture, in seconds. Populated once recording
finishes, whether via
[StopVideoCapture()](CaptureService.md) or because
the capture's time limit was reached. Defaults to `0` until recording has
finished.


**Type:** double

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Capture"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#videocapture) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
