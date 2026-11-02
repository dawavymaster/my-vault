---
title: 'MDN — XRWebGLBinding: createEquirectLayer() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLBinding/createEquirectLayer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9606fcea17a54e78cee28143757fdb4cbe5af6e448df7a5ffadadeec05d519b4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 533
upstream_status:
- experimental
---

# MDN — XRWebGLBinding: createEquirectLayer() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EXT_sRGB extension](Web-API-EXT_sRGB--e3abd87383.md) · [WEBGL_compressed_texture_astc extension](Web-API-WEBGL_compressed_texture_astc--08c421e864.md) · [WEBGL_compressed_texture_etc extension](Web-API-WEBGL_compressed_texture_etc--ce7768367d.md) · [WEBGL_depth_texture extension](Web-API-WEBGL_depth_texture--046c3f3611.md) · [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) · [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLBinding/createEquirectLayer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrwebglbinding/createequirectlayer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrwebglbinding/createequirectlayer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.XRWebGLBinding.createEquirectLayer`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLBinding/createEquirectLayer)

The **`createEquirectLayer()`** method of the [XRWebGLBinding](Web-API-XRWebGLBinding--8fe3ab6459.md) interface returns an [XREquirectLayer](Web-API-XREquirectLayer--504c9c262b.md) object, which is a layer that maps [equirectangular](https://en.wikipedia.org/wiki/Equirectangular_projection) coded data onto the inside of a sphere.

## Syntax

```js-nolint
createEquirectLayer(options)
```

### Parameters

- `options`
  - : An object to configure the [XREquirectLayer](Web-API-XREquirectLayer--504c9c262b.md). It must have the `space`, `viewPixelHeight`, and `viewPixelWidth` properties. `init` has the following properties:
    - `centralHorizontalAngle` *[optional]*
      - : A number indicating the central horizontal angle in radians of the sphere. Default value: `6.28318` (2π).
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
          Additionally, for contexts with the [WEBGL_compressed_texture_etc](Web-API-WEBGL_compressed_texture_etc--ce7768367d.md) extension enabled:
        - `ext.COMPRESSED_RGB8_ETC2`
        - `ext.COMPRESSED_RGB8_PUNCHTHROUGH_ALPHA1_ETC2`
        - `ext.COMPRESSED_RGBA8_ETC2_EAC`
        - `ext.COMPRESSED_SRGB8_ETC2`
        - `ext.COMPRESSED_SRGB8_PUNCHTHROUGH_ALPHA1_ETC2`
        - `ext.COMPRESSED_SRGB8_ALPHA8_ETC2_EAC`
          Additionally, for contexts with the [WEBGL_compressed_texture_astc](Web-API-WEBGL_compressed_texture_astc--08c421e864.md) extension enabled:
        - `All` of the formats the extension supports.
          The default value is `gl.RGBA`.
    - `depthFormat` *[optional]*
      - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) defining the data type of the depth texture data, or else `0` to indicate that the layer should not provide a depth texture (in that case [XRProjectionLayer.ignoreDepthValues](https://developer.mozilla.org/en-US/docs/Web/API/XRProjectionLayer/ignoreDepthValues) will be `true`).
        Possible values within [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) contexts with the [WEBGL_depth_texture](Web-API-WEBGL_depth_texture--046c3f3611.md) extension enabled, or within [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) contexts (no extension required):
        - `gl.DEPTH_COMPONENT`
        - `gl.DEPTH_STENCIL`
          Additionally, for [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) contexts:
        - `gl.DEPTH_COMPONENT24`
        - `gl.DEPTH24_STENCIL24`
          The default value is `gl.DEPTH_COMPONENT`.
    - `isStatic` *[optional]*
      - : A boolean that, if true, indicates you can only draw to this layer when [needsRedraw](Web-API-XRCompositionLayer-needsRedraw--3f73aa4f41.md) is `true`. The default value is `false`.
    - `layout` *[optional]*
      - : A string indicating the layout of the layer. Possible values:
        - `default`
          - : The layer accommodates all views of the session.
        - `mono`
          - : A single [XRSubImage](https://developer.mozilla.org/en-US/docs/Web/API/XRSubImage) is allocated and presented to both eyes.
        - `stereo`
          - : The user agent decides how it allocates the [XRSubImage](https://developer.mozilla.org/en-US/docs/Web/API/XRSubImage) (one or two) and the layout (top/bottom or left/right).
        - `stereo-left-right`
          - : A single [XRSubImage](https://developer.mozilla.org/en-US/docs/Web/API/XRSubImage) is allocated. Left eye gets the left area of the texture, right eye the right.
        - `stereo-top-bottom`
          - : A single [XRSubImage](https://developer.mozilla.org/en-US/docs/Web/API/XRSubImage) is allocated. Left eye gets the top area of the texture, right eye the bottom.
            The default value is `mono`.
    - `lowerVerticalAngle` *[optional]*
      - : A number indicating the lower vertical angle in radians of the sphere. Default value: `-1.570795` (-π/2).
    - `mipLevels` *[optional]*
      - : A number specifying desired number of mip levels. The default value is `1`.
    - `radius` *[optional]*
      - : A number indicating the radius of the sphere. Default value: `0` (infinite sphere).
    - `space` **Required**
      - : An [XRSpace](Web-API-XRSpace--ea67420025.md) object defining the layer's spatial relationship with the user's physical environment.
    - `textureType` *[optional]*
      - : A string defining the type of texture the layer will have. Possible values:
        - `texture`
          - : The textures of [XRWebGLSubImage](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLSubImage) will be of type `gl.TEXTURE_2D`.
        - `texture-array`
          - : The textures of [XRWebGLSubImage](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLSubImage) will be of type `gl.TEXTURE_2D_ARRAY` (WebGL 2 contexts only).
            The default value is `texture`.
    - `transform` *[optional]*
      - : An [XRRigidTransform](Web-API-XRRigidTransform--33fbef5b34.md) object defining the offset and orientation relative to `space`.
    - `upperVerticalAngle` *[optional]*
      - : A number indicating the upper vertical angle in radians of the sphere. Default value: `1.570795` (π/2).
    - `viewPixelHeight` **Required**
      - : A number specifying the pixel height of the layer view.
    - `viewPixelWidth` **Required**
      - : A number specifying the pixel width of the layer view.

### Return value

An [XREquirectLayer](Web-API-XREquirectLayer--504c9c262b.md) object.

## Examples

### Creating an `XREquirectLayer`

Configure the equirect layer using the properties listed above in a call to `createEquirect()`. To present layers to the XR device, add them to the `layers` render state using [XRSession.updateRenderState()](Web-API-XRSession-updateRenderState--ef80f775a5.md).

```js
function onXRSessionStarted(xrSession) {
  const glCanvas = document.createElement("canvas");
  const gl = glCanvas.getContext("webgl2", { xrCompatible: true });
  const xrGlBinding = new XRWebGLBinding(xrSession, gl);
  const equirectLayer = xrGlBinding.createEquirectLayer({
    space: xrReferenceSpace,
    viewPixelWidth: 1200,
    viewPixelHeight: 600,
    centralHorizontalAngle: 2 * Math.PI,
    upperVerticalAngle: Math.PI / 2.0,
    lowerVerticalAngle: -Math.PI / 2.0,
    radius: 0,
  });

  xrSession.updateRenderState({
    layers: [equirectLayer],
  });
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLBinding/createEquirectLayer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLBinding/createEquirectLayer)

## See also

- [XREquirectLayer](Web-API-XREquirectLayer--504c9c262b.md)
- [WebGL constants](Web-API-WebGL_API-Constants--c2c44f0600.md)
