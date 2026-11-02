---
title: 'MDN — WebGLRenderingContext: pixelStorei() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/pixelStorei
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1557acec9484725eacba32823ce0c00f36a4be13f4259b43df36e0a0ac7ed0c7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 692
---

# MDN — WebGLRenderingContext: pixelStorei() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) · [WebGLRenderingContext: getParameter() method](Web-API-WebGLRenderingContext-getParameter--3e7ff6bd90.md) · [WebGLRenderingContext: readPixels() method](Web-API-WebGLRenderingContext-readPixels--db2c183087.md) · [WebGLRenderingContext: texImage2D() method](Web-API-WebGLRenderingContext-texImage2D--e960a97599.md) · [WebGLRenderingContext: texSubImage2D() method](Web-API-WebGLRenderingContext-texSubImage2D--756cfc8b3d.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/pixelStorei) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/pixelstorei/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/pixelstorei/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGLRenderingContext.pixelStorei`

## Reference text

*[worker availability: see upstream page]*

The **`WebGLRenderingContext.pixelStorei()`** method of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) specifies the pixel storage modes.

## Syntax

```js-nolint
pixelStorei(pname, param)
```

### Parameters

- `pname`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying which parameter to set. See below for possible
    values.
- `param`
  - : A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) specifying a value to set the `pname`
    parameter to. See below for possible values.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Pixel storage parameters

<table class="no-markdown">
  <thead>
    <tr>
      <th scope="col">Parameter name (for <code>pname</code>)</th>
      <th scope="col">Description</th>
      <th scope="col">Type</th>
      <th scope="col">Default value</th>
      <th scope="col">Allowed values (for <code>param</code>)</th>
      <th scope="col">Specified in</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>gl.PACK_ALIGNMENT</code></td>
      <td>Packing of pixel data into memory</td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td>4</td>
      <td>1, 2, 4, 8</td>
      <td>OpenGL ES 2.0</td>
    </tr>
    <tr>
      <td><code>gl.UNPACK_ALIGNMENT</code></td>
      <td>Unpacking of pixel data from memory.</td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td>4</td>
      <td>1, 2, 4, 8</td>
      <td>OpenGL ES 2.0</td>
    </tr>
    <tr>
      <td><code>gl.UNPACK_FLIP_Y_WEBGL</code></td>
      <td>Flips the source data along its vertical axis if true.</td>
      <td>[GLboolean](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td>false</td>
      <td>true, false</td>
      <td>WebGL</td>
    </tr>
    <tr>
      <td><code>gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL</code></td>
      <td>Multiplies the alpha channel into the other color channels</td>
      <td>[GLboolean](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td>false</td>
      <td>true, false</td>
      <td>WebGL</td>
    </tr>
    <tr>
      <td><code>gl.UNPACK_COLORSPACE_CONVERSION_WEBGL</code></td>
      <td>Default color space conversion or no color space conversion.</td>
      <td>[GLenum](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td><code>gl.BROWSER_DEFAULT_WEBGL</code></td>
      <td><code>gl.BROWSER_DEFAULT_WEBGL</code>, <code>gl.NONE</code></td>
      <td>WebGL</td>
    </tr>
  </tbody>
</table>

When using a [WebGL 2 context](Web-API-WebGL2RenderingContext--17c46985b8.md), the
following values are available additionally:

<table class="no-markdown">
  <thead>
    <tr>
      <th scope="col">Constant</th>
      <th scope="col">Description</th>
      <th scope="col">Type</th>
      <th scope="col">Default value</th>
      <th scope="col">Allowed values (for <code>param</code>)</th>
      <th scope="col">Specified in</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>gl.PACK_ROW_LENGTH</code></td>
      <td>Number of pixels in a row.</td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td>0</td>
      <td>0 to <code>Infinity</code></td>
      <td>OpenGL ES 3.0</td>
    </tr>
    <tr>
      <td><code>gl.PACK_SKIP_PIXELS</code></td>
      <td>
        Number of pixel locations skipped before the first pixel is written into
        memory.
      </td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td>0</td>
      <td>0 to <code>Infinity</code></td>
      <td>OpenGL ES 3.0</td>
    </tr>
    <tr>
      <td><code>gl.PACK_SKIP_ROWS</code></td>
      <td>
        Number of rows of pixel locations skipped before the first pixel is
        written into memory
      </td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td>0</td>
      <td>0 to <code>Infinity</code></td>
      <td>OpenGL ES 3.0</td>
    </tr>
    <tr>
      <td><code>gl.UNPACK_ROW_LENGTH</code></td>
      <td>Number of pixels in a row.</td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td>0</td>
      <td>0 to <code>Infinity</code></td>
      <td>OpenGL ES 3.0</td>
    </tr>
    <tr>
      <td><code>gl.UNPACK_IMAGE_HEIGHT</code></td>
      <td>Image height used for reading pixel data from memory</td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td>0</td>
      <td>0 to <code>Infinity</code></td>
      <td>OpenGL ES 3.0</td>
    </tr>
    <tr>
      <td><code>gl.UNPACK_SKIP_PIXELS</code></td>
      <td>
        Number of pixel images skipped before the first pixel is read from
        memory
      </td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td>0</td>
      <td>0 to <code>Infinity</code></td>
      <td>OpenGL ES 3.0</td>
    </tr>
    <tr>
      <td><code>gl.UNPACK_SKIP_ROWS</code></td>
      <td>
        Number of rows of pixel locations skipped before the first pixel is read
        from memory
      </td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td>0</td>
      <td>0 to <code>Infinity</code></td>
      <td>OpenGL ES 3.0</td>
    </tr>
    <tr>
      <td><code>gl.UNPACK_SKIP_IMAGES</code></td>
      <td>
        Number of pixel images skipped before the first pixel is read from
        memory
      </td>
      <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
      <td>0</td>
      <td>0 to <code>Infinity</code></td>
      <td>OpenGL ES 3.0</td>
    </tr>
  </tbody>
</table>

## Examples

Setting the pixel storage mode affects the
[WebGLRenderingContext.readPixels()](Web-API-WebGLRenderingContext-readPixels--db2c183087.md) operations, as well as unpacking of
textures with the [WebGLRenderingContext.texImage2D()](Web-API-WebGLRenderingContext-texImage2D--e960a97599.md) and
[WebGLRenderingContext.texSubImage2D()](Web-API-WebGLRenderingContext-texSubImage2D--756cfc8b3d.md) methods.

```js
const tex = gl.createTexture();
gl.bindTexture(gl.TEXTURE_2D, tex);
gl.pixelStorei(gl.PACK_ALIGNMENT, 4);
```

To check the values for packing and unpacking of pixel data, you can query the same
pixel storage parameters with [WebGLRenderingContext.getParameter()](Web-API-WebGLRenderingContext-getParameter--3e7ff6bd90.md).

```js
gl.getParameter(gl.PACK_ALIGNMENT);
gl.getParameter(gl.UNPACK_ALIGNMENT);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/pixelStorei)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/pixelStorei)

## See also

- [WebGLRenderingContext.readPixels()](Web-API-WebGLRenderingContext-readPixels--db2c183087.md)
- [WebGLRenderingContext.texImage2D()](Web-API-WebGLRenderingContext-texImage2D--e960a97599.md)
- [WebGLRenderingContext.texSubImage2D()](Web-API-WebGLRenderingContext-texSubImage2D--756cfc8b3d.md)
