---
title: 'MDN — MediaTrackConstraints: displaySurface property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/displaySurface
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2417f0d5b03b954b4dd34cb31d2a138bc8f079290a32a027586afcff09124455
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 463
---

# MDN — MediaTrackConstraints: displaySurface property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [MediaDevices: getDisplayMedia() method](Web-API-MediaDevices-getDisplayMedia--a364fca208.md) · [MediaDevices: getSupportedConstraints() method](Web-API-MediaDevices-getSupportedConstraints--d75f4cd18a.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [MediaStreamTrack: getSettings() method](Web-API-MediaStreamTrack-getSettings--db5dee0684.md) · [MediaTrackConstraints](Web-API-MediaTrackConstraints--c3c44b1a96.md) · [Capabilities, constraints, and settings](Web-API-Media_Capture_and_Streams_API-Constraints--6ece2e7c33.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/displaySurface) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediatrackconstraints/displaysurface/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediatrackconstraints/displaysurface/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.MediaStreamTrack.applyConstraints.displaySurface_constraint`

## Reference text

The [MediaTrackConstraints](Web-API-MediaTrackConstraints--c3c44b1a96.md) dictionary's **`displaySurface`** property is a [`ConstrainDOMString`](Web-API-MediaTrackConstraints--c3c44b1a96.md) describing the preferred value for the [`displaySurface`](Web-API-MediaStreamTrack-getSettings--db5dee0684.md) constrainable property.

This is set by the application to identify to the user agent the type of display surface (`window`, `browser`, or `monitor`) preferred by the application. It has no effect on what the user can choose to share, but may be used to present the options in a different order.

If needed, you can determine whether or not this constraint is supported by checking the value of [`displaySurface`](Web-API-MediaDevices-getSupportedConstraints--d75f4cd18a.md) as returned by a call to [MediaDevices.getSupportedConstraints()](Web-API-MediaDevices-getSupportedConstraints--d75f4cd18a.md). However, typically this is unnecessary since browsers will ignore any constraints they're unfamiliar with.

## Value

A [`ConstrainDOMString`](Web-API-MediaTrackConstraints--c3c44b1a96.md) which specifies the type of display surface preferred by the application.
This value _does not_ add or remove display sources in the browser's user interface, but may reorder them. You can't use this property to limit the user to a subset of the three display-surface values `window`, `browser`, and `monitor` — but, as you will see below, you can see what was chosen, and reject it.

See [how constraints are defined](Web-API-Media_Capture_and_Streams_API-Constraints--6ece2e7c33.md).

> [!NOTE]
> You cannot set [`monitorTypeSurfaces: "exclude"`](Web-API-MediaDevices-getDisplayMedia--a364fca208.md) at the same time as `displaySurface: "monitor"` as the two settings are contradictory. Trying to do so will result in the associated `getDisplayMedia()` call failing with a `TypeError`.

## Usage notes

You can check the setting selected by the user agent after the display media has been
created by [getDisplayMedia()](Web-API-MediaDevices-getDisplayMedia--a364fca208.md) by calling
[getSettings()](Web-API-MediaStreamTrack-getSettings--db5dee0684.md) on the display media's
video [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md), then checking the value of the
[`displaySurface`](Web-API-MediaStreamTrack-getSettings--db5dee0684.md) property.

For example, if your app prefers not to share a monitor — meaning that there's possibly a non-content backdrop being captured — it can use code similar
to this:

```js
let mayHaveBackdropFlag = false;
let displaySurface = displayStream
  .getVideoTracks()[0]
  .getSettings().displaySurface;

if (displaySurface === "monitor") {
  mayHaveBackdropFlag = true;
}
```

Following this code, `mayHaveBackdrop` is `true` if the display
surface contained in the stream is of type `monitor`.
Later code can use this flag to determine whether or not to perform special processing,
such as to remove or replace the backdrop, or to "cut" the individual display areas out
of the received frames of video.

## Examples

Here are some example constraints objects for `getDisplayMedia()` that make
use of the `displaySurface` property.

```js
dsConstraints = { displaySurface: "window" }; // 'browser' and 'monitor' are also possible
applyConstraints(dsConstraints);
// The user still may choose to share the monitor or the browser,
// but we indicated that a window is preferred.
```

In addition, see the
[Constraint exerciser](Web-API-Media_Capture_and_Streams_API-Constraints--6ece2e7c33.md) example
that demonstrates how constraints are used.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/displaySurface)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/displaySurface)

## See also

- [Screen Capture API](Web-API-Screen_Capture_API--a1d20ba07f.md)
- [Using the Screen Capture API](Web-API-Screen_Capture_API-Using_Screen_Capture--184d7208d8.md)
- [Capabilities, constraints, and settings](Web-API-Media_Capture_and_Streams_API-Constraints--6ece2e7c33.md)
- [MediaTrackConstraints](Web-API-MediaTrackConstraints--c3c44b1a96.md)
- [MediaDevices.getSupportedConstraints()](Web-API-MediaDevices-getSupportedConstraints--d75f4cd18a.md)
