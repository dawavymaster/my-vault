---
title: MDN — XRViewport
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRViewport
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1d0eeff1f6c6a8fcb1b748cd205c17bf800d5c53fedde2a4402a0d720fc5233e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 211
---

# MDN — XRViewport

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGLRenderingContext: viewport() method](Web-API-WebGLRenderingContext-viewport--e13ceca3d2.md) · [XRSession: requestAnimationFrame() method](Web-API-XRSession-requestAnimationFrame--b1b1d20610.md) · [XRWebGLLayer](Web-API-XRWebGLLayer--c38ddd4e9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRViewport) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrviewport/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrviewport/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.XRViewport`

## Reference text

*[secure context required]*

The WebXR Device API's **`XRViewport`** interface provides properties used to describe the size and position of the current viewport within the [XRWebGLLayer](Web-API-XRWebGLLayer--c38ddd4e9c.md) being used to render the 3D scene.

## Instance properties

- [height](https://developer.mozilla.org/en-US/docs/Web/API/XRViewport/height) *[read-only]*
  - : The height, in pixels, of the viewport.
- [width](https://developer.mozilla.org/en-US/docs/Web/API/XRViewport/width) *[read-only]*
  - : The width, in pixels, of the viewport.
- [x](https://developer.mozilla.org/en-US/docs/Web/API/XRViewport/x) *[read-only]*
  - : The offset from the origin of the destination graphics surface (typically a [XRWebGLLayer](Web-API-XRWebGLLayer--c38ddd4e9c.md)) to the left edge of the viewport, in pixels.
- [y](https://developer.mozilla.org/en-US/docs/Web/API/XRViewport/y) *[read-only]*
  - : The offset from the origin of the viewport to the bottom edge of the viewport; WebGL's coordinate system places (0, 0) at the bottom left corner of the surface.

## Usage notes

Currently, the only type of surface available is the [XRWebGLLayer](Web-API-XRWebGLLayer--c38ddd4e9c.md). The precise orientation of the coordinate system may vary with other surface types, but in WebGL, the origin (0, 0) is located at the bottom-left corner of the surface. Thus the values specified in an `XRViewport` define a rectangle whose bottom-left corner is at (`x`, `y`) and which extends `width` pixels toward the left and `height` pixels upward.

These values may be passed directly into the [WebGLRenderingContext.viewport()](Web-API-WebGLRenderingContext-viewport--e13ceca3d2.md) method:

```js
const xrViewport = xrWebGLLayer.getViewport(xrView);
gl.viewport(xrViewport.x, xrViewport.y, xrViewport.width, xrViewport.height);
```

## Example

This example sets up an animation frame callback using [requestAnimationFrame()](Web-API-XRSession-requestAnimationFrame--b1b1d20610.md). After initial setup, it iterates over each of the views within the viewer's pose, configuring the viewport as dictated by the [XRWebGLLayer](Web-API-XRWebGLLayer--c38ddd4e9c.md).

```js
xrSession.requestAnimationFrame((time, xrFrame) => {
  const viewerPose = xrFrame.getViewerPose(xrReferenceSpace);

  gl.bindFramebuffer(xrWebGLLayer.framebuffer);

  for (const xrView of viewerPose.views) {
    const xrViewport = xrWebGLLayer.getViewport(xrView);
    gl.viewport(
      xrViewport.x,
      xrViewport.y,
      xrViewport.width,
      xrViewport.height,
    );

    // Now we can use WebGL to draw into a viewport matching
    // the viewer's needs
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRViewport)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRViewport)
