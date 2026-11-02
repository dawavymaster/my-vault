---
title: 'MDN — WebGLRenderingContext: getTexParameter() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getTexParameter
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9fdb4f01803f7e54894dcfe32fd09a97d647b32c850032df75944d150fe36dc0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 584
---

# MDN — WebGLRenderingContext: getTexParameter() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) · [WebGLRenderingContext: texParameterfi() method](Web-API-WebGLRenderingContext-texParameter--140c6a5dec.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md) · [WebGL types](Web-API-WebGL_API-Types--fcae344f99.md) · [null](../web-javascript/Web-JavaScript-Reference-Operators-null--50da0e10c7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getTexParameter) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/gettexparameter/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/gettexparameter/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGLRenderingContext.getTexParameter`

## Reference text

*[worker availability: see upstream page]*

The **`WebGLRenderingContext.getTexParameter()`** method of the
[WebGL API](Web-API-WebGL_API--9deccaa3de.md) returns information about the
given texture.

## Syntax

```js-nolint
getTexParameter(target, pname)
```

### Parameters

- `target`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the binding point (target). Possible values:
    - `gl.TEXTURE_2D`: A two-dimensional texture.
    - `gl.TEXTURE_CUBE_MAP`: A cube-mapped texture.

    When using a [WebGL 2 context](Web-API-WebGL2RenderingContext--17c46985b8.md),
    the following values are available additionally:
    - `gl.TEXTURE_3D`: A three-dimensional texture.
    - `gl.TEXTURE_2D_ARRAY`: A two-dimensional array texture.

- `pname`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the information to query. Possible values:

    <table class="standard-table">
      <thead>
        <tr>
          <th scope="col">pname</th>
          <th scope="col">Return type</th>
          <th scope="col">Description</th>
          <th scope="col">Possible return values</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <th colspan="4">Available in a WebGL 1 context</th>
        </tr>
        <tr>
          <td><code>gl.TEXTURE_MAG_FILTER</code></td>
          <td>[GLenum](Web-API-WebGL_API-Types--fcae344f99.md)</td>
          <td>Texture magnification filter</td>
          <td><code>gl.LINEAR</code> (default value), <code>gl.NEAREST</code>.</td>
        </tr>
        <tr>
          <td><code>gl.TEXTURE_MIN_FILTER</code></td>
          <td>[GLenum](Web-API-WebGL_API-Types--fcae344f99.md)</td>
          <td>Texture minification filter</td>
          <td>
            <code>gl.LINEAR</code>, <code>gl.NEAREST</code>,
            <code>gl.NEAREST_MIPMAP_NEAREST</code>,
            <code>gl.LINEAR_MIPMAP_NEAREST</code>,
            <code>gl.NEAREST_MIPMAP_LINEAR</code> (default value),
            <code>gl.LINEAR_MIPMAP_LINEAR</code>.
          </td>
        </tr>
        <tr>
          <td><code>gl.TEXTURE_WRAP_S</code></td>
          <td>[GLenum](Web-API-WebGL_API-Types--fcae344f99.md)</td>
          <td>Wrapping function for texture coordinate <code>s</code></td>
          <td>
            <code>gl.REPEAT</code> (default value), <code>gl.CLAMP_TO_EDGE</code>,
            <code>gl.MIRRORED_REPEAT</code>.
          </td>
        </tr>
        <tr>
          <td><code>gl.TEXTURE_WRAP_T</code></td>
          <td>[GLenum](Web-API-WebGL_API-Types--fcae344f99.md)</td>
          <td>Wrapping function for texture coordinate <code>t</code></td>
          <td>
            <code>gl.REPEAT</code> (default value), <code>gl.CLAMP_TO_EDGE</code>,
            <code>gl.MIRRORED_REPEAT</code>.
          </td>
        </tr>
        <tr>
          <th colspan="4">
            Additionally available when using the
            [EXT_texture_filter_anisotropic](https://developer.mozilla.org/en-US/docs/Web/API/EXT_texture_filter_anisotropic) extension
          </th>
        </tr>
        <tr>
          <td><code>ext.TEXTURE_MAX_ANISOTROPY_EXT</code></td>
          <td>[GLfloat](Web-API-WebGL_API-Types--fcae344f99.md)</td>
          <td>Maximum anisotropy for a texture</td>
          <td>Any float values.</td>
        </tr>
        <tr>
          <th colspan="4">Additionally available when using a WebGL 2 context</th>
        </tr>
        <tr>
          <td><code>gl.TEXTURE_BASE_LEVEL</code></td>
          <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
          <td>Texture mipmap level</td>
          <td>Any int values.</td>
        </tr>
        <tr>
          <td><code>gl.TEXTURE_COMPARE_FUNC</code></td>
          <td>[GLenum](Web-API-WebGL_API-Types--fcae344f99.md)</td>
          <td>Comparison function</td>
          <td>
            <code>gl.LEQUAL</code> (default value), <code>gl.GEQUAL</code>,
            <code>gl.LESS</code>, <code>gl.GREATER</code>, <code>gl.EQUAL</code>,
            <code>gl.NOTEQUAL</code>, <code>gl.ALWAYS</code>, <code>gl.NEVER</code>.
          </td>
        </tr>
        <tr>
          <td><code>gl.TEXTURE_COMPARE_MODE</code></td>
          <td>[GLenum](Web-API-WebGL_API-Types--fcae344f99.md)</td>
          <td>Texture comparison mode</td>
          <td>
            <code>gl.NONE</code> (default value),
            <code>gl.COMPARE_REF_TO_TEXTURE</code>.
          </td>
        </tr>
        <tr>
          <td><code>gl.TEXTURE_IMMUTABLE_FORMAT</code></td>
          <td>[GLboolean](Web-API-WebGL_API-Types--fcae344f99.md)</td>
          <td>Immutability of the texture format and size</td>
          <td>true or false.</td>
        </tr>
        <tr>
          <td><code>gl.TEXTURE_IMMUTABLE_LEVELS</code></td>
          <td>[GLuint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
          <td>?</td>
          <td>Any uint values.</td>
        </tr>
        <tr>
          <td><code>gl.TEXTURE_MAX_LEVEL</code></td>
          <td>[GLint](Web-API-WebGL_API-Types--fcae344f99.md)</td>
          <td>Maximum texture mipmap array level</td>
          <td>Any int values.</td>
        </tr>
        <tr>
          <td><code>gl.TEXTURE_MAX_LOD</code></td>
          <td>[GLfloat](Web-API-WebGL_API-Types--fcae344f99.md)</td>
          <td>Texture maximum level-of-detail value</td>
          <td>Any float values.</td>
        </tr>
        <tr>
          <td><code>gl.TEXTURE_MIN_LOD</code></td>
          <td>[GLfloat](Web-API-WebGL_API-Types--fcae344f99.md)</td>
          <td>Texture minimum level-of-detail value</td>
          <td>Any float values.</td>
        </tr>
        <tr>
          <td><code>gl.TEXTURE_WRAP_R</code></td>
          <td>[GLenum](Web-API-WebGL_API-Types--fcae344f99.md)</td>
          <td>Wrapping function for texture coordinate <code>r</code></td>
          <td>
            <code>gl.REPEAT</code> (default value), <code>gl.CLAMP_TO_EDGE</code>,
            <code>gl.MIRRORED_REPEAT</code>.
          </td>
        </tr>
      </tbody>
    </table>

### Return value

Returns the requested texture information (as specified with `pname`). If an
error occurs, [`null`](../web-javascript/Web-JavaScript-Reference-Operators-null--50da0e10c7.md) is returned.

## Examples

```js
gl.getTexParameter(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getTexParameter)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getTexParameter)

## See also

- [WebGLRenderingContext.texParameterf()](Web-API-WebGLRenderingContext-texParameter--140c6a5dec.md)
- [WebGLRenderingContext.texParameteri()](Web-API-WebGLRenderingContext-texParameter--140c6a5dec.md)
- [EXT_texture_filter_anisotropic](https://developer.mozilla.org/en-US/docs/Web/API/EXT_texture_filter_anisotropic)
