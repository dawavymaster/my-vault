---
title: 'MDN — XRSession: requestAnimationFrame() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRSession/requestAnimationFrame
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c2d0399b8d7a7ebec59314c452bbaa46016c34246985db30380e2bfad94c5aae
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 379
upstream_status:
- experimental
---

# MDN — XRSession: requestAnimationFrame() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [Window](Web-API-Window--0813be973f.md) · [Window: requestAnimationFrame() method](Web-API-Window-requestAnimationFrame--4318688d87.md) · [XRFrame](Web-API-XRFrame--5189242084.md) · [XRSession](Web-API-XRSession--dbffcc4638.md) · [XRSystem: isSessionSupported() method](Web-API-XRSystem-isSessionSupported--8ea84d3e26.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/requestAnimationFrame) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrsession/requestanimationframe/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrsession/requestanimationframe/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.XRSession.requestAnimationFrame`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/requestAnimationFrame)*[secure context required]*

The [XRSession](Web-API-XRSession--dbffcc4638.md)
method **`requestAnimationFrame()`**, much like the
[Window](Web-API-Window--0813be973f.md) method of the same name, schedules a callback to be executed the
next time the browser is ready to paint the session's virtual environment to the XR
display. The specified callback is executed once before the next repaint; if
you wish for it to be executed for the following repaint, you must
call `requestAnimationFrame()` again. This can be done from within the
callback itself.

The callback takes two parameters as inputs: an [XRFrame](Web-API-XRFrame--5189242084.md) describing the
state of all tracked objects for the session, and a timestamp you can use to compute
any animation updates needed.

You can cancel a previously scheduled animation by calling
[cancelAnimationFrame()](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/cancelAnimationFrame).

> [!NOTE]
> Despite the obvious similarities between these methods and the
> global [requestAnimationFrame()](Web-API-Window-requestAnimationFrame--4318688d87.md) function
> provided by the `Window` interface, you _must not_ treat these as
> interchangeable. There is _no_ guarantee that the latter will work at all while
> an immersive XR session is underway.

## Syntax

```js-nolint
requestAnimationFrame(animationFrameCallback)
```

### Parameters

- `animationFrameCallback`
  - : A function which is called before the next repaint in order to allow you to update
    and render the XR scene based on elapsed time, animation, user input changes, and so
    forth. The callback receives as input two parameters:
    - `time`
      - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) indicating the time offset at which the
        updated viewer state was received from the WebXR device.
    - `xrFrame`
      - : An [XRFrame](Web-API-XRFrame--5189242084.md) object describing the state of the objects being
        tracked by the session. This can be used to obtain the poses of the viewer and the
        scene itself, as well as other information needed to render a frame of an AR or VR
        scene.

### Return value

An integer value which serves as a unique, non-zero ID or handle you may pass to
[cancelAnimationFrame()](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/cancelAnimationFrame) if you need to
remove the pending animation frame request.

## Examples

The following example requests `XRSession` with "inline" mode so that it can
be displayed in an HTML element (without the need for a separate AR or VR device).

> [!NOTE]
> A real application should check that the device and the User
> Agent support WebXR API at all and then that they both support the desired session
> type via [XRSystem.isSessionSupported()](Web-API-XRSystem-isSessionSupported--8ea84d3e26.md).

```js
// Obtain XR object
const XR = navigator.xr;

// Request a new XRSession
XR.requestSession("inline").then((xrSession) => {
  xrSession.requestAnimationFrame((time, xrFrame) => {
    const viewer = xrFrame.getViewerPose(xrReferenceSpace);

    gl.bindFramebuffer(xrWebGLLayer.framebuffer);
    for (const xrView of viewer.views) {
      const xrViewport = xrWebGLLayer.getViewport(xrView);
      gl.viewport(
        xrViewport.x,
        xrViewport.y,
        xrViewport.width,
        xrViewport.height,
      );

      // WebGL draw calls will now be rendered into the appropriate viewport.
    }
  });
});
```

The following example was taken directly from the spec draft. This example demonstrates
a design pattern that ensures seamless transition between non-immersive animations
created via [Window.requestAnimationFrame](Web-API-Window-requestAnimationFrame--4318688d87.md) and immersive XR animations.

```js
let xrSession = null;

function onWindowAnimationFrame(time) {
  window.requestAnimationFrame(onWindowAnimationFrame);

  // This may be called while an immersive session is running on some devices,
  // such as a desktop with a tethered headset. To prevent two loops from
  // rendering in parallel, skip drawing in this one until the session ends.
  if (!xrSession) {
    renderFrame(time, null);
  }
}

// The window animation loop can be started immediately upon the page loading.
window.requestAnimationFrame(onWindowAnimationFrame);

function onXRAnimationFrame(time, xrFrame) {
  xrSession.requestAnimationFrame(onXRAnimationFrame);
  renderFrame(time, xrFrame);
}

function renderFrame(time, xrFrame) {
  // Shared rendering logic.
}

// Assumed to be called by a user gesture event elsewhere in code.
function startXRSession() {
  navigator.xr.requestSession("immersive-vr").then((session) => {
    xrSession = session;
    xrSession.addEventListener("end", onXRSessionEnded);
    // Do necessary session setup here.
    // Begin the session's animation loop.
    xrSession.requestAnimationFrame(onXRAnimationFrame);
  });
}

function onXRSessionEnded() {
  xrSession = null;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/requestAnimationFrame)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/requestAnimationFrame)

## See also

- [Window.requestAnimationFrame()](Web-API-Window-requestAnimationFrame--4318688d87.md)
- [XRSession.cancelAnimationFrame()](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/cancelAnimationFrame)
