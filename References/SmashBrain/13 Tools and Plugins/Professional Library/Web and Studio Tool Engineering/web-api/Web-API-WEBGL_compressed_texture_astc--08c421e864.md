---
title: MDN — WEBGL_compressed_texture_astc extension
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_compressed_texture_astc
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 833241b79511d070b9af629ca97b955274092bdd8b201f15aab2f7dfb1cae220
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 665
---

# MDN — WEBGL_compressed_texture_astc extension

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) · [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) · [WebGLRenderingContext: compressedTexImage2D() method](Web-API-WebGLRenderingContext-compressedTexImage2D--d5c1c7ed1a.md) · [WebGLRenderingContext: compressedTexSubImage2D() method](Web-API-WebGLRenderingContext-compressedTexSubImage2D--2ce4ac1c8c.md) · [WebGLRenderingContext: getParameter() method](Web-API-WebGLRenderingContext-getParameter--3e7ff6bd90.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_compressed_texture_astc) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl_compressed_texture_astc/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl_compressed_texture_astc/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webgl-extension`
- browser-compat: `api.WEBGL_compressed_texture_astc`

## Reference text

The **`WEBGL_compressed_texture_astc`** extension is part of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) and exposes [Adaptive Scalable Texture Compression](https://en.wikipedia.org/wiki/Adaptive_Scalable_Texture_Compression) (ASTC) compressed texture formats to WebGL.

For more information, see the article [Using ASTC Texture Compression for Game Assets](https://developer.nvidia.com/astc-texture-compression-for-game-assets) by NVIDIA.

WebGL extensions are available using the [WebGLRenderingContext.getExtension()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getExtension) method. For more information, see also [Using Extensions](Web-API-WebGL_API-Using_Extensions--eaec06b076.md) in the [WebGL tutorial](Web-API-WebGL_API-Tutorial--ff47e13056.md).

> [!NOTE]
> ASTC compression is typically available on Mali ARM GPUs, Intel GPUs, and NVIDIA Tegra chips.
>
> This extension is available to both, [WebGL1](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) and [WebGL2](Web-API-WebGL2RenderingContext--17c46985b8.md) contexts.

## Instance methods

This extension exposes one new methods.

- [ext.getSupportedProfiles()](https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_compressed_texture_astc/getSupportedProfiles)
  - : Returns an array of strings containing the names of the ASTC profiles supported by the implementation.

## Constants

The compressed texture formats are exposed by 28 constants and can be used in two functions: [compressedTexImage2D()](Web-API-WebGLRenderingContext-compressedTexImage2D--d5c1c7ed1a.md) and [compressedTexSubImage2D()](Web-API-WebGLRenderingContext-compressedTexSubImage2D--2ce4ac1c8c.md).

<table class="no-markdown">
  <thead>
    <tr>
      <th>Constants</th>
      <th>Blocks</th>
      <th>Bits per pixel</th>
      <th>[ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) <code>byteLength</code></th>
      <th>bytes if height and width are 512</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>
        <code
          >ext.COMPRESSED_RGBA_ASTC_4x4_KHR<br />ext.COMPRESSED_SRGB8_ALPHA8_ASTC_4x4_KHR</code
        >
      </td>
      <td>4x4</td>
      <td>8.00</td>
      <td>
        <code>floor((width + 3) / 4) * floor((height + 3) / 4) * 16</code>
      </td>
      <td>262144</td>
    </tr>
    <tr>
      <td>
        <code
          >ext.COMPRESSED_RGBA_ASTC_5x4_KHR<br />ext.COMPRESSED_SRGB8_ALPHA8_ASTC_5x4_KHR</code
        >
      </td>
      <td>5x4</td>
      <td>6.40</td>
      <td>
        <code>floor((width + 4) / 5) * floor((height + 3) / 4) * 16</code>
      </td>
      <td>210944</td>
    </tr>
    <tr>
      <td>
        <code
          >ext.COMPRESSED_RGBA_ASTC_5x5_KHR<br />ext.COMPRESSED_SRGB8_ALPHA8_ASTC_5x5_KHR</code
        >
      </td>
      <td>5x5</td>
      <td>5.12</td>
      <td>
        <code>floor((width + 4) / 5) * floor((height + 4) / 5) * 16</code>
      </td>
      <td>169744</td>
    </tr>
    <tr>
      <td>
        <code
          >ext.COMPRESSED_RGBA_ASTC_6x5_KHR<br />ext.COMPRESSED_SRGB8_ALPHA8_ASTC_6x5_KHR</code
        >
      </td>
      <td>6x5</td>
      <td>4.27</td>
      <td>
        <code>floor((width + 5) / 6) * floor((height + 4) / 5) * 16</code>
      </td>
      <td>141728</td>
    </tr>
    <tr>
      <td>
        <code
          >ext.COMPRESSED_RGBA_ASTC_6x6_KHR<br />ext.COMPRESSED_SRGB8_ALPHA8_ASTC_6x6_KHR</code
        >
      </td>
      <td>6x6</td>
      <td>3.56</td>
      <td>
        <code>floor((width + 5) / 6) * floor((height + 5) / 6) * 16</code>
      </td>
      <td>118336</td>
    </tr>
    <tr>
      <td>
        <code
          >ext.COMPRESSED_RGBA_ASTC_8x5_KHR<br />ext.COMPRESSED_SRGB8_ALPHA8_ASTC_8x5_KHR</code
        >
      </td>
      <td>8x5</td>
      <td>3.20</td>
      <td>
        <code>floor((width + 7) / 8) * floor((height + 4) / 5) * 16</code>
      </td>
      <td>105472</td>
    </tr>
    <tr>
      <td>
        <code
          >ext.COMPRESSED_RGBA_ASTC_8x6_KHR<br />ext.COMPRESSED_SRGB8_ALPHA8_ASTC_8x6_KHR</code
        >
      </td>
      <td>8x6</td>
      <td>2.67</td>
      <td>
        <code>floor((width + 7) / 8) * floor((height + 5) / 6) * 16</code>
      </td>
      <td>88064</td>
    </tr>
    <tr>
      <td>
        <code
          >ext.COMPRESSED_RGBA_ASTC_8x8_KHR<br />ext.COMPRESSED_SRGB8_ALPHA8_ASTC_8x8_KHR</code
        >
      </td>
      <td>8x8</td>
      <td>2.00</td>
      <td>
        <code>floor((width + 7) / 8) * floor((height + 7) / 8) * 16</code>
      </td>
      <td>65536</td>
    </tr>
    <tr>
      <td>
        <code
          >ext.COMPRESSED_RGBA_ASTC_10x5_KHR<br />ext.COMPRESSED_SRGB8_ALPHA8_ASTC_10x5_KHR</code
        >
      </td>
      <td>10x5</td>
      <td>2.56</td>
      <td>
        <code>floor((width + 9) / 10) * floor((height + 4) / 5) * 16</code>
      </td>
      <td>85696</td>
    </tr>
    <tr>
      <td>
        <code
          >ext.COMPRESSED_RGBA_ASTC_10x6_KHR<br />ext.COMPRESSED_SRGB8_ALPHA8_ASTC_10x6_KHR</code
        >
      </td>
      <td>10x6</td>
      <td>2.13</td>
      <td>
        <code>floor((width + 9) / 10) * floor((height + 5) / 6) * 16</code>
      </td>
      <td>71552</td>
    </tr>
    <tr>
      <td>
        <code
          >ext.COMPRESSED_RGBA_ASTC_10x8_KHR<br />ext.COMPRESSED_SRGB8_ALPHA8_ASTC_10x8_KHR</code
        >
      </td>
      <td>10x8</td>
      <td>1.60</td>
      <td>
        <code>floor((width + 9) / 10) * floor((height + 7) / 8) * 16</code>
      </td>
      <td>53248</td>
    </tr>
    <tr>
      <td>
        <code
          >ext.COMPRESSED_RGBA_ASTC_10x10_KHR<br />ext.COMPRESSED_SRGB8_ALPHA8_ASTC_10x10_KHR</code
        >
      </td>
      <td>10x10</td>
      <td>1.28</td>
      <td>
        <code>floor((width + 9) / 10) * floor((height + 9) / 10) * 16</code>
      </td>
      <td>43264</td>
    </tr>
    <tr>
      <td>
        <code
          >ext.COMPRESSED_RGBA_ASTC_12x10_KHR<br />ext.COMPRESSED_SRGB8_ALPHA8_ASTC_12x10_KHR</code
        >
      </td>
      <td>12x10</td>
      <td>1.07</td>
      <td>
        <code>floor((width + 11) / 12) * floor((height + 9) / 10) * 16</code>
      </td>
      <td>35776</td>
    </tr>
    <tr>
      <td>
        <code
          >ext.COMPRESSED_RGBA_ASTC_12x12_KHR<br />ext.COMPRESSED_SRGB8_ALPHA8_ASTC_12x12_KHR</code
        >
      </td>
      <td>12x12</td>
      <td>0.89</td>
      <td>
        <code>floor((width + 11) / 12) * floor((height + 11) / 12) * 16</code>
      </td>
      <td>29584</td>
    </tr>
  </tbody>
</table>

## Examples

```js
const ext = gl.getExtension("WEBGL_compressed_texture_astc");

const texture = gl.createTexture();
gl.bindTexture(gl.TEXTURE_2D, texture);

gl.compressedTexImage2D(
  gl.TEXTURE_2D,
  0,
  ext.COMPRESSED_RGBA_ASTC_12x12_KHR,
  512,
  512,
  0,
  textureData,
);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_compressed_texture_astc)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_compressed_texture_astc)

## See also

- [Using ASTC Texture Compression for Game Assets](https://developer.nvidia.com/astc-texture-compression-for-game-assets)
- [WebGLRenderingContext.getExtension()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getExtension)
- [WebGLRenderingContext.compressedTexImage2D()](Web-API-WebGLRenderingContext-compressedTexImage2D--d5c1c7ed1a.md)
- [WebGLRenderingContext.compressedTexSubImage2D()](Web-API-WebGLRenderingContext-compressedTexSubImage2D--2ce4ac1c8c.md)
- [WebGLRenderingContext.getParameter()](Web-API-WebGLRenderingContext-getParameter--3e7ff6bd90.md)
