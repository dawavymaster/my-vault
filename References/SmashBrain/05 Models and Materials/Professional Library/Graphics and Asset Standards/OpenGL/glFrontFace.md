---
title: "glFrontFace"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFrontFace.xml"
license: "SGI-B-2.0"
---

# glFrontFace

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFrontFace.xml). Copyright Copyright 1991-2006 Silicon Graphics, Inc. Copyright 2010-2014 Khronos Group. This document is licensed under the SGI Free Software B License. For details, see https://khronos.org/registry/OpenGL-Refpages/LICENSES/LicenseRef-FreeB.txt .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glFrontFace — 
 define front- and back-facing polygons

## C Specification

```c
void glFrontFace(GLenum mode);
```

## Parameters

**mode**

Specifies the orientation of front-facing polygons.
 `GL_CW` and `GL_CCW` are accepted.
 The initial value is `GL_CCW`.

## Description

In a scene composed entirely of opaque closed surfaces,
 back-facing polygons are never visible.
 Eliminating these invisible polygons has the obvious benefit
 of speeding up the rendering of the image.
 To enable and disable elimination of back-facing polygons, call glEnable
 and `glDisable` with argument `GL_CULL_FACE`.

The projection of a polygon to window coordinates is said to have
 clockwise winding if an imaginary object following the path
 from its first vertex,
 its second vertex,
 and so on,
 to its last vertex,
 and finally back to its first vertex,
 moves in a clockwise direction about the interior of the polygon.
 The polygon's winding is said to be counterclockwise if the imaginary
 object following the same path moves in a counterclockwise direction
 about the interior of the polygon.
 `glFrontFace` specifies whether polygons with clockwise winding in window coordinates,
 or counterclockwise winding in window coordinates,
 are taken to be front-facing.
 Passing `GL_CCW` to `mode` selects counterclockwise polygons as
 front-facing;
 `GL_CW` selects clockwise polygons as front-facing.
 By default, counterclockwise polygons are taken to be front-facing.

## Errors

`GL_INVALID_ENUM` is generated if `mode` is not an accepted value.

## Associated Gets

glGet with argument `GL_FRONT_FACE`

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glFrontFace | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glCullFace,

## Copyright

Copyright 1991-2006 Silicon Graphics, Inc.
 Copyright 2010-2014 Khronos Group.
 This document is licensed under the SGI Free Software B License.
 For details, see
 https://khronos.org/registry/OpenGL-Refpages/LICENSES/LicenseRef-FreeB.txt.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glCullFace](glCullFace.md), [glEnable](glEnable.md), [glGet](glGet.md).
