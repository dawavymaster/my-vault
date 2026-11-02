---
title: "glDepthRange"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDepthRange.xml"
license: "SGI-B-2.0"
---

# glDepthRange

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDepthRange.xml). Copyright Copyright 1991-2006 Silicon Graphics, Inc. Copyright 2010-2014 Khronos Group. This document is licensed under the SGI Free Software B License. For details, see https://khronos.org/registry/OpenGL-Refpages/LICENSES/LicenseRef-FreeB.txt .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glDepthRange — 
 specify mapping of depth values from normalized device coordinates to window coordinates

## C Specification

```c
void glDepthRange(GLdouble nearVal, GLdouble farVal);
```

```c
void glDepthRangef(GLfloat nearVal, GLfloat farVal);
```

## Parameters

**nearVal**

Specifies the mapping of the near clipping plane to window coordinates.
 The initial value is 0.

**farVal**

Specifies the mapping of the far clipping plane to window coordinates.
 The initial value is 1.

## Description

After clipping and division by w,
 depth coordinates range from

$-1$

 to 1,
 corresponding to the near and far clipping planes.
 `glDepthRange` specifies a linear mapping of the normalized depth coordinates
 in this range to window depth coordinates.
 Regardless of the actual depth buffer implementation,
 window coordinate depth values are treated as though they range
 from 0 through 1 (like color components).
 Thus,
 the values accepted by `glDepthRange` are both clamped to this range
 before they are accepted.

The setting of (0,1) maps the near plane to 0 and
 the far plane to 1.
 With this mapping,
 the depth buffer range is fully utilized.

## Notes

It is not necessary that `nearVal` be less than `farVal`.
 Reverse mappings such as

$nearVal=1$
,
 and

$farVal=0$

 are acceptable.

The type of the `nearVal` and
 `farVal` parameters was changed from
 GLclampf to GLfloat for `glDepthRangef`
 and from GLclampd to GLdouble for
 `glDepthRange`. This change is
 transparent to user code and is described in detail on the
 removedTypes
 page.

## Associated Gets

glGet with argument `GL_DEPTH_RANGE`

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glDepthRange | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
glDepthRangef | - | - | - | - | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glDepthFunc,
 glPolygonOffset,
 glViewport,
 removedTypes

## Copyright

Copyright 1991-2006 Silicon Graphics, Inc.
 Copyright 2010-2014 Khronos Group.
 This document is licensed under the SGI Free Software B License.
 For details, see
 https://khronos.org/registry/OpenGL-Refpages/LICENSES/LicenseRef-FreeB.txt.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glDepthFunc](glDepthFunc.md), [glGet](glGet.md), [glPolygonOffset](glPolygonOffset.md), [glViewport](glViewport.md), [removedTypes](removedTypes.md).
