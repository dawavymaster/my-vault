---
title: "glPolygonOffsetClamp"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPolygonOffsetClamp.xml"
license: "SGI-B-2.0"
---

# glPolygonOffsetClamp

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPolygonOffsetClamp.xml). Copyright Copyright 1991-2006 Silicon Graphics, Inc. Copyright 2010-2014 Khronos Group. This document is licensed under the SGI Free Software B License. For details, see https://khronos.org/registry/OpenGL-Refpages/LICENSES/LicenseRef-FreeB.txt .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glPolygonOffsetClamp — 
 set the scale, units and clamp used to calculate depth values

## C Specification

```c
void glPolygonOffsetClamp(GLfloat factor, GLfloat units, GLfloat clamp);
```

## Parameters

**factor**

Specifies a scale factor that is used to create a variable
 depth offset for each polygon. The initial value is 0.

**units**

Is multiplied by an implementation-specific value to
 create a constant depth offset. The initial value is 0.

**clamp**

Used to set a maximum or minimum value for the offset calculation.

## Description

When `GL_POLYGON_OFFSET_FILL`, `GL_POLYGON_OFFSET_LINE`, or
 `GL_POLYGON_OFFSET_POINT` is enabled, each
 fragment's depth value will be offset after it is interpolated
 from the depth values of the appropriate vertices.
 The offset is calculated as follows:

$o={\begin{matrix}factor×DZ+r×units, & clamp=0orNaN \\ min(factor×DZ+r×units,clamp), & clamp>0 \\ max(factor×DZ+r×units,clamp), & clamp<0 \\ \end{matrix}$

 where

$DZ$

 is a measurement of the change in depth relative to the screen
 area of the polygon, and

$r$

 is the smallest value that is guaranteed to
 produce a resolvable offset for a given implementation.
 The offset is added before the depth test is performed and before
 the value is written into the depth buffer.

`glPolygonOffsetClamp` is useful for rendering hidden-line images, for applying decals
 to surfaces, and for rendering solids with highlighted edges.

## Associated Gets

glIsEnabled with argument
 `GL_POLYGON_OFFSET_FILL`,
 `GL_POLYGON_OFFSET_LINE`,
 or `GL_POLYGON_OFFSET_POINT`.

glGet with argument `GL_POLYGON_OFFSET_FACTOR`, 
 `GL_POLYGON_OFFSET_UNITS` or `POLYGON_OFFSET_CLAMP`.

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glPolygonOffsetClamp | - | - | - | - | - | - | - | - | - | - | - | - | ✔
```

## See Also

glPolygonOffset,
 glDepthFunc,
 glEnable,
 glGet,
 glIsEnabled

## Copyright

Copyright 1991-2006 Silicon Graphics, Inc.
 Copyright 2010-2014 Khronos Group.
 This document is licensed under the SGI Free Software B License.
 For details, see
 https://khronos.org/registry/OpenGL-Refpages/LICENSES/LicenseRef-FreeB.txt.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glDepthFunc](glDepthFunc.md), [glEnable](glEnable.md), [glGet](glGet.md), [glIsEnabled](glIsEnabled.md), [glPolygonOffset](glPolygonOffset.md).
