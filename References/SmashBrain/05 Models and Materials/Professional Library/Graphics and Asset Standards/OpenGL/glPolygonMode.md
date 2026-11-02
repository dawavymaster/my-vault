---
title: "glPolygonMode"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPolygonMode.xml"
license: "SGI-B-2.0"
---

# glPolygonMode

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPolygonMode.xml). Copyright Copyright 1991-2006 Silicon Graphics, Inc. Copyright 2010-2014 Khronos Group. This document is licensed under the SGI Free Software B License. For details, see https://khronos.org/registry/OpenGL-Refpages/LICENSES/LicenseRef-FreeB.txt .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glPolygonMode — 
 select a polygon rasterization mode

## C Specification

```c
void glPolygonMode(GLenum face, GLenum mode);
```

## Parameters

**face**

Specifies the polygons that `mode` applies to.
 Must be `GL_FRONT_AND_BACK` for front- and back-facing polygons.

**mode**

Specifies how polygons will be rasterized.
 Accepted values are
 `GL_POINT`,
 `GL_LINE`, and
 `GL_FILL`.
 The initial value is `GL_FILL` for both front- and back-facing polygons.

## Description

`glPolygonMode` controls the interpretation of polygons for rasterization.
 `face` describes which polygons `mode` applies to:
 both front and back-facing polygons (`GL_FRONT_AND_BACK`).
 The polygon mode affects only the final rasterization of polygons.
 In particular,
 a polygon's vertices are lit and
 the polygon is clipped and possibly culled before these modes are applied.

Three modes are defined and can be specified in `mode`:

**GL_POINT**

Polygon vertices that are marked as the start of a boundary edge
 are drawn as points.
 Point attributes such as
 `GL_POINT_SIZE` and
 `GL_POINT_SMOOTH` control
 the rasterization of the points.
 Polygon rasterization attributes other than `GL_POLYGON_MODE` have no effect.

**GL_LINE**

Boundary edges of the polygon are drawn as line segments.
 Line attributes such as
 `GL_LINE_WIDTH` and
 `GL_LINE_SMOOTH` control
 the rasterization of the lines.
 Polygon rasterization attributes other than `GL_POLYGON_MODE` have no effect.

**GL_FILL**

The interior of the polygon is filled.
 Polygon attributes such as `GL_POLYGON_SMOOTH` control the rasterization of the polygon.

## Examples

To draw a surface with outlined polygons,
 call

```text
glPolygonMode(GL_FRONT_AND_BACK, GL_LINE);
```

## Notes

Vertices are marked as boundary or nonboundary with an edge flag.
 Edge flags are generated internally by the GL when it decomposes
 triangle stips and fans.

## Errors

`GL_INVALID_ENUM` is generated if either `face` or `mode` is not
 an accepted value.

## Associated Gets

glGet with argument `GL_POLYGON_MODE`

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glPolygonMode | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glLineWidth,
 glPointSize

## Copyright

Copyright 1991-2006 Silicon Graphics, Inc.
 Copyright 2010-2014 Khronos Group.
 This document is licensed under the SGI Free Software B License.
 For details, see
 https://khronos.org/registry/OpenGL-Refpages/LICENSES/LicenseRef-FreeB.txt.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glGet](glGet.md), [glLineWidth](glLineWidth.md).
