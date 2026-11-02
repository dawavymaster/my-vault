---
title: Capture — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Capture.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Capture.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Capture

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Capture.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A class which defines a piece of content, such as a screenshot or video, taken
in-experience.


Represents a single piece of content — a screenshot or a video — captured
within an experience. A [Capture](Capture.md) records metadata about that content,
including when it was taken ([Capture.CaptureTime](https://create.roblox.com/docs/reference/engine/classes/Capture.md%29), what kind of
content it is ([Capture.CaptureType](https://create.roblox.com/docs/reference/engine/classes/Capture.md%29), the place and experience it
originated from ([Capture.SourcePlaceId](Capture.md) and
[Capture.SourceUniverseId](https://create.roblox.com/docs/reference/engine/classes/Capture.md%29), and where its underlying file is stored
([Capture.LocalId](Capture.md) and [Capture.FilePathString](https://create.roblox.com/docs/reference/engine/classes/Capture.md%29).


**Inherits:** [Object](Object.md)

**Descendants:** [ScreenshotCapture](ScreenshotCapture.md), [VideoCapture](VideoCapture.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

## Properties

### Capture.CaptureTime

The date and time at which the capture was taken.


The date and time at which the capture was taken, as a
[DateTime](../datatypes/DateTime.md). It defaults to the moment the [Capture](Capture.md) is
created. This property is read-only.


**Type:** DateTime

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Capture"]

### Capture.CaptureType

Indicates whether the capture is a screenshot or a video.


Indicates the kind of content the capture holds, as an [CaptureType](../enums/CaptureType.md)
value. Defaults to [CaptureType.Screenshot](../enums/CaptureType.md). This property is
read-only.


**Type:** CaptureType

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Capture"]

### Capture.FilePathString

The local filesystem path to the capture's file, as a string.


The path to the capture's file on the local filesystem, returned as a
string. It resolves to the file backing the capture in local capture
storage, or an empty string when no file is associated with the capture.
This property is read-only.


**Type:** string

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Capture"]

### Capture.LocalId

A temporary local identifier for the capture's stored file.


A local identifier for the capture's stored file, in the form
`rbxtemp://<key>`. It is empty until the capture has been saved to local
capture storage, after which it references the stored file by key. This
property is read-only.


**Type:** string

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Capture"]

### Capture.SourcePlaceId

The ID of the place in which the capture was taken.


The [PlaceId](DataModel.md) of the place in which the capture
was taken. Defaults to `0` when the source place is unknown or unset. This
property is read-only.


**Type:** int64

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Capture"]

### Capture.SourceUniverseId

The ID of the experience in which the capture was taken.


The universe (experience) ID of the experience in which the capture was
taken. Defaults to `0` when the source universe is unknown or unset. This
property is read-only.


**Type:** int64

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Capture"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#capture) — 6 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
