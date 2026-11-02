---
title: 'MDN — MediaTrackConstraints: logicalSurface property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/logicalSurface
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8c55bfc945ab5c8ec58c0956389a0dbe07f34f279beca861b32184ea9a02933f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 302
---

# MDN — MediaTrackConstraints: logicalSurface property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [MediaDevices: getDisplayMedia() method](Web-API-MediaDevices-getDisplayMedia--a364fca208.md) · [MediaDevices: getSupportedConstraints() method](Web-API-MediaDevices-getSupportedConstraints--d75f4cd18a.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [MediaStreamTrack: getSettings() method](Web-API-MediaStreamTrack-getSettings--db5dee0684.md) · [MediaTrackConstraints](Web-API-MediaTrackConstraints--c3c44b1a96.md) · [Capabilities, constraints, and settings](Web-API-Media_Capture_and_Streams_API-Constraints--6ece2e7c33.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/logicalSurface) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediatrackconstraints/logicalsurface/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediatrackconstraints/logicalsurface/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.MediaStreamTrack.applyConstraints.logicalSurface_constraint`

## Reference text

The [MediaTrackConstraints](Web-API-MediaTrackConstraints--c3c44b1a96.md) dictionary's **`logicalSurface`** property is a [`ConstrainDOMString`](Web-API-MediaTrackConstraints--c3c44b1a96.md) describing the requested or mandatory constraints placed upon the value of the [`logicalSurface`](Web-API-MediaStreamTrack-getSettings--db5dee0684.md) constrainable property.

This is used to specify whether or
not [getDisplayMedia()](Web-API-MediaDevices-getDisplayMedia--a364fca208.md) should allow the
user to choose display surfaces which are not necessarily fully visible on the screen,
such as occluded windows or the complete content of windows which are large enough to
require scrolling to see their entire contents.

If needed, you can determine whether or not this constraint is supported by checking
the value of [`logicalSurface`](Web-API-MediaDevices-getSupportedConstraints--d75f4cd18a.md) as returned by
a call to [MediaDevices.getSupportedConstraints()](Web-API-MediaDevices-getSupportedConstraints--d75f4cd18a.md). However, typically this
is unnecessary since browsers will ignore any constraints they're unfamiliar with.

## Value

A [`ConstrainBoolean`](Web-API-MediaTrackConstraints--c3c44b1a96.md) which is `true` if logical surfaces should be permitted among the selections available to the user.

See [how constraints are defined](Web-API-Media_Capture_and_Streams_API-Constraints--6ece2e7c33.md).

## Usage notes

You can check the setting selected by the user agent after the display media has been
created by [getDisplayMedia()](Web-API-MediaDevices-getDisplayMedia--a364fca208.md) by calling
[getSettings()](Web-API-MediaStreamTrack-getSettings--db5dee0684.md) on the display media's
video [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md), then checking the value of the
[`logicalSurface`](Web-API-MediaStreamTrack-getSettings--db5dee0684.md) property.

For example, if your app needs to know if the selected display surface is a logical
one:

```js
let isLogicalSurface = displayStream
  .getVideoTracks()[0]
  .getSettings().logicalSurface;
```

Following this code, `isLogicalSurface` is `true` if the display
surface contained in the stream is a logical surface; that is, one which may not be
entirely onscreen, or may even be entirely offscreen.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/logicalSurface)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/logicalSurface)

## See also

- [Screen Capture API](Web-API-Screen_Capture_API--a1d20ba07f.md)
- [Using the Screen Capture API](Web-API-Screen_Capture_API-Using_Screen_Capture--184d7208d8.md)
- [Capabilities, constraints, and settings](Web-API-Media_Capture_and_Streams_API-Constraints--6ece2e7c33.md)
- [MediaTrackConstraints](Web-API-MediaTrackConstraints--c3c44b1a96.md)
- [MediaDevices.getSupportedConstraints()](Web-API-MediaDevices-getSupportedConstraints--d75f4cd18a.md)
