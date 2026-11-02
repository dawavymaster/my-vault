---
title: MDN — WebXR application life cycle
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebXR_Device_API/Lifecycle
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0ee9da0e69279bd1505fe3ccb5487c1bd723ca1381fb25d17b1e6e2f82788301
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 501
---

# MDN — WebXR application life cycle

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Navigator: xr property](Web-API-Navigator-xr--6f28c46d14.md) · [Viewpoints and viewers: Simulating cameras in WebXR](Web-API-WebXR_Device_API-Cameras--ea9512c91b.md) · [Geometry and reference spaces in WebXR](Web-API-WebXR_Device_API-Geometry--7de202314d.md) · [Spaces and reference spaces: Spatial tracking in WebXR](Web-API-WebXR_Device_API-Spatial_tracking--66283e8004.md) · [Starting up and shutting down a WebXR session](Web-API-WebXR_Device_API-Startup_and_shutdown--0a8f669db3.md) · [Worker](Web-API-Worker--631c914a06.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebXR_Device_API/Lifecycle) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webxr_device_api/lifecycle/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webxr_device_api/lifecycle/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — WebXR Device API](https://developer.mozilla.org/en-US/docs/Web/API/WebXR_Device_API/Lifecycle)

In this guide, we'll get a birds-eye view of what's involved in creating and driving a WebXR application, without diving down to the code level in detail. This serves as preparation for the next few articles in these WebXR guides, which cover [starting up and shutting down](Web-API-WebXR_Device_API-Startup_and_shutdown--0a8f669db3.md) a WebXR session, [geometry](Web-API-WebXR_Device_API-Geometry--7de202314d.md), [simulating cameras](Web-API-WebXR_Device_API-Cameras--ea9512c91b.md), [spatial tracking](Web-API-WebXR_Device_API-Spatial_tracking--66283e8004.md), and more.

## Life cycle outline

Most applications using WebXR will follow a similar overall design pattern:

1. Check to see if the user's device and browser are both capable of presenting the XR experience you want to provide.
   1. Make sure the WebXR API is available; if [navigator.xr](Web-API-Navigator-xr--6f28c46d14.md) is undefined, you can assume the user's browser and/or device doesn't support WebXR. If it's not supported, disable any user interface used to activate XR features and abort any attempts to enter XR mode.
   2. Call [navigator.xr.isSessionSupported()](Web-API-XRSystem-isSessionSupported--8ea84d3e26.md), specifying the WebXR experience mode you want to provide: `inline`, `immersive-vr`, or `immersive-ar`, in order to determine whether or not the type of session you wish to provide is available.
   3. If the session type you want to use is available, provide the appropriate interface to the user to allow them to activate it.

2. When the user requests the activation of WebXR functionality by engaging with the user interface enabled above, request an [XRSession](Web-API-XRSession--dbffcc4638.md) using the desired mode. This is done by calling [navigator.xr.requestSession()](Web-API-XRSystem-requestSession--c25747df65.md), again specifying the string indicating the mode you want to enable: `inline`, `immersive-vr`, or `immersive-ar`.
3. If the promise returned by `requestSession()` resolves, use the new [XRSession](Web-API-XRSession--dbffcc4638.md) to manage the WebXR session for the duration of the WebXR experience. This will involve managing inputs, animations, and rendering.
   1. Call the [XRSession](Web-API-XRSession--dbffcc4638.md) method [requestAnimationFrame()](Web-API-XRSession-requestAnimationFrame--b1b1d20610.md) to schedule the first frame render for the XR device.
   2. If your scene is complex, you should consider creating a [Worker](Web-API-Worker--631c914a06.md)—or using one that you've previously created for this purpose—to perform the computations needed for each frame to be rendered. This will reduce the chance that the rendering process will noticeably stall the app.
   3. Each `requestAnimationFrame()` callback should use the information provided about the objects located in the 3D world to render the frame using WebGL.
   4. Each time the callback is invoked, it should call [requestAnimationFrame()](Web-API-XRSession-requestAnimationFrame--b1b1d20610.md) again in order to let the browser know that the callback needs to be run again when it's time to render the next frame.

4. When the time comes (such as when the user exits your app or navigates away from your site), end the XR session; otherwise, continue the loop until the user chooses to exit XR mode.
   1. To end the XR session yourself, call [XRSession.end()](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/end).
   2. Include a handler for the [XRSession](Web-API-XRSession--dbffcc4638.md) event [end](Web-API-XRSession-end_event--8e06b87252.md) event to be informed when the session is ending, regardless of whether your code, the user, or the browser initiated the termination of the session.
