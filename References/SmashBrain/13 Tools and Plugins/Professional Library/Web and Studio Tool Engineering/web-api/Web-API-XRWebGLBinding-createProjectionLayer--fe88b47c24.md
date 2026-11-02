---
title: 'MDN — XRWebGLBinding: createProjectionLayer() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLBinding/createProjectionLayer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7d68a04e21013f2268a8718e24bd721ad93472d278ec0e255edce40c2d06b934
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 318
upstream_status:
- experimental
---

# MDN — XRWebGLBinding: createProjectionLayer() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EXT_sRGB extension](Web-API-EXT_sRGB--e3abd87383.md) · [OVR_multiview2 extension](Web-API-OVR_multiview2--cadc211239.md) · [WEBGL_depth_texture extension](Web-API-WEBGL_depth_texture--046c3f3611.md) · [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) · [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) · [WebGL constants](Web-API-WebGL_API-Constants--c2c44f0600.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLBinding/createProjectionLayer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrwebglbinding/createprojectionlayer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrwebglbinding/createprojectionlayer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.XRWebGLBinding.createProjectionLayer`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLBinding/createProjectionLayer)

The **`createProjectionLayer()`** method of the [XRWebGLBinding](Web-API-XRWebGLBinding--8fe3ab6459.md) interface returns an [XRProjectionLayer](Web-API-XRProjectionLayer--2519d99a01.md) object which is a layer that fills the entire view of the observer and is refreshed close to the device's native frame rate.

## Syntax

```js-nolint
createProjectionLayer(options)
```

### Parameters

- `options`
  - : An object to configure the [XRProjectionLayer](Web-API-XRProjectionLayer--2519d99a01.md).
    - `textureType` *[optional]*
      - : A string defining the type of texture the layer will have. Possible values:
        - `texture`
          - : The textures of [XRWebGLSubImage](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLSubImage) will be of type `gl.TEXTURE_2D`.
        - `texture-array`
          - : The textures of [XRWebGLSubImage](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLSubImage) will be of type `gl.TEXTURE_2D_ARRAY` (WebGL 2 contexts only).
            The default value is `texture`.
    - `colorFormat` *[optional]*
      - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) defining the data type of the color texture data. Possible values:
        - `gl.RGB`
        - `gl.RGBA`
          Additionally, for contexts with the [EXT_sRGB](Web-API-EXT_sRGB--e3abd87383.md) extension enabled:
        - `ext.SRGB_EXT`
        - `ext.SRGB_ALPHA_EXT`
          Additionally, for [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) contexts:
        - `gl.RGBA8`
        - `gl.RGB8`
        - `gl.SRGB8`
        - `gl.RGB8_ALPHA8`
          The default value is `gl.RGBA`.
    - `depthFormat` *[optional]*
      - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) defining the data type of the depth texture data or `0` indicating that the layer should not provide a depth texture. (In that case [XRProjectionLayer.ignoreDepthValues](https://developer.mozilla.org/en-US/docs/Web/API/XRProjectionLayer/ignoreDepthValues) will be `true`.)
        Possible values within [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) contexts with the [WEBGL_depth_texture](Web-API-WEBGL_depth_texture--046c3f3611.md) extension enabled, or within [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) contexts (no extension required):
        - `gl.DEPTH_COMPONENT`
        - `gl.DEPTH_STENCIL`
          Additionally, for [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) contexts:
        - `gl.DEPTH_COMPONENT24`
        - `gl.DEPTH24_STENCIL24`
          The default value is `gl.DEPTH_COMPONENT`.
    - `scaleFactor` *[optional]*
      - : A floating-point value which is used to scale the layer during compositing. A value of `1.0` represents the default pixel size for the frame buffer. (See also [XRWebGLLayer.getNativeFramebufferScaleFactor()](Web-API-XRWebGLLayer-getNativeFramebufferScaleFactor_static--a694c91206.md).) Unlike other layers, the `XRProjectionLayer` can't be created with an explicit pixel width and height, because the size is inferred by the hardware. (Projection layers fill the observer's entire view.)

### Return value

An [XRProjectionLayer](Web-API-XRProjectionLayer--2519d99a01.md) object.

## Examples

### Creating an `XRProjectionLayer` in a WebGL 2 context

The `textureType` option allows allocating a texture array instead, in which every [XRView](Web-API-XRView--69bbf910d9.md) will be rendered into a separate level of the array. This allows for some rendering optimizations, such as the use of the [OVR_multiview2](Web-API-OVR_multiview2--cadc211239.md) extension available in WebGL 2 contexts.

```js
function onXRSessionStarted(xrSession) {
  const glCanvas = document.createElement("canvas");
  const gl = glCanvas.getContext("webgl2", { xrCompatible: true });
  const xrGlBinding = new XRWebGLBinding(xrSession, gl);
  const projectionLayer = xrGlBinding.createProjectionLayer({
    textureType: "texture-array",
  });
  xrSession.updateRenderState({
    layers: [projectionLayer],
  });
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLBinding/createProjectionLayer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLBinding/createProjectionLayer)

## See also

- [XRProjectionLayer](Web-API-XRProjectionLayer--2519d99a01.md)
- [WebGL constants](Web-API-WebGL_API-Constants--c2c44f0600.md)
