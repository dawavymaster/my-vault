---
title: 'MDN — CaptureController: resetZoomLevel() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CaptureController/resetZoomLevel
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 71a4877adfd9a61cf851f3827d27b231fa0c40358ffbf65907f1770af38983fd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 212
upstream_status:
- experimental
---

# MDN — CaptureController: resetZoomLevel() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Transient activation](../glossary/Glossary-Transient_activation--246fe34a03.md) · [CaptureController](Web-API-CaptureController--9b4921e5f7.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [MediaDevices: getDisplayMedia() method](Web-API-MediaDevices-getDisplayMedia--a364fca208.md) · [Screen Capture API](Web-API-Screen_Capture_API--a1d20ba07f.md) · [Using the Captured Surface Control API](Web-API-Screen_Capture_API-Captured_Surface_Control--183add5fbc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CaptureController/resetZoomLevel) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/capturecontroller/resetzoomlevel/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/capturecontroller/resetzoomlevel/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.CaptureController.resetZoomLevel`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/CaptureController/resetZoomLevel)*[secure context required]*

The [CaptureController](Web-API-CaptureController--9b4921e5f7.md) interface's **`resetZoomLevel()`** method resets the captured display surface's zoom to its initial level, which is `100`.

The `resetZoomLevel()` method must be invoked via [transient activation](../glossary/Glossary-Transient_activation--246fe34a03.md). In addition, the user is asked for permission to share tabs when screen capture is first attempted; if the user denies permission the zoom level cannot be changed even with transient activation.

## Syntax

```js-nolint
resetZoomLevel()
```

### Parameters

None.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md).

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : An attempt is made to invoke `resetZoomLevel()` without transient activation.
- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown when:
    - The page's [captured-surface-control](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/captured-surface-control) [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) does not permit the page to use the Captured Surface Control API.
    - Permission to capture the display surface is explicitly denied by the user.

## Examples

### Basic `resetZoomLevel()` usage

The following snippet adds an event listener to a button so that when it is clicked, the `resetZoom()` function is called. This in turn calls the `resetZoomLevel()` method, resetting the captured surface's zoom level to `100`.

```js
// Create controller and start capture
const controller = new CaptureController();
videoElem.srcObject = await navigator.mediaDevices.getDisplayMedia({
  controller,
});

// ...

resetBtn.addEventListener("click", resetZoom);

async function resetZoom() {
  await controller.resetZoomLevel();
}
```

See [Using the Captured Surface Control API](Web-API-Screen_Capture_API-Captured_Surface_Control--183add5fbc.md) for a full working example.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CaptureController/resetZoomLevel)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CaptureController/resetZoomLevel)

## See also

- [Screen Capture API](Web-API-Screen_Capture_API--a1d20ba07f.md)
- [MediaDevices.getDisplayMedia()](Web-API-MediaDevices-getDisplayMedia--a364fca208.md)
- [Using the Captured Surface Control API](Web-API-Screen_Capture_API-Captured_Surface_Control--183add5fbc.md)
