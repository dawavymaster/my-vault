---
title: 'MDN — CaptureController: getSupportedZoomLevels() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CaptureController/getSupportedZoomLevels
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b9c0b5d14dc407512de2276ff6fea3c9c613928eb827b910424e183e4322a307
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 349
upstream_status:
- experimental
---

# MDN — CaptureController: getSupportedZoomLevels() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CaptureController](Web-API-CaptureController--9b4921e5f7.md) · [CaptureController: decreaseZoomLevel() method](Web-API-CaptureController-decreaseZoomLevel--f4ffc88fc0.md) · [CaptureController: increaseZoomLevel() method](Web-API-CaptureController-increaseZoomLevel--f693a7cae4.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [MediaDevices: getDisplayMedia() method](Web-API-MediaDevices-getDisplayMedia--a364fca208.md) · [MediaStream](Web-API-MediaStream--61019d13ad.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CaptureController/getSupportedZoomLevels) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/capturecontroller/getsupportedzoomlevels/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/capturecontroller/getsupportedzoomlevels/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.CaptureController.getSupportedZoomLevels`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/CaptureController/getSupportedZoomLevels)*[secure context required]*

The [CaptureController](Web-API-CaptureController--9b4921e5f7.md) interface's **`getSupportedZoomLevels()`** method returns the different zoom levels that the captured display surface supports.

## Syntax

```js-nolint
getSupportedZoomLevels()
```

### Parameters

None.

### Return value

An array of numbers representing the different zoom levels that the captured display surface supports.

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The capturing [MediaStream](Web-API-MediaStream--61019d13ad.md) returned by the originating [MediaDevices.getDisplayMedia()](Web-API-MediaDevices-getDisplayMedia--a364fca208.md) call is no longer capturing, for example because the associated [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) objects have had [stop()](Web-API-MediaStreamTrack-stop--160999bce3.md) called on them.
- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The surface type being captured is not a browser tab.

## Examples

### Basic `getSupportedZoomLevels()` usage

In our live demo, shown in [Using the Captured Surface Control API](Web-API-Screen_Capture_API-Captured_Surface_Control--183add5fbc.md), we grab the supported zoom levels of the captured display surface by running `getSupportedZoomLevels()`, storing the resulting array in a variable called `zoomLevels`:

```js
const zoomLevels = controller.getSupportedZoomLevels();
```

This is later used in a function called `updateZoomButtonState()`. The problem this solves is that, if you try to zoom out below the minimum supported zoom level, or zoom in above the maximum supported zoom level, [decreaseZoomLevel()](Web-API-CaptureController-decreaseZoomLevel--f4ffc88fc0.md)/[increaseZoomLevel()](Web-API-CaptureController-increaseZoomLevel--f693a7cae4.md) will throw an `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md).

> [!NOTE]
> It is generally a best practice to call `decreaseZoomLevel()` and `increaseZoomLevel()` from within a [`try...catch`](../web-javascript/Web-JavaScript-Reference-Statements-try-catch--146f024942.md) block because the zoom level could be changed asynchronously by an entity other than the application, which might lead to an error being thrown. For example, the user might directly interact with the captured surface to zoom in or out.

The `updateZoomButtonState()` function avoids this issue by first making sure both the "Zoom out" and "Zoom in" buttons are enabled. It then does two checks:

- If the current zoom level is equal to the minimum supported zoom level (stored in the first value of the `zoomLevels` array), we disable the "Zoom out" button so the user can't zoom out any further.
- If the current zoom level is equal to the maximum supported zoom level (stored in the last value of the `zoomLevels` array), we disable the "Zoom in" button so the user can't zoom in any further.

```js
function updateZoomButtonState() {
  decBtn.disabled = false;
  incBtn.disabled = false;
  if (controller.zoomLevel === zoomLevels[0]) {
    decBtn.disabled = true;
  } else if (controller.zoomLevel === zoomLevels[zoomLevels.length - 1]) {
    incBtn.disabled = true;
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CaptureController/getSupportedZoomLevels)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CaptureController/getSupportedZoomLevels)

## See also

- [Screen Capture API](Web-API-Screen_Capture_API--a1d20ba07f.md)
- [MediaDevices.getDisplayMedia()](Web-API-MediaDevices-getDisplayMedia--a364fca208.md)
- [Using the Captured Surface Control API](Web-API-Screen_Capture_API-Captured_Surface_Control--183add5fbc.md)
