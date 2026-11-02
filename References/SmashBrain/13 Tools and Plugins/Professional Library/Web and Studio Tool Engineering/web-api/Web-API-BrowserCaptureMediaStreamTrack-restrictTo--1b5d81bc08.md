---
title: 'MDN — BrowserCaptureMediaStreamTrack: restrictTo() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/BrowserCaptureMediaStreamTrack/restrictTo
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e171e96c5f7895603a5402c7a8e577588399c1c654cf8a8e2ddda73311a9ed5e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 220
upstream_status:
- experimental
---

# MDN — BrowserCaptureMediaStreamTrack: restrictTo() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Screen Capture API](Web-API-Screen_Capture_API--a1d20ba07f.md) · [Using the Element Capture and Region Capture APIs](Web-API-Screen_Capture_API-Element_Region_Capture--6e96b77b4e.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/BrowserCaptureMediaStreamTrack/restrictTo) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/browsercapturemediastreamtrack/restrictto/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/browsercapturemediastreamtrack/restrictto/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.BrowserCaptureMediaStreamTrack.restrictTo`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/BrowserCaptureMediaStreamTrack/restrictTo)*[secure context required]*

The **`restrictTo()`** method of the [BrowserCaptureMediaStreamTrack](https://developer.mozilla.org/en-US/docs/Web/API/BrowserCaptureMediaStreamTrack) interface restricts a self-capture stream to a specific DOM element (and its descendants).

## Syntax

```js-nolint
restrictTo(restrictionTarget)
```

### Parameters

- `restrictionTarget`
  - : A [RestrictionTarget](https://developer.mozilla.org/en-US/docs/Web/API/RestrictionTarget) instance representing the element the stream should be restricted to, or `null`/`undefined`, in which case any previously-set restriction is removed from the track.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md).

The promise will reject if:

- The track [`kind`](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/kind) is not `"video"`, or its [`readyState`](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/readyState) is not `"live"`.
- The restriction target element no longer exists.
- The track being restricted is not a track captured from the user's screen.
- `restrictionTarget` is not a [RestrictionTarget](https://developer.mozilla.org/en-US/docs/Web/API/RestrictionTarget) instance, `null`, or `undefined`.
- `restrictionTarget` was created in a tab other than the one being captured.

> [!NOTE]
> In Chromium, if a track has clones, `restrictTo()` will reject (see [Chrome issue 41482026](https://crbug.com/41482026)).

## Examples

### Basic restriction example

```js
// Options for getDisplayMedia()
const displayMediaOptions = {
  preferCurrentTab: true,
};

// Create restriction target from DOM element
const demoElem = document.querySelector("#demo");
const restrictionTarget = await RestrictionTarget.fromElement(demoElem);

// Capture video stream from user's webcam and isolate video track
const stream =
  await navigator.mediaDevices.getDisplayMedia(displayMediaOptions);
const [track] = stream.getVideoTracks();

// Restrict video track
await track.restrictTo(restrictionTarget);

// Broadcast restricted stream in <video> element
videoElem.srcObject = stream;
```

See [Using the Element Capture and Region Capture APIs](Web-API-Screen_Capture_API-Element_Region_Capture--6e96b77b4e.md) for in-context example code.

### Stopping the restriction

You can stop the restriction by making a call to `restrictTo()` on the same track, passing an argument of `null` to it:

```js
// Stop restricting
await track.restrictTo(null);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BrowserCaptureMediaStreamTrack/restrictTo)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BrowserCaptureMediaStreamTrack/restrictTo)

## See also

- [Screen Capture API](Web-API-Screen_Capture_API--a1d20ba07f.md)
- [Using the Element Capture and Region Capture APIs](Web-API-Screen_Capture_API-Element_Region_Capture--6e96b77b4e.md)
