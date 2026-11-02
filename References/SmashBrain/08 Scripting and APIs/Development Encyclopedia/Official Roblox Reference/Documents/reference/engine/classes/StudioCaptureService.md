---
title: StudioCaptureService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/StudioCaptureService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StudioCaptureService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# StudioCaptureService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StudioCaptureService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A Studio-only service that lets plugins capture screenshots of the active
place's 3D viewport.


`StudioCaptureService` is a Studio-only service that lets plugins capture
screenshots of the active place's 3D viewport. Use
[RequestScreenshotPermissionAsync()](StudioCaptureService.md)
to obtain the user's permission,
[CanCaptureScreenshot()](StudioCaptureService.md) to
check whether a capture is currently possible, and
[CaptureScreenshot()](StudioCaptureService.md) to
request an image of the current view. All members require plugin security and
are only available within Studio.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Instances

## Methods

### StudioCaptureService:CanCaptureScreenshot

Returns whether a screenshot can currently be captured.


Returns `false` when there is a known reason a screenshot cannot be
captured — for example, when this is not the active [DataModel](DataModel.md) or
the plugin does not have permission — and `true` otherwise. A return value
of `true` does not guarantee that
[CaptureScreenshot()](StudioCaptureService.md) will
succeed, because conditions can change between the two calls.


**Returns**

- result (`boolean`): A boolean that is `false` when a screenshot is known to be
uncapturable, or `true` otherwise.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

### StudioCaptureService:CaptureScreenshot

Captures a screenshot of the active place according to the provided
options.


Captures a screenshot of the active [DataModel](DataModel.md) according to
`screenshotOptions` and returns a [StudioScreenshotCapture](StudioScreenshotCapture.md) in the
requested format. If an image of the requested size cannot be captured at
the requested position, the capture fails rather than clipping the image.

The `screenshotOptions` dictionary accepts the following keys:

- `Position` — a [Vector2](../datatypes/Vector2.md) top-left offset of the captured
  region. Must be non-negative and defaults to `(0, 0)`.
- `CaptureSize` — a [Vector2](../datatypes/Vector2.md) size of the region to capture. Both
  components must be positive.
- `OutputSize` — a [Vector2](../datatypes/Vector2.md) size of the returned image. Both
  components must be positive; when it differs from `CaptureSize`,
  `ResampleMode` must also be provided.
- `ResampleMode` — the resampling filter used when `OutputSize` differs
  from `CaptureSize`.
- `Format` — an [StudioCaptureScreenshotFormat](../enums/StudioCaptureScreenshotFormat.md) for the returned
  buffer. Defaults to [StudioCaptureScreenshotFormat.RGBA8](../enums/StudioCaptureScreenshotFormat.md).
- `UICaptureMode` — an [UICaptureMode](../enums/UICaptureMode.md) controlling whether UI is
  included in the capture. Defaults to [UICaptureMode.All](../enums/UICaptureMode.md).

The returned [StudioScreenshotCapture](StudioScreenshotCapture.md) is populated asynchronously:
its image buffer becomes available only after the capture and encoding
complete, and any errors are reported on the capture object.


**Parameters**

- screenshotOptions (`Dictionary`): A dictionary of options controlling the capture, such as `Position`,
`CaptureSize`, `OutputSize`, `ResampleMode`, `Format`, and
`UICaptureMode`.


**Returns**

- result (`StudioScreenshotCapture`): A [StudioScreenshotCapture](StudioScreenshotCapture.md) that holds the requested image in
the requested format.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

### StudioCaptureService:RequestScreenshotPermissionAsync

Requests the user's permission for the plugin to capture screenshots from
the Studio 3D view.


This yielding function asks the user to grant the plugin permission to
capture screenshots from their Studio 3D view, returning `true` if
permission is granted and `false` otherwise. It can return immediately
without prompting when the plugin's permission is already known from an
earlier session, and it returns `false` without prompting when the global
screenshot setting is disabled.


**Returns**

- result (`boolean`): A boolean that is `true` if the user granted permission and `false`
otherwise.


**Tags:** ["Yields"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#studiocaptureservice) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
