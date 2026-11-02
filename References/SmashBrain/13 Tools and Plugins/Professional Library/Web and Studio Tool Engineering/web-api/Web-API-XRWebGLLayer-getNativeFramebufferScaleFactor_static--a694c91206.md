---
title: 'MDN — XRWebGLLayer: getNativeFramebufferScaleFactor() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/getNativeFramebufferScaleFactor_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: aabf7849df42cb13e8d47a317ccfc467279c4f7ab3a91b4f877f15825a9d546e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 884
upstream_status:
- experimental
---

# MDN — XRWebGLLayer: getNativeFramebufferScaleFactor() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) · [WebGLRenderingContext: makeXRCompatible() method](Web-API-WebGLRenderingContext-makeXRCompatible--1da99b7ca4.md) · [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) · [WebXR performance guide](Web-API-WebXR_Device_API-Performance--836e7a8dc0.md) · [XRRenderState](Web-API-XRRenderState--dd3c01e396.md) · [XRSession](Web-API-XRSession--dbffcc4638.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/getNativeFramebufferScaleFactor_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrwebgllayer/getnativeframebufferscalefactor_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrwebgllayer/getnativeframebufferscalefactor_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.XRWebGLLayer.getNativeFramebufferScaleFactor_static`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/getNativeFramebufferScaleFactor_static)*[secure context required]*

The static method
**`XRWebGLLayer.getNativeFramebufferScaleFactor()`** returns a
floating-point scaling factor by which one can multiply the specified
[XRSession](Web-API-XRSession--dbffcc4638.md)'s resolution to get the native resolution of the WebXR
device's frame buffer.

This information can be used when creating a new `XRWebGLLayer` to configure
the `framebufferScaleFactor` in the `layerInit` configuration object
specified when calling the `XRWebGLLayer()` constructor. See the
[Usage notes](#usage_notes) and [Examples](#examples) for details.

If the scaling factor is 1.0, then the frame buffer pixels and the native display
pixels are the same size. If the scaling factor is greater than zero, then the frame
buffer is smaller than the display's native dimensions, resulting in the output being
up-scaled for display to the screen after rendering into the frame buffer. If the
scaling factor is less than zero, the frame buffer is _larger_ than the native
resolution of the display, resulting in the frame buffer's contents being scaled down
for display to the XR device. This can happen for display environments which use
superscaling or anti-aliasing techniques to improve perceived image quality.

## Syntax

```js-nolint
XRWebGLLayer.getNativeFramebufferScaleFactor(session)
```

### Parameters

- `session`
  - : The [XRSession](Web-API-XRSession--dbffcc4638.md) for which to return the native framebuffer scaling
    factor.

### Return value

A floating-point value which, when multiplied by the [XRSession](Web-API-XRSession--dbffcc4638.md)'s
recommended framebuffer dimensions, results in the XR device's native frame buffer
resolution. If the session has ended, this function returns 0.0.

## Usage notes

The scaling factor returned by this function will be 1.0 if the native resolution of
the XR device and the resolution of the XR device match. In any case, multiplying the
recommended resolution as identified by the `XRSession` by this value will
result in the actual native resolution of the XR hardware.

The recommended WebGL frame buffer resolution is the best possible estimate of the
resolution necessary to contain all of the [XRView](Web-API-XRView--69bbf910d9.md)s needed by the device
while at the same time providing typical applications an acceptable balance of image
quality and performance.

For example, consider a device which uses a 2560x1440 pixel frame buffer (which is used
to render two views, for the left and right eyes, side by side each at a resolution of
1280x1440 pixels). Consider a frame buffer which at full size looks like this:

[Source image: Diagram showing how a framebuffer is divided between two eyes' viewpoints](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/getNativeFramebufferScaleFactor_static/twoviewsoneframebuffer.svg)

If, on this device, it's determined that due to GPU limitations the browser needs to
reduce image quality in order to improve performance to an acceptable level, it might
choose to halve the resolution. In this case, the value returned by
`XRWebGLLayer.getNativeFramebufferScaleFactor()` will be 2.0. This method of
dividing the frame buffer between views is shown in the following diagram.

[Source image: Diagram showing frame buffer as scaled to half resolution](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/getNativeFramebufferScaleFactor_static/twoviewsoneframe-scaledby2.svg)

Now the width and height of the frame buffer are 50% what they were before, resulting
in a total frame buffer size of 1280 by 720 pixels, with each eye's half of the buffer
being 640x720 pixels. Now we can see the coordinates of each of the viewports
representing these two views:

[Source image: Framebuffer and viewports with coordinates](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/getNativeFramebufferScaleFactor_static/twoviewsviewportcoords-scaledby2.svg)

Since each eye gets half of the frame buffer, the result is that the left eye gets a
640x720 portion of the buffer with the viewport's `x` and `y` at
0, the width at 640, and the height set to 720. The right eye gets the other half of the
frame buffer, with its viewport's `x` set at 639.

While [rendering a frame for this scene](Web-API-XRWebGLLayer--c38ddd4e9c.md), we get the viewport for the view and apply it to WebGL, then
render the scene. This ensures that the scene we render will not only match the
viewpoint we need to express (which is defined by the position and orientation data in
the pose), but that the rendered output will be constrained within the correct portion
of the frame buffer for the eye we're drawing, regardless of any scaling that is being
performed.

## Examples

In this example, we request a frame buffer at the device's native resolution,
regardless of any performance concerns:

```js
function requestNativeScaleWebGLLayer(gl, xrSession) {
  return gl.makeXRCompatible().then(() => {
    let scaleFactor = XRWebGLLayer.getNativeFramebufferScaleFactor(xrSession);
    let glLayer = new XRWebGLLayer(xrSession, gl, {
      framebufferScaleFactor: scaleFactor,
    });
    xrSession.updateRenderState({ baseLayer: glLayer });
  });
}
```

This starts by calling the [WebGL rendering context](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) function
[makeXRCompatible()](Web-API-WebGLRenderingContext-makeXRCompatible--1da99b7ca4.md). When the returned [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) resolves, we proceed by
calling `XRWebGLLayer`'s `getNativeFramebufferScaleFactor()`
static function to get the scale factor needed to reach the native resolution, and we
then pass that into the [WebGLLayer()](Web-API-XRWebGLLayer-XRWebGLLayer--4fd8eea1db.md)
constructor as the value of the `framebufferScaleFactor`
property in its `layerInit` configuration object.

That gets us a new [XRWebGLLayer](Web-API-XRWebGLLayer--c38ddd4e9c.md) object representing a rendering surface
we can use for the [XRSession](Web-API-XRSession--dbffcc4638.md); we set it as the rendering surface for
`xrSession` by calling its
[updateRenderState()](Web-API-XRSession-updateRenderState--ef80f775a5.md) method, passing the new `glLayer` in using the
[XRRenderState](Web-API-XRRenderState--dd3c01e396.md) dictionary's [XRRenderState.baseLayer](https://developer.mozilla.org/en-US/docs/Web/API/XRRenderState/baseLayer)
property. The result is a rendering context that looks like the diagram below:

[Source image: Framebuffer and viewports with coordinates](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/getNativeFramebufferScaleFactor_static/twoviewsviewportcoords.svg)

Each time the [XRViewerPose](Web-API-XRViewerPose--271fc75230.md)'s [views](Web-API-XRViewerPose-views--53b9958a27.md)
are iterated over for rendering, the rendering loop obtains an [XRView](Web-API-XRView--69bbf910d9.md) for
the left eye which has its top-left corner at (0, 0) with its width and height being
1280x1440 pixels. The right eye it obtains has its top-left corner at 1280, 0 with the
same width and height: 1280x1440.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/getNativeFramebufferScaleFactor_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/getNativeFramebufferScaleFactor_static)

## See also

- [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md)
- [WebXR performance guide](Web-API-WebXR_Device_API-Performance--836e7a8dc0.md)
