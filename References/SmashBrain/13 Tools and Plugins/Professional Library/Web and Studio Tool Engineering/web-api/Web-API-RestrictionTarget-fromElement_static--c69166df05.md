---
title: 'MDN — RestrictionTarget: fromElement() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RestrictionTarget/fromElement_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 02aa65fbdd25e4a43ba7d71288f43a6305e14b6eae623648899eb0cece6f1c2e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 322
upstream_status:
- experimental
---

# MDN — RestrictionTarget: fromElement() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [BrowserCaptureMediaStreamTrack: restrictTo() method](Web-API-BrowserCaptureMediaStreamTrack-restrictTo--1b5d81bc08.md) · [Element](Web-API-Element--269bf6482f.md) · [Screen Capture API](Web-API-Screen_Capture_API--a1d20ba07f.md) · [Using the Element Capture and Region Capture APIs](Web-API-Screen_Capture_API-Element_Region_Capture--6e96b77b4e.md) · [Window: postMessage() method](Web-API-Window-postMessage--9e3b12bb0e.md) · [Stacking context](../web-css/Web-CSS-Guides-Positioned_layout-Stacking_context--16209137e3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RestrictionTarget/fromElement_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/restrictiontarget/fromelement_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/restrictiontarget/fromelement_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.RestrictionTarget.fromElement_static`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/RestrictionTarget/fromElement_static)*[secure context required]*

The **`fromElement()`** static method of the [RestrictionTarget](https://developer.mozilla.org/en-US/docs/Web/API/RestrictionTarget) interface returns a [RestrictionTarget](https://developer.mozilla.org/en-US/docs/Web/API/RestrictionTarget) instance that can be used to restrict a captured video track to a specified DOM element (plus its descendants).

## Syntax

```js-nolint
RestrictionTarget.fromElement(element)
```

### Parameters

- `element`
  - : A reference to an [Element](Web-API-Element--269bf6482f.md) that you want to use as a restriction target. For an element to be used as a restriction target, it must:
    - Form a [stacking context](../web-css/Web-CSS-Guides-Positioned_layout-Stacking_context--16209137e3.md).
    - Be flattened in 3D space (for example, it is not subjected to any 3D [transforms](../web-css/Web-CSS-Guides-Transforms--03ddaefe3c.md)).
    - Be rendered (for example, not be off-screen or hidden via `display: none`).
    - Contain only one box fragment (for example, not be broken across multiple lines).

    If it does not meet the above criteria, it is considered to be **not eligible for restriction**.

    In addition, the element will not be captured if the track being restricted has clones (that is, created by [BrowserCaptureMediaStreamTrack.clone()](https://developer.mozilla.org/en-US/docs/Web/API/BrowserCaptureMediaStreamTrack/clone)) or is captured from a different tab to the current user's tab (passed via [Window.postMessage()](Web-API-Window-postMessage--9e3b12bb0e.md), for example).

> [!NOTE]
> When the element is captured, any alpha-channel value set on it is not included. If the restriction target element is semi-transparent, it will end up completely opaque in the capture and therefore end up looking different.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to a [RestrictionTarget](https://developer.mozilla.org/en-US/docs/Web/API/RestrictionTarget) object instance, which can then be passed to [BrowserCaptureMediaStreamTrack.restrictTo()](Web-API-BrowserCaptureMediaStreamTrack-restrictTo--1b5d81bc08.md) to restrict the video captured in the track to just the particular DOM element the `RestrictionTarget` was created with.

`RestrictionTarget` objects are serializable. They can be passed to another document using mechanisms such as [Window.postMessage()](Web-API-Window-postMessage--9e3b12bb0e.md).

The promise will reject if the restriction target element is not eligible for restriction.

## Examples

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

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RestrictionTarget/fromElement_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RestrictionTarget/fromElement_static)

## See also

- [Screen Capture API](Web-API-Screen_Capture_API--a1d20ba07f.md)
- [Using the Element Capture and Region Capture APIs](Web-API-Screen_Capture_API-Element_Region_Capture--6e96b77b4e.md)
