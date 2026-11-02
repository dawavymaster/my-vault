---
title: "glGetInternalformativ"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/es3/glGetInternalformativ.xml"
license: "OPUBL-1.0"
---

# glGetInternalformativ

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/es3/glGetInternalformativ.xml). Copyright Copyright 2011-2015 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glGetInternalformativ — 
 retrieve information about implementation-dependent support for internal formats

## C Specification

```c
void glGetInternalformativ(GLenum target, GLenum internalformat, GLenum pname, GLsizei bufSize, GLint *params);
```

## Parameters

**target**

Indicates the usage of the internal format. `target` must be `GL_RENDERBUFFER`, 
 `GL_TEXTURE_2D_MULTISAMPLE`, or `GL_TEXTURE_2D_MULTISAMPLE_ARRAY`.

**internalformat**

Specifies the internal format about which to retrieve information.

**pname**

Specifies the type of information to query.

**bufSize**

Specifies the maximum number of integers that may be written to `params` by the function.

**params**

Specifies the address of a variable into which to write the retrieved information.

## Description

`glGetInternalformativ` retrieves information about implementation-dependent support for
 internal formats. `target` indicates the target with which the internal format will
 be used and must be one of `GL_RENDERBUFFER`, `GL_TEXTURE_2D_MULTISAMPLE`,
 or `GL_TEXTURE_2D_MULTISAMPLE_ARRAY`, corresponding to usage as a renderbuffer, two-dimensional
 multisample texture or two-dimensional multisample array texture, respectively.

`internalformat` specifies the internal format about which to retrieve information and
 must be a color-renderable, depth-renderable or stencil-renderable format.

The information retrieved will be written to memory addressed by the pointer specified in `params`. No
 more than `bufSize` integers will be written to this memory.

If `pname` is `GL_NUM_SAMPLE_COUNTS`, the number of sample counts that would be
 returned by querying `GL_SAMPLES` will be returned in `params`.

If `pname` is `GL_SAMPLES`, the sample counts supported for `internalformat`
 and `target` are written into `params` in descending numeric order. Only positive values are returned.
 Querying `GL_SAMPLES` with `bufSize` of one will return just the maximum supported number of
 samples for this format. The maximum value in `GL_SAMPLES` is guaranteed to be at least the lowest of the following:

The value of
 `GL_MAX_INTEGER_SAMPLES` if
 `internalformat` is a signed or
 unsigned integer format.

The value of
 `GL_MAX_DEPTH_TEXTURE_SAMPLES` if
 `internalformat` is a depth- or
 stencil-renderable format and
 `target` is
 `GL_TEXTURE_2D_MULTISAMPLE` or
 `GL_TEXTURE_2D_MULTISAMPLE_ARRAY`.

The value of
 `GL_MAX_COLOR_TEXTURE_SAMPLES` if
 `internalformat` is a
 color-renderable format and
 `target` is
 `GL_TEXTURE_2D_MULTISAMPLE` or
 `GL_TEXTURE_2D_MULTISAMPLE_ARRAY`.

The value of `GL_MAX_SAMPLES`.

## Errors

`GL_INVALID_VALUE` is generated if `bufSize` is negative.

`GL_INVALID_ENUM` is generated if `pname` is not `GL_SAMPLES` or `GL_NUM_SAMPLE_COUNTS`.

`GL_INVALID_ENUM` is generated if `internalformat` is not color-, depth-, or stencil-renderable.

`GL_INVALID_ENUM` is generated if `target` is not `GL_RENDERBUFFER`, `GL_TEXTURE_2D_MULTISAMPLE`, or
 `GL_TEXTURE_2D_MULTISAMPLE_ARRAY`.

## API Version Support

```text
 | OpenGL ES API Version
Function Name | 2.0 | 3.0 | 3.1 | 3.2
glGetInternalformativ | - | ✔ | ✔ | ✔
```

## See Also

glGet

## Copyright

Copyright 2011-2015 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glGet](glGet.md).
