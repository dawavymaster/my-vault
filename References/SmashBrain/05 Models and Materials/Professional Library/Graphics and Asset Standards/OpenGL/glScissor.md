---
title: "glScissor"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glScissor.xml"
license: "SGI-B-2.0"
---

# glScissor

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glScissor.xml). Copyright Copyright 1991-2006 Silicon Graphics, Inc. Copyright 2010-2014 Khronos Group. This document is licensed under the SGI Free Software B License. For details, see https://khronos.org/registry/OpenGL-Refpages/LICENSES/LicenseRef-FreeB.txt .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glScissor — 
 define the scissor box

## C Specification

```c
void glScissor(GLint x, GLint y, GLsizei width, GLsizei height);
```

## Parameters

**x**

**y**

Specify the lower left corner of the scissor box.
 Initially (0, 0).

**width**

**height**

Specify the width and height of the scissor box.
 When a GL context is first attached to a window,
 `width` and `height` are set to the dimensions of that
 window.

## Description

`glScissor` defines a rectangle, called the scissor box,
 in window coordinates.
 The first two arguments,
 `x` and `y`,
 specify the lower left corner of the box.
 `width` and `height` specify the width and height of the box.

To enable and disable the scissor test, call
 glEnable and `glDisable` with argument
 `GL_SCISSOR_TEST`. The test is initially disabled.
 While the test is enabled, only pixels that lie within the scissor box
 can be modified by drawing commands.
 Window coordinates have integer values at the shared corners of
 frame buffer pixels.
 `glScissor(0,0,1,1)` allows modification of only the lower left
 pixel in the window, and `glScissor(0,0,0,0)` doesn't allow
 modification of any pixels in the window.

When the scissor test is disabled,
 it is as though the scissor box includes the entire window.

## Errors

`GL_INVALID_VALUE` is generated if either `width` or `height` is negative.

## Associated Gets

glGet with argument `GL_SCISSOR_BOX`

glIsEnabled with argument `GL_SCISSOR_TEST`

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glScissor | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glEnable,
 glViewport

## Copyright

Copyright 1991-2006 Silicon Graphics, Inc.
 Copyright 2010-2014 Khronos Group.
 This document is licensed under the SGI Free Software B License.
 For details, see
 https://khronos.org/registry/OpenGL-Refpages/LICENSES/LicenseRef-FreeB.txt.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glEnable](glEnable.md), [glGet](glGet.md), [glIsEnabled](glIsEnabled.md), [glViewport](glViewport.md).
