---
title: 'MDN — XRWebGLBinding: getSubImage() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLBinding/getSubImage
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c1397aaa47e446d51d43612b405a47439b5a931d6516b96a91ef85553a4b805a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 181
upstream_status:
- experimental
---

# MDN — XRWebGLBinding: getSubImage() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [XRCompositionLayer: layout property](Web-API-XRCompositionLayer-layout--6561fa82bb.md) · [XRFrame](Web-API-XRFrame--5189242084.md) · [XRProjectionLayer](Web-API-XRProjectionLayer--2519d99a01.md) · [XRQuadLayer](Web-API-XRQuadLayer--0469aefcb3.md) · [XRSession: updateRenderState() method](Web-API-XRSession-updateRenderState--ef80f775a5.md) · [XRView](Web-API-XRView--69bbf910d9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLBinding/getSubImage) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrwebglbinding/getsubimage/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrwebglbinding/getsubimage/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.XRWebGLBinding.getSubImage`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLBinding/getSubImage)

The **`getSubImage()`** method of the [XRWebGLBinding](Web-API-XRWebGLBinding--8fe3ab6459.md) interface returns a [XRWebGLSubImage](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLSubImage) object representing the WebGL texture to render.

## Syntax

```js-nolint
getSubImage(layer, frame)
getSubImage(layer, frame, eye)
```

### Parameters

- `layer`
  - : The [XRCompositionLayer](https://developer.mozilla.org/en-US/docs/Web/API/XRCompositionLayer) to use for rendering (can be all types of `XRCompositionLayer` objects except [XRProjectionLayer](Web-API-XRProjectionLayer--2519d99a01.md), see [XRWebGLBinding.getViewSubImage()](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLBinding/getViewSubImage) for rendering projection layers).
- `frame`
  - : The [XRFrame](Web-API-XRFrame--5189242084.md) frame to use for rendering.
- `eye` *[optional]*
  - : An optional [XRView.eye](Web-API-XRView-eye--b3e24842d0.md) indicating which view's eye to use for rendering. Possible values:
    - `left`
      - : The [XRView](Web-API-XRView--69bbf910d9.md) represents the point-of-view of the viewer's left eye.
    - `right`
      - : The view represents the viewer's right eye.
    - `none`
      - : The view describes a monoscopic view, or the view otherwise doesn't represent a particular eye's point-of-view.
        Defaults to `none`.

### Return value

A [XRWebGLSubImage](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLSubImage) object.

### Exceptions

A [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) is thrown,

- if `layer` is not in the [session's `layer` array](Web-API-XRSession-updateRenderState--ef80f775a5.md).
- if `layer` is a [XRProjectionLayer](Web-API-XRProjectionLayer--2519d99a01.md).
- if the layer's [`layout`](Web-API-XRCompositionLayer-layout--6561fa82bb.md) property is `default`.
- if the layer's [`layout`](Web-API-XRCompositionLayer-layout--6561fa82bb.md) property is `stereo` and `eye` is `none`.

## Examples

### Rendering an `XRQuadLayer`

The following example renders an [XRQuadLayer](Web-API-XRQuadLayer--0469aefcb3.md).

```js
const xrGlBinding = new XRWebGLBinding(xrSession, gl);
const quadLayer = xrGlBinding.createQuadLayer({
  space: xrReferenceSpace,
  viewPixelWidth: 512,
  viewPixelHeight: 512,
});

// Position 2 meters away from the origin with a width and height of 1.5 meters
quadLayer.transform = new XRRigidTransform({ z: -2 });
quadLayer.width = 1.5;
quadLayer.height = 1.5;

const framebuffer = gl.createFramebuffer();
xrSession.updateRenderState({ layers: [quadLayer] });
xrSession.requestAnimationFrame(onXRFrame);

function onXRFrame(time, xrFrame) {
  xrSession.requestAnimationFrame(onXRFrame);

  gl.bindFramebuffer(gl.FRAMEBUFFER, framebuffer);
  let subImage = xrGlBinding.getSubImage(quadLayer, xrFrame);
  gl.framebufferTexture2D(
    gl.FRAMEBUFFER,
    gl.COLOR_ATTACHMENT0,
    subImage.colorTexture,
    0,
  );
  let viewport = subImage.viewport;
  gl.viewport(viewport.x, viewport.y, viewport.width, viewport.height);

  // Render content for the quad layer
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLBinding/getSubImage)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLBinding/getSubImage)

## See also

- [XRWebGLSubImage](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLSubImage)
