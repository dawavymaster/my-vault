---
title: 'MDN — CropTarget: fromElement() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CropTarget/fromElement_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6af95e655b17d319ea707f7b8cf5c49aa4893620952652cf28cf65983653e91d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 243
upstream_status:
- experimental
---

# MDN — CropTarget: fromElement() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [BrowserCaptureMediaStreamTrack: cropTo() method](Web-API-BrowserCaptureMediaStreamTrack-cropTo--6cfa242ada.md) · [Element](Web-API-Element--269bf6482f.md) · [Screen Capture API](Web-API-Screen_Capture_API--a1d20ba07f.md) · [Using the Element Capture and Region Capture APIs](Web-API-Screen_Capture_API-Element_Region_Capture--6e96b77b4e.md) · [Window: postMessage() method](Web-API-Window-postMessage--9e3b12bb0e.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CropTarget/fromElement_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/croptarget/fromelement_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/croptarget/fromelement_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.CropTarget.fromElement_static`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/CropTarget/fromElement_static)*[secure context required]*

The **`fromElement()`** static method of the [CropTarget](https://developer.mozilla.org/en-US/docs/Web/API/CropTarget) interface returns a `CropTarget` instance that can be used to crop a captured video track to the area in which a specified element is rendered.

Because the Region Capture API crops to an area of the current browser tab rather than capturing a specific element, any content drawn on top of the cropped area will be shown in the capture.

## Syntax

```js-nolint
CropTarget.fromElement(element)
```

### Parameters

- `element`
  - : A reference to an [Element](Web-API-Element--269bf6482f.md) that you want to use as a crop target. For an element to be used as a crop target, it must be:
    - On-screen
    - Visible, that is, not hidden via `display: none` for example.

    In addition, the element will not be captured if the track being restricted has clones (that is, created by [BrowserCaptureMediaStreamTrack.clone()](https://developer.mozilla.org/en-US/docs/Web/API/BrowserCaptureMediaStreamTrack/clone)) or is captured from a different tab to the current user's tab (passed via [Window.postMessage()](Web-API-Window-postMessage--9e3b12bb0e.md), for example).

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to a [CropTarget](https://developer.mozilla.org/en-US/docs/Web/API/CropTarget) object instance, which can then be passed to [BrowserCaptureMediaStreamTrack.CropTo()](Web-API-BrowserCaptureMediaStreamTrack-cropTo--6cfa242ada.md) to crop the video captured in the track to just the area the specified DOM element is rendered in.

`CropTarget` objects are serializable. They can be passed to another document using mechanisms such as [Window.postMessage()](Web-API-Window-postMessage--9e3b12bb0e.md).

## Examples

```js
// Options for getDisplayMedia()
const displayMediaOptions = {
  preferCurrentTab: true,
};

// Create crop target from DOM element
const demoElem = document.querySelector("#demo");
const cropTarget = await CropTarget.fromElement(demoElem);

// Capture video stream from user's webcam and isolate video track
const stream =
  await navigator.mediaDevices.getDisplayMedia(displayMediaOptions);
const [track] = stream.getVideoTracks();

// Crop video track
await track.cropTo(cropTarget);

// Broadcast cropped stream in <video> element
videoElem.srcObject = stream;
```

See [Using the Element Capture and Region Capture APIs](Web-API-Screen_Capture_API-Element_Region_Capture--6e96b77b4e.md) for in-context example code.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CropTarget/fromElement_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CropTarget/fromElement_static)

## See also

- [Screen Capture API](Web-API-Screen_Capture_API--a1d20ba07f.md)
- [Using the Element Capture and Region Capture APIs](Web-API-Screen_Capture_API-Element_Region_Capture--6e96b77b4e.md)
