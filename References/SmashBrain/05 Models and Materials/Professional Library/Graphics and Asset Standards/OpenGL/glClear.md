---
title: "glClear"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClear.xml"
license: "SGI-B-2.0"
---

# glClear

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClear.xml). Copyright Copyright 1991-2006 Silicon Graphics, Inc. Copyright 2010-2014 Khronos Group. This document is licensed under the SGI Free Software B License. For details, see https://khronos.org/registry/OpenGL-Refpages/LICENSES/LicenseRef-FreeB.txt .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glClear — 
 clear buffers to preset values

## C Specification

```c
void glClear(GLbitfield mask);
```

## Parameters

**mask**

Bitwise OR of masks that indicate the buffers to be cleared.
 The three masks are
 `GL_COLOR_BUFFER_BIT`,
 `GL_DEPTH_BUFFER_BIT`, and
 `GL_STENCIL_BUFFER_BIT`.

## Description

`glClear` sets the bitplane area of the window to values previously selected
 by `glClearColor`, `glClearDepth`, and
 `glClearStencil`.
 Multiple color buffers can be cleared simultaneously by selecting
 more than one buffer at a time using glDrawBuffer.

The pixel ownership test,
 the scissor test,
 dithering, and the buffer writemasks affect the operation of `glClear`.
 The scissor box bounds the cleared region.
 Alpha function,
 blend function,
 logical operation,
 stenciling,
 texture mapping,
 and depth-buffering are ignored by `glClear`.

`glClear` takes a single argument that is the bitwise OR of several
 values indicating which buffer is to be cleared.

The values are as follows:

**GL_COLOR_BUFFER_BIT**

Indicates the buffers currently enabled for color
 writing.

**GL_DEPTH_BUFFER_BIT**

Indicates the depth buffer.

**GL_STENCIL_BUFFER_BIT**

Indicates the stencil buffer.

The value to which each buffer is cleared depends on the setting of the
 clear value for that buffer.

## Notes

If a buffer is not present,
 then a `glClear` directed at that buffer has no effect.

## Errors

`GL_INVALID_VALUE` is generated if any bit other than the three defined
 bits is set in `mask`.

## Associated Gets

glGet with argument `GL_DEPTH_CLEAR_VALUE`

glGet with argument `GL_COLOR_CLEAR_VALUE`

glGet with argument `GL_STENCIL_CLEAR_VALUE`

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glClear | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

`glClearColor`,
 `glClearDepth`,
 `glClearStencil`,
 glColorMask,
 glDepthMask,
 glDrawBuffer,
 glScissor,
 glStencilMask

## Copyright

Copyright 1991-2006 Silicon Graphics, Inc.
 Copyright 2010-2014 Khronos Group.
 This document is licensed under the SGI Free Software B License.
 For details, see
 https://khronos.org/registry/OpenGL-Refpages/LICENSES/LicenseRef-FreeB.txt.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glColorMask](glColorMask.md), [glDrawBuffer](glDrawBuffer.md), [glGet](glGet.md), [glScissor](glScissor.md), [glStencilMask](glStencilMask.md).
