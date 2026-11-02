---
title: "glStencilMask"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glStencilMask.xml"
license: "SGI-B-2.0"
---

# glStencilMask

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glStencilMask.xml). Copyright Copyright 1991-2006 Silicon Graphics, Inc. Copyright 2010-2014 Khronos Group. This document is licensed under the SGI Free Software B License. For details, see https://khronos.org/registry/OpenGL-Refpages/LICENSES/LicenseRef-FreeB.txt .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glStencilMask — 
 control the front and back writing of individual bits in the stencil planes

## C Specification

```c
void glStencilMask(GLuint mask);
```

## Parameters

**mask**

Specifies a bit mask to enable and disable writing of individual bits
 in the stencil planes.
 Initially, the mask is all 1's.

## Description

`glStencilMask` controls the writing of individual bits in the stencil planes.
 The least significant

$n$

 bits of `mask`,
 where

$n$

 is the number of bits in the stencil buffer,
 specify a mask.
 Where a 1 appears in the mask,
 it's possible to write to the corresponding bit in the stencil buffer.
 Where a 0 appears,
 the corresponding bit is write-protected.
 Initially, all bits are enabled for writing.

There can be two separate `mask` writemasks; one affects back-facing polygons, and the other
 affects front-facing polygons as well as other non-polygon primitives.
 glStencilMask sets both front
 and back stencil writemasks to the same values. Use glStencilMaskSeparate
 to set front and back stencil writemasks to different values.

## Notes

glStencilMask is the same as
 calling glStencilMaskSeparate
 with `face` set to `GL_FRONT_AND_BACK`.

## Associated Gets

glGet with argument
 `GL_STENCIL_WRITEMASK`, `GL_STENCIL_BACK_WRITEMASK`,
 or `GL_STENCIL_BITS`

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glStencilMask | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glColorMask,
 glDepthMask,
 glStencilFunc,
 glStencilFuncSeparate,
 glStencilMaskSeparate,
 glStencilOp,
 glStencilOpSeparate

## Copyright

Copyright 1991-2006 Silicon Graphics, Inc.
 Copyright 2010-2014 Khronos Group.
 This document is licensed under the SGI Free Software B License.
 For details, see
 https://khronos.org/registry/OpenGL-Refpages/LICENSES/LicenseRef-FreeB.txt.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glColorMask](glColorMask.md), [glGet](glGet.md), [glStencilFunc](glStencilFunc.md), [glStencilFuncSeparate](glStencilFuncSeparate.md), [glStencilMaskSeparate](glStencilMaskSeparate.md), [glStencilOp](glStencilOp.md), [glStencilOpSeparate](glStencilOpSeparate.md).
