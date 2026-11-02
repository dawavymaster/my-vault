---
title: 'MDN — XRViewerPose: views property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRViewerPose/views
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 34a6015fbb8492c828bf10d23280fadd34e1ba55a062d6471a4563636bd0a46e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 191
---

# MDN — XRViewerPose: views property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) · [Movement, orientation, and motion: A WebXR example](Web-API-WebXR_Device_API-Movement_and_motion--60b773f5bf.md) · [XRSession](Web-API-XRSession--dbffcc4638.md) · [XRView](Web-API-XRView--69bbf910d9.md) · [XRView: eye property](Web-API-XRView-eye--b3e24842d0.md) · [XRViewerPose](Web-API-XRViewerPose--271fc75230.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRViewerPose/views) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrviewerpose/views/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrviewerpose/views/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.XRViewerPose.views`

## Reference text

*[secure context required]*

The read-only [XRViewerPose](Web-API-XRViewerPose--271fc75230.md) property **`views`**
returns an array which contains every [XRView](Web-API-XRView--69bbf910d9.md) which must be rendered in
order to fully represent the scene from the viewpoint defined by the viewer pose. For
monoscopic devices, this array contains a single view.

> [!WARNING]
> There is no guarantee that the number of views will
> remain constant over the lifetime of an [XRSession](Web-API-XRSession--dbffcc4638.md). For each frame, you
> should always use the current length of this array rather than caching the value.

Stereo views require two views to render properly, with the left eye's view having its
[eye](Web-API-XRView-eye--b3e24842d0.md) set to the string `left` and the right eye's
view a value of `right`.

## Value

An array of [XRView](Web-API-XRView--69bbf910d9.md) objects, one for each view available as part of the
scene for the current viewer pose. This array's length may potentially vary over the
lifetime of the [XRSession](Web-API-XRSession--dbffcc4638.md) (for example, if the viewer enables or disables
stereo mode on their XR output device).

## Examples

See [`XRViewerPose`](Web-API-XRViewerPose--271fc75230.md) for example code.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRViewerPose/views)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRViewerPose/views)

## See also

- [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md)
- [Movement, orientation, and motion](Web-API-WebXR_Device_API-Movement_and_motion--60b773f5bf.md)
