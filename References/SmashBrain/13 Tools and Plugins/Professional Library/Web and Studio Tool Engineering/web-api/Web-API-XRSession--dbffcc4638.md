---
title: MDN — XRSession
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRSession
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a0d17a0dac5318cc325f982c6155d1e8250c1afe011f22db6f4bd1e9bed11c4d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1071
upstream_status:
- experimental
---

# MDN — XRSession

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) · [Inputs and input sources](Web-API-WebXR_Device_API-Inputs--bc77d6deed.md) · [Window: requestAnimationFrame() method](Web-API-Window-requestAnimationFrame--4318688d87.md) · [XRBoundedReferenceSpace](Web-API-XRBoundedReferenceSpace--cc88c5c419.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRSession) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrsession/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrsession/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.XRSession`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRSession)

The **`XRSession`** interface of the [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) represents an ongoing session between a web application and a user's XR device (such as a VR headset), providing methods and properties used to interact with and control the session. To open a WebXR session, use the [XRSystem](Web-API-XRSystem--a9c08ad487.md) interface's [requestSession()](Web-API-XRSystem-requestSession--c25747df65.md) method.

With `XRSession` methods, you can poll the viewer's position and orientation (the [XRViewerPose](Web-API-XRViewerPose--271fc75230.md)), gather information about the user's environment, and present imagery to the user. `XRSession` supports both inline and immersive virtual and augmented reality modes.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSession)

## Instance properties

_In addition to the properties listed below, `XRSession` inherits properties from its parent interface, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [depthDataFormat](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/depthDataFormat) *[experimental]* *[read-only]*
  - : Returns the depth-sensing data format with which the session was configured.
- [depthUsage](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/depthUsage) *[experimental]* *[read-only]*
  - : Returns the depth-sensing usage with which the session was configured.
- [domOverlayState](Web-API-XRSession-domOverlayState--c704bc3abe.md) *[experimental]* *[read-only]*
  - : Provides information about the DOM overlay, if the feature is enabled.
- [enabledFeatures](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/enabledFeatures) *[experimental]* *[read-only]*
  - : Returns an array of granted [session features](Web-API-XRSystem-requestSession--c25747df65.md).
- [environmentBlendMode](Web-API-XRSession-environmentBlendMode--a293ce4610.md) *[experimental]* *[read-only]*
  - : Returns this session's blend mode which denotes how much of the real-world environment is visible through the XR device and how the device will blend the device imagery with it.
- [inputSources](Web-API-XRSession-inputSources--0c2ca91748.md) *[experimental]* *[read-only]*
  - : Returns a list of this session's [XRInputSource](Web-API-XRInputSource--1995d92932.md)s, each representing an input device used to control the camera and/or scene.
- [interactionMode](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/interactionMode) *[experimental]* *[read-only]*
  - : Returns this session's interaction mode, which describes the best space (according to the user agent) for the application to draw interactive UI for the current session.
- [preferredReflectionFormat](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/preferredReflectionFormat) *[experimental]* *[read-only]*
  - : Returns this session's preferred reflection format used for lighting estimation texture data.
- [renderState](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/renderState) *[experimental]* *[read-only]*
  - : An [XRRenderState](Web-API-XRRenderState--dd3c01e396.md) object which contains options affecting how the imagery is rendered. This includes things such as the near and far clipping planes (distances defining how close and how far away objects can be and still get rendered), as well as field of view information.
- [visibilityState](Web-API-XRSession-visibilityState--675a269951.md) *[experimental]* *[read-only]*
  - : A string indicating whether or not the session's imagery is visible to the user, and if so, if it's being visible but not currently the target for user events.

## Instance methods

_`XRSession` provides the following methods in addition to those inherited from its parent interface, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [cancelAnimationFrame()](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/cancelAnimationFrame) *[experimental]*
  - : Removes a callback from the animation frame painting callback from `XRSession`'s set of animation frame rendering callbacks, given the identifying handle returned by a previous call to [requestAnimationFrame()](Web-API-XRSession-requestAnimationFrame--b1b1d20610.md).
- [end()](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/end) *[experimental]*
  - : Ends the WebXR session. Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which resolves when the session has been shut down.
- [requestAnimationFrame()](Web-API-XRSession-requestAnimationFrame--b1b1d20610.md) *[experimental]*
  - : Schedules the specified method to be called the next time the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) is working on rendering an animation frame for the WebXR device. Returns an integer value which can be used to identify the request for the purposes of canceling the callback using `cancelAnimationFrame()`. This method is comparable to the [Window.requestAnimationFrame()](Web-API-Window-requestAnimationFrame--4318688d87.md) method.
- [requestHitTestSource()](Web-API-XRSession-requestHitTestSource--13c860aae1.md) *[experimental]*
  - : Requests an [XRHitTestSource](https://developer.mozilla.org/en-US/docs/Web/API/XRHitTestSource) object that handles hit test subscription.
- [requestHitTestSourceForTransientInput()](Web-API-XRSession-requestHitTestSourceForTransientInput--2fdcab1bdd.md) *[experimental]*
  - : Requests an [XRTransientInputHitTestSource](https://developer.mozilla.org/en-US/docs/Web/API/XRTransientInputHitTestSource) object that handles hit test subscription for a transient input source.
- [requestLightProbe()](Web-API-XRSession-requestLightProbe--dec5ed62bc.md) *[experimental]*
  - : Requests an [XRLightProbe](Web-API-XRLightProbe--8ac77d5c05.md) that estimates lighting information at a given point in the user's environment.
- [requestReferenceSpace()](Web-API-XRSession-requestReferenceSpace--01c48146dd.md) *[experimental]*
  - : Requests that a new [XRReferenceSpace](Web-API-XRReferenceSpace--b08a6e7174.md) of the specified type be created. Returns a promise which resolves with the `XRReferenceSpace` or [XRBoundedReferenceSpace](Web-API-XRBoundedReferenceSpace--cc88c5c419.md) which was requested, or throws a `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md) if the requested space type isn't supported by the device.
- [updateRenderState()](Web-API-XRSession-updateRenderState--ef80f775a5.md) *[experimental]*
  - : Updates the properties of the session's render state.

## Events

_The following events are delivered to `XRSession` objects._

- [end](Web-API-XRSession-end_event--8e06b87252.md) *[experimental]*
  - : Sent to the `XRSession` object after the WebXR session has ended and all hardware-related functions have completed. The event is represented by an object of type [XRSessionEvent](Web-API-XRSessionEvent--818ce6ddaf.md). Also available through the `onend` event handler property.
- [inputsourceschange](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/inputsourceschange_event) *[experimental]*
  - : An event of type [XRInputSourcesChangeEvent](Web-API-XRInputSourcesChangeEvent--d00925aa7f.md) sent to the `XRSession` when the list of active XR input sources has changed. Also available through the `oninputsourceschange` event handler property.
- [select](Web-API-XRSession-select_event--601893eda2.md) *[experimental]*
  - : An event of type [XRInputSourceEvent](Web-API-XRInputSourceEvent--48b5c95f76.md) which is sent to the session when one of the session's input sources has successfully completed a [primary action](Web-API-WebXR_Device_API-Inputs--bc77d6deed.md). This generally corresponds to the user pressing a trigger, touchpad, or button, speaks a command, or performs a recognizable gesture. The `select` event is sent after the `selectstart` event is sent and immediately before the `selectend` event is sent. If `select` is _not_ sent, then the select action was aborted before being completed. Also available through the `onselect` event handler property.
- [selectend](Web-API-XRSession-selectend_event--c77c22d051.md) *[experimental]*
  - : An event of type [XRInputSourceEvent](Web-API-XRInputSourceEvent--48b5c95f76.md) which gets sent to the session object when one of its input devices finishes its primary action or gets disconnected while in the process of handling a primary action. For example: for button or trigger actions, this means the button has been released; for spoken commands, it means the user has finished speaking. This is the last of the three `select*` events to be sent. Also available through the `onselectend` event handler property.
- [selectstart](Web-API-XRSession-selectstart_event--ea90295e16.md) *[experimental]*
  - : An event of type [XRInputSourceEvent](Web-API-XRInputSourceEvent--48b5c95f76.md) which is sent to the session object when one of its input devices is first engaged by the user in such a way as to cause the primary action to begin. This is the first of the `session*` event to be sent. Also available through the `onselectstart` event handler property.
- [squeeze](Web-API-XRSession-squeeze_event--6e47bd4b58.md) *[experimental]*
  - : An [XRInputSourceEvent](Web-API-XRInputSourceEvent--48b5c95f76.md) sent to indicate that a [primary squeeze action](Web-API-WebXR_Device_API-Inputs--bc77d6deed.md) has successfully completed. This indicates that the device being squeezed has been released, and may represent dropping a grabbed object, for example. It is sent immediately before the `squeezeend` event is sent to indicate that the squeeze action is over. Also available through the `onsqueeze` event handler property.
- [squeezeend](Web-API-XRSession-squeezeend_event--aea79dbfbf.md) *[experimental]*
  - : An [XRInputSourceEvent](Web-API-XRInputSourceEvent--48b5c95f76.md) sent to the `XRSession` when the [primary squeeze action](Web-API-WebXR_Device_API-Inputs--bc77d6deed.md) ends, whether or not the action was successful. Also available using the `onsqueezeend` event handler property.
- [squeezestart](Web-API-XRSession-squeezestart_event--d699f5ae5a.md) *[experimental]*
  - : An event of type [XRInputSourceEvent](Web-API-XRInputSourceEvent--48b5c95f76.md) which is sent to the `XRSession` when the user initially squeezes a squeezable controller. This may be, for example, a trigger which is used to represent grabbing objects, or might represent actual squeezing when wearing a haptic glove. Also available through the `onsqueezestart` event handler property.
- [visibilitychange](Web-API-XRSession-visibilitychange_event--8f84b0c187.md) *[experimental]*
  - : An [XRSessionEvent](Web-API-XRSessionEvent--818ce6ddaf.md) which is sent to the session when its visibility state as indicated by the [visibilityState](Web-API-XRSession-visibilityState--675a269951.md) changes. Also available through the `onvisibilitychange` event handler property.
- [visibilitymaskchange](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/visibilitymaskchange_event) *[experimental]*
  - : An [XRVisibilityMaskChangeEvent](Web-API-XRVisibilityMaskChangeEvent--750a32cb68.md) which is sent to the session when the portion of the [XRView](Web-API-XRView--69bbf910d9.md) visible to the user changes, enabling performance improvements by allowing the browser to draw only the visible part of the updated view. Also available through the `onvisibilitymaskchange` event handler property.

## Example

This example establishes a new `XRSession` in `inline` mode so that it can be displayed within an HTML element, avoiding the need for a dedicated AR or VR viewing device such as a headset.

```js
const XR = navigator.xr;

if (XR) {
  XR.requestSession("inline").then((xrSession) => {
    xrSession.requestReferenceSpace("local").then((xrReferenceSpace) => {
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
        }
      });
    });
  });
} else {
  /* WebXR is not available */
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSession)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSession)

## See also

- [:xr-overlay](../web-css/Web-CSS-Reference-Selectors--xr-overlay--f7384f314c.md) pseudo-class
