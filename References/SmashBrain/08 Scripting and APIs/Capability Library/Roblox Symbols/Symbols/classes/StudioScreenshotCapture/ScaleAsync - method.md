---
title: StudioScreenshotCapture:ScaleAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/StudioScreenshotCapture/methods/StudioScreenshotCapture:ScaleAsync
owner: StudioScreenshotCapture
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/StudioScreenshotCapture.yaml
source_sha256: 51c9bc7e6aea671f170c0a1be58a67d788267d2d9c668d5e0f99d3e7661c47da
member_sha256: 5a42eb1ae71e6c3a3a1ccaf8af053d5513926bf7c16bc57b050d62d3327b7d77
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StudioScreenshotCapture.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# StudioScreenshotCapture:ScaleAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StudioScreenshotCapture.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#studioscreenshotcapture) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
StudioScreenshotCapture:ScaleAsync(strategy: ResamplerMode, newSize: Vector2) -> StudioScreenshotCapture
```

Produces a new capture containing a resized copy of this capture's image.

Returns a new [StudioScreenshotCapture](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StudioScreenshotCapture.md) whose image is computed from
this capture, resized to `newSize` using the given [ResamplerMode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ResamplerMode.md).
The original capture is not modified. [ResamplerMode.Default](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ResamplerMode.md)
resamples with bilinear filtering, while [ResamplerMode.Pixelated](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ResamplerMode.md)
uses nearest-neighbor (point) sampling; the scaled capture inherits this
capture's [Position](Position%20-%20property.md),
[OriginalSize](OriginalSize%20-%20property.md),
[BufferFormat](BufferFormat%20-%20property.md), and
[UICaptureMode](UICaptureMode%20-%20property.md).

This method yields until the scaled image has been encoded. It errors if
`newSize` is not positive, or if this capture's
[BufferStatus](BufferStatus%20-%20property.md) is not
[StudioCaptureBufferStatus.Ready](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/StudioCaptureBufferStatus.md).

### Parameters

**strategy** — `ResamplerMode` — [ResamplerMode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ResamplerMode.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [ResamplerMode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ResamplerMode.md) used to resample the image.
[ResamplerMode.Default](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ResamplerMode.md) applies bilinear filtering;
[ResamplerMode.Pixelated](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ResamplerMode.md) applies nearest-neighbor (point)
sampling.

**newSize** — `Vector2` — [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The width and height, in pixels, of the scaled image.

### Returns

**Result 1** — `StudioScreenshotCapture` — [StudioScreenshotCapture](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StudioScreenshotCapture.md)

A new [StudioScreenshotCapture](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StudioScreenshotCapture.md) whose image is this capture
scaled to `newSize`.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields"
  ],
  "security": "PluginSecurity",
  "thread_safety": "Unsafe",
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StudioScreenshotCapture.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/StudioScreenshotCapture#ScaleAsync) · [Exact member record](../../../Records/Members/dbbd28e14939175080bb.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
