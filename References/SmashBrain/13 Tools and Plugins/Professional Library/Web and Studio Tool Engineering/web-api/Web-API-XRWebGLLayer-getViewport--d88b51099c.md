---
title: 'MDN — XRWebGLLayer: getViewport() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/getViewport
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2d5a52509fc47e31d03559befaa40bd717ceda9fc7279b7c501bb6303e2544a4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 247
upstream_status:
- experimental
---

# MDN — XRWebGLLayer: getViewport() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) · [XRFrame](Web-API-XRFrame--5189242084.md) · [XRSession](Web-API-XRSession--dbffcc4638.md) · [XRSession: requestAnimationFrame() method](Web-API-XRSession-requestAnimationFrame--b1b1d20610.md) · [XRView](Web-API-XRView--69bbf910d9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/getViewport) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrwebgllayer/getviewport/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrwebgllayer/getviewport/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.XRWebGLLayer.getViewport`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/getViewport)*[secure context required]*

The [XRWebGLLayer](Web-API-XRWebGLLayer--c38ddd4e9c.md) interface's
**`getViewport()`** method returns the
[XRViewport](Web-API-XRViewport--57e0d1904c.md) that should be used to render the specified
[XRView](Web-API-XRView--69bbf910d9.md) into the WebGL layer. For WebXR devices which use a
single framebuffer for both the left and right eyes, the returned viewport represents
the region of the framebuffer into which the scene should be rendered for the eye
represented by the view.

## Syntax

```js-nolint
getViewport(view)
```

### Parameters

- `view`
  - : An [XRView](Web-API-XRView--69bbf910d9.md) object indicating the view for which the viewport is to be
    returned.

### Return value

A [XRViewport](Web-API-XRViewport--57e0d1904c.md) object representing the viewport which will restrict
drawing to the portion of the layer corresponding to the specified `view`.

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if either the specified `view` is not in an active [XRFrame](Web-API-XRFrame--5189242084.md) or
    that `XRFrame` and the [XRWebGLLayer](Web-API-XRWebGLLayer--c38ddd4e9c.md) are not part of the same
    [WebXR session](Web-API-XRSession--dbffcc4638.md).

## Examples

This example demonstrates in part what the callback for the
[requestAnimationFrame()](Web-API-XRSession-requestAnimationFrame--b1b1d20610.md) function might
look like, using `getViewport()` to get the viewport so that drawing can be
constrained to the area set aside for the eye whose viewpoint is currently being
rendered.

This works because the set of views returned by an [XRViewerPose](Web-API-XRViewerPose--271fc75230.md) each
represent one eye's perspective on the scene. Since the framebuffer is split in half,
one half for each eye, setting the WebGL viewport to match the WebXR layer's viewport
will ensure that when rendering the scene for the current eye's pose, it is rendered
into the correct half of the framebuffer.

```js
function drawFrame(time, frame) {
  const session = frame.session;

  const pose = frame.getViewerPose(mainReferenceSpace);

  if (pose) {
    const glLayer = session.renderState.baseLayer;
    gl.bindFramebuffer(gl.FRAMEBUFFER, glLayer.framebuffer);

    gl.clearColor(0, 0, 0, 1.0);
    gl.clearDepth(1.0);
    gl.clear(gl.COLOR_BUFFER_BIT, gl.DEPTH_COLOR_BIT);

    for (const view of pose.views) {
      const viewport = glLayer.getViewport(view);
      gl.viewport(viewport.x, viewport.y, viewport.width, viewport.height);

      /* Render the scene now */
    }
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/getViewport)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/getViewport)

## See also

- [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md)
