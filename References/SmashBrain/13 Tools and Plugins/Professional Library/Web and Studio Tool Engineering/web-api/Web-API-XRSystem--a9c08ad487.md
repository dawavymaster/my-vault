---
title: MDN — XRSystem
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRSystem
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 38889e7b6a53fdf37e4d4e94c1459568345baf4294171e89f57b871703bcf8a1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 398
upstream_status:
- experimental
---

# MDN — XRSystem

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [Navigator: xr property](Web-API-Navigator-xr--6f28c46d14.md) · [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) · [XRSession](Web-API-XRSession--dbffcc4638.md) · [XRSession: end event](Web-API-XRSession-end_event--8e06b87252.md) · [XRSystem: devicechange event](Web-API-XRSystem-devicechange_event--7ecae72cd9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRSystem) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrsystem/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrsystem/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.XRSystem`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRSystem)

The [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) interface **`XRSystem`** provides methods which let you get access to an [XRSession](Web-API-XRSession--dbffcc4638.md) object representing a WebXR session. With that `XRSession` in hand, you can use it to interact with the Augmented Reality (AR) or Virtual Reality (VR) device.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSystem)

## Instance properties

_While `XRSystem` directly offers no properties, it does inherit properties from its parent interface, [EventTarget](Web-API-EventTarget--2559768534.md)._

## Instance methods

_In addition to inheriting methods from its parent interface, [EventTarget](Web-API-EventTarget--2559768534.md), the `XRSystem` interface includes the following methods:_

- [isSessionSupported()](Web-API-XRSystem-isSessionSupported--8ea84d3e26.md) *[experimental]*
  - : Returns a promise which resolves to `true` if the browser supports the given session mode.
    Resolves to `false` if the specified mode isn't supported.
- [requestSession()](Web-API-XRSystem-requestSession--c25747df65.md) *[experimental]*
  - : Returns a promise that resolves to a new [XRSession](Web-API-XRSession--dbffcc4638.md) with the specified session mode.

## Events

- [devicechange](Web-API-XRSystem-devicechange_event--7ecae72cd9.md) *[experimental]*
  - : Sent when the set of available XR devices has changed.
    Also available using the `ondevicechange` event handler.

## Usage notes

This interface was previously known as `XR` in earlier versions of the specification; if you see references to `XR` in code or documentation, replace that with `XRSystem`.

## Examples

The following example shows how to use both [isSessionSupported()](Web-API-XRSystem-isSessionSupported--8ea84d3e26.md) and [requestSession()](Web-API-XRSystem-requestSession--c25747df65.md).

```js
if (navigator.xr) {
  immersiveButton.addEventListener("click", onButtonClicked);
  navigator.xr.isSessionSupported("immersive-vr").then((isSupported) => {
    immersiveButton.disabled = !isSupported;
  });
}

function onButtonClicked() {
  if (!xrSession) {
    navigator.xr.requestSession("immersive-vr").then((session) => {
      // onSessionStarted() not shown for reasons of brevity and clarity.
      onSessionStarted(session);
    });
  } else {
    // Shut down the already running XRSession
    xrSession.end().then(() => {
      // Since there are cases where the end event is not sent, call the handler here as well.
      onSessionEnded();
    });
  }
}
```

This code starts by checking to see if WebXR is available by looking for the [navigator.xr](Web-API-Navigator-xr--6f28c46d14.md) property. If it's found, we know WebXR is present, so we proceed by establishing a handler for the button which the user can click to toggle immersive VR mode on and off.

However, we don't yet know if the desired immersive mode is available. To determine this, we call `isSessionSupported()`, passing it the desired session option before enabling the button, `immersiveButton`, which the user can then use to switch to immersive mode only if immersive VR mode is available. If immersive VR isn't available, the button is disabled to prevent its use.

The `onButtonClicked()` function checks to see if there's already a session running. If there isn't, we use `requestSession()` to start one and, once the returned promise resolves, we call a function `onSessionStarted()` to set up our session for rendering and so forth.

If, on the other hand, there is already an ongoing XR session, we instead call [end()](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/end) to end the current session. When the current session ends, the [end](Web-API-XRSession-end_event--8e06b87252.md) event is sent, so set `xrSession` to `null` in its handler to record the fact that we no longer have an ongoing session. That way, if the user clicks the button again, a new session will start.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSystem)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSystem)
