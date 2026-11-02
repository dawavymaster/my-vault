---
title: 'MDN — CaptureController: forwardWheel() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CaptureController/forwardWheel
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 247f08ed729628ac84438bb251a21b6986deedc9cd37febb63ee9f861540f035
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 328
upstream_status:
- experimental
---

# MDN — CaptureController: forwardWheel() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Transient activation](../glossary/Glossary-Transient_activation--246fe34a03.md) · [CaptureController](Web-API-CaptureController--9b4921e5f7.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Element: wheel event](Web-API-Element-wheel_event--4e1097ed75.md) · [MediaDevices: getDisplayMedia() method](Web-API-MediaDevices-getDisplayMedia--a364fca208.md) · [MediaStream](Web-API-MediaStream--61019d13ad.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CaptureController/forwardWheel) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/capturecontroller/forwardwheel/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/capturecontroller/forwardwheel/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.CaptureController.forwardWheel`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/CaptureController/forwardWheel)*[secure context required]*

The [CaptureController](Web-API-CaptureController--9b4921e5f7.md) interface's **`forwardWheel()`** method starts forwarding [wheel](Web-API-Element-wheel_event--4e1097ed75.md) events fired on the referenced element to the viewport of an associated captured display surface.

The `forwardWheel()` method must be invoked via [transient activation](../glossary/Glossary-Transient_activation--246fe34a03.md). Specifically, the only events that can successfully invoke it are `click` and `input`. In addition, the user is asked for permission to share tabs when screen capture is first attempted; if the user grants permission, this also includes permission to scroll captured tabs. If the relevant permission is already `"granted"`, transient activation is not needed.

## Syntax

```js-nolint
forwardWheel(element)
```

### Parameters

- `element`
  - : A reference to the element whose `wheel` events you want to forward to the associated captured display surface.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md).

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown when:
    - The capturing [MediaStream](Web-API-MediaStream--61019d13ad.md) returned by the originating [MediaDevices.getDisplayMedia()](Web-API-MediaDevices-getDisplayMedia--a364fca208.md) call is no longer capturing, for example because the associated [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) objects have had [stop()](Web-API-MediaStreamTrack-stop--160999bce3.md) called on them.
    - The application is capturing itself.
    - An attempt is made to invoke `forwardWheel()` without transient activation, when permission to use it has not been granted by the user.
- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown when:
    - The page's [captured-surface-control](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/captured-surface-control) [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) does not permit the page to use the Captured Surface Control API.
    - Permission to capture the display surface is explicitly denied by the user.
- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The surface type being captured is not a browser tab.

## Examples

### Basic `forwardWheel()` usage

In our live demo, explained in [Using the Captured Surface Control API](Web-API-Screen_Capture_API-Captured_Surface_Control--183add5fbc.md), we call a function called `startForwarding()` after the capturing `getDisplayMedia()` promise fulfills:

```js
// Create controller and start capture
const controller = new CaptureController();
videoElem.srcObject = await navigator.mediaDevices.getDisplayMedia({
  controller,
});

// ...

startForwarding();
```

This function calls the `forwardWheel()` method, passing it a reference to the `<video>` element the captured stream is being displayed in:

```js
async function startForwarding() {
  try {
    await controller.forwardWheel(videoElem);
  } catch (e) {
    console.log(e);
  }
}
```

This results in the [wheel](Web-API-Element-wheel_event--4e1097ed75.md) events fired on the referenced element being forwarded to the captured display surface, allowing the capturing app to scroll it.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CaptureController/forwardWheel)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CaptureController/forwardWheel)

## See also

- [Screen Capture API](Web-API-Screen_Capture_API--a1d20ba07f.md)
- [MediaDevices.getDisplayMedia()](Web-API-MediaDevices-getDisplayMedia--a364fca208.md)
- [Using the Captured Surface Control API](Web-API-Screen_Capture_API-Captured_Surface_Control--183add5fbc.md)
