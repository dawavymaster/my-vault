---
title: "glViewport"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewport.xml"
license: "SGI-B-2.0"
---

# glViewport

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewport.xml). Copyright Copyright 1991-2006 Silicon Graphics, Inc. Copyright 2010-2014 Khronos Group. This document is licensed under the SGI Free Software B License. For details, see https://khronos.org/registry/OpenGL-Refpages/LICENSES/LicenseRef-FreeB.txt .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glViewport — 
 set the viewport

## C Specification

```c
void glViewport(GLint x, GLint y, GLsizei width, GLsizei height);
```

## Parameters

**x**

**y**

Specify the lower left corner of the viewport rectangle,
 in pixels. The initial value is (0,0).

**width**

**height**

Specify the width and height
 of the viewport.
 When a GL context is first attached to a window,
 `width` and `height` are set to the dimensions of that
 window.

## Description

`glViewport` specifies the affine transformation of

$x$

 and

$y$

 from
 normalized device coordinates to window coordinates.
 Let

$(x_{nd},y_{nd})$

 be normalized device coordinates.
 Then the window coordinates

$(x_{w},y_{w})$

 are computed as follows:

$x_{w}=(x_{nd}+1)⁢(\frac{width}{2})+x$

$y_{w}=(y_{nd}+1)⁢(\frac{height}{2})+y$

Viewport width and height are silently clamped
 to a range that depends on the implementation.
 To query this range, call glGet with argument
 `GL_MAX_VIEWPORT_DIMS`.

## Errors

`GL_INVALID_VALUE` is generated if either `width` or `height` is negative.

## Associated Gets

glGet with argument `GL_VIEWPORT`

glGet with argument `GL_MAX_VIEWPORT_DIMS`

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glViewport | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glDepthRange

## Copyright

Copyright 1991-2006 Silicon Graphics, Inc.
 Copyright 2010-2014 Khronos Group.
 This document is licensed under the SGI Free Software B License.
 For details, see
 https://khronos.org/registry/OpenGL-Refpages/LICENSES/LicenseRef-FreeB.txt.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glDepthRange](glDepthRange.md), [glGet](glGet.md).
