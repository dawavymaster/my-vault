---
title: 'MDN — XRWebGLBinding: createCubeLayer() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLBinding/createCubeLayer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0fbce890498f85b398aaa575c11ad94f8bc1553c11e664f0e9f08d26dfe410a5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 423
upstream_status:
- experimental
---

# MDN — XRWebGLBinding: createCubeLayer() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMPointReadOnly](Web-API-DOMPointReadOnly--180b993b4a.md) · [EXT_sRGB extension](Web-API-EXT_sRGB--e3abd87383.md) · [WEBGL_compressed_texture_astc extension](Web-API-WEBGL_compressed_texture_astc--08c421e864.md) · [WEBGL_compressed_texture_etc extension](Web-API-WEBGL_compressed_texture_etc--ce7768367d.md) · [WEBGL_depth_texture extension](Web-API-WEBGL_depth_texture--046c3f3611.md) · [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLBinding/createCubeLayer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrwebglbinding/createcubelayer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrwebglbinding/createcubelayer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.XRWebGLBinding.createCubeLayer`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLBinding/createCubeLayer)

The **`createCubeLayer()`** method of the [XRWebGLBinding](Web-API-XRWebGLBinding--8fe3ab6459.md) interface returns an [XRCubeLayer](Web-API-XRCubeLayer--e95a82b55f.md) object, which is a layer that renders directly from a [cubemap](https://en.wikipedia.org/wiki/Cube_mapping), and projects it onto the inside faces of a cube.

## Syntax

```js-nolint
createCubeLayer(init)
```

### Parameters

- `init`
  - : An object to configure the [XRCubeLayer](Web-API-XRCubeLayer--e95a82b55f.md). It must have the `space`, `viewPixelHeight`, and `viewPixelWidth` properties. `init` has the following properties:
    - `colorFormat` *[optional]*
      - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) defining the data type of the color texture data. Possible values:
        - `gl.RGB`
        - `gl.RGBA` (Default)
          Additionally, for contexts with the [EXT_sRGB](Web-API-EXT_sRGB--e3abd87383.md) extension enabled:
        - `ext.SRGB_EXT`
        - `ext.SRGB_ALPHA_EXT`
          Additionally, for [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) contexts:
        - `gl.RGBA8`
        - `gl.RGB8`
        - `gl.SRGB8`
        - `gl.RGB8_ALPHA8`
          Additionally, for contexts with the [WEBGL_compressed_texture_etc](Web-API-WEBGL_compressed_texture_etc--ce7768367d.md) extension enabled:
        - `ext.COMPRESSED_RGB8_ETC2`
        - `ext.COMPRESSED_RGB8_PUNCHTHROUGH_ALPHA1_ETC2`
        - `ext.COMPRESSED_RGBA8_ETC2_EAC`
        - `ext.COMPRESSED_SRGB8_ETC2`
        - `ext.COMPRESSED_SRGB8_PUNCHTHROUGH_ALPHA1_ETC2`
        - `ext.COMPRESSED_SRGB8_ALPHA8_ETC2_EAC`
          Additionally, for contexts with the [WEBGL_compressed_texture_astc](Web-API-WEBGL_compressed_texture_astc--08c421e864.md) extension enabled:
        - All of the [formats](Web-API-WEBGL_compressed_texture_astc--08c421e864.md) the extension supports.
    - `depthFormat` *[optional]*
      - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) defining the data type of the depth texture data or `0` indicating that the layer should not provide a depth texture. (In that case [XRProjectionLayer.ignoreDepthValues](https://developer.mozilla.org/en-US/docs/Web/API/XRProjectionLayer/ignoreDepthValues) will be `true`.)
        Possible values for [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) contexts with the [WEBGL_depth_texture](Web-API-WEBGL_depth_texture--046c3f3611.md) extension enabled, or for [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) contexts (no extension required):
        - `gl.DEPTH_COMPONENT` (Default)
        - `gl.DEPTH_STENCIL`
          Additionally, for [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) contexts:
        - `gl.DEPTH_COMPONENT24`
        - `gl.DEPTH24_STENCIL24`
    - `isStatic` *[optional]*
      - : A boolean that, if true, indicates you can only draw to this layer when [needsRedraw](Web-API-XRCompositionLayer-needsRedraw--3f73aa4f41.md) is `true`. The default value is `false`.
    - `layout`
      - : A string indicating the layout of the layer. Possible values:
        - `default`: The layer accommodates all views of the session.
        - `mono`: A single [XRSubImage](https://developer.mozilla.org/en-US/docs/Web/API/XRSubImage) is allocated and presented to both eyes.
        - `stereo`: The user agent decides how it allocates the [XRSubImage](https://developer.mozilla.org/en-US/docs/Web/API/XRSubImage) (one or two) and the layout (top/bottom or left/right).
        - `stereo-left-right`: A single [XRSubImage](https://developer.mozilla.org/en-US/docs/Web/API/XRSubImage) is allocated. The left eye gets the left area of the texture, the right eye the right.
        - `stereo-top-bottom`: A single [XRSubImage](https://developer.mozilla.org/en-US/docs/Web/API/XRSubImage) is allocated. The left eye gets the top area of the texture, the right eye the bottom.
          The default value is `mono`.
    - `mipLevels` *[optional]*
      - : A number specifying the desired number of mip levels. The default value is `1`.
    - `orientation` *[optional]*
      - : A [DOMPointReadOnly](Web-API-DOMPointReadOnly--180b993b4a.md) specifying the orientation relative to the `space` property.
    - `space` **Required**
      - : An [XRSpace](Web-API-XRSpace--ea67420025.md) object defining the layer's spatial relationship with the user's physical environment.
    - `viewPixelHeight` **Required**
      - : A number specifying the pixel height of the layer view.
    - `viewPixelWidth` **Required**
      - : A number specifying the pixel width of the layer view.

### Return value

An [XRCubeLayer](Web-API-XRCubeLayer--e95a82b55f.md) object.

## Examples

### Creating an XRCubeLayer

Configure the cube layer using the properties listed above in a call to `createCubeLayer()`. To present layers to the XR device, add them to the `layers` render state using [XRSession.updateRenderState()](Web-API-XRSession-updateRenderState--ef80f775a5.md).

```js
function onXRSessionStarted(xrSession) {
  const glCanvas = document.createElement("canvas");
  const gl = glCanvas.getContext("webgl2", { xrCompatible: true });
  const xrGlBinding = new XRWebGLBinding(xrSession, gl);
  const cubeLayer = xrGlBinding.createCubeLayer({
    space: xrReferenceSpace,
    viewPixelHeight: 512,
    viewPixelWidth: 512,
  });
  xrSession.updateRenderState({
    layers: [cubeLayer],
  });
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLBinding/createCubeLayer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLBinding/createCubeLayer)

## See also

- [XRCubeLayer](Web-API-XRCubeLayer--e95a82b55f.md)
- [WebGL constants](Web-API-WebGL_API-Constants--c2c44f0600.md)
