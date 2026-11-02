---
title: "glDepthRangef"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/es3/glDepthRangef.xml"
license: "SGI-B-2.0"
---

# glDepthRangef

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/es3/glDepthRangef.xml). Copyright Copyright 1991-2006 Silicon Graphics, Inc. Copyright 2010-2015 Khronos Group. This document is licensed under the SGI Free Software B License. For details, see https://khronos.org/registry/OpenGL-Refpages/LICENSES/LicenseRef-FreeB.txt .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glDepthRangef — 
 specify mapping of depth values from normalized device coordinates to window coordinates

## C Specification

```c
void glDepthRangef(GLfloat n, GLfloat f);
```

## Parameters

**n**

Specifies the mapping of the near clipping plane to window coordinates.
 The initial value is 0.

**f**

Specifies the mapping of the far clipping plane to window coordinates.
 The initial value is 1.

## Description

After clipping and division by w,
 depth coordinates range from

$-1$

 to 1,
 corresponding to the near and far clipping planes.
 `glDepthRangef` specifies a linear mapping of the normalized depth coordinates
 in this range to window depth coordinates.
 If a fixed-point depth representation is used, the parameters
 `n` and `f` are
 clamped to the range [0, 1] when specified.

The setting of (0,1) maps the near plane to 0 and
 the far plane to 1.
 With this mapping,
 the depth buffer range is fully utilized.

## Notes

It is not necessary that `n` be less than `f`.
 Reverse mappings such as

$n=1$
,
 and

$f=0$

 are acceptable.

## Associated Gets

glGet with argument `GL_DEPTH_RANGE`

## API Version Support

```text
 | OpenGL ES API Version
Function Name | 2.0 | 3.0 | 3.1 | 3.2
glDepthRangef | ✔ | ✔ | ✔ | ✔
```

## See Also

glDepthFunc,
 glPolygonOffset,
 glViewport

## Copyright

Copyright 1991-2006 Silicon Graphics, Inc.
 Copyright 2010-2015 Khronos Group.
 This document is licensed under the SGI Free Software B License.
 For details, see
 https://khronos.org/registry/OpenGL-Refpages/LICENSES/LicenseRef-FreeB.txt.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glDepthFunc](glDepthFunc.md), [glGet](glGet.md), [glPolygonOffset](glPolygonOffset.md), [glViewport](glViewport.md).
