---
title: "glColorMask"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glColorMask.xml"
license: "SGI-B-2.0"
---

# glColorMask

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glColorMask.xml). Copyright Copyright 1991-2006 Silicon Graphics, Inc. Copyright 2010-2014 Khronos Group. This document is licensed under the SGI Free Software B License. For details, see https://khronos.org/registry/OpenGL-Refpages/LICENSES/LicenseRef-FreeB.txt .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glColorMask, glColorMaski — 
 enable and disable writing of frame buffer color components

## C Specification

```c
void glColorMask(GLboolean red, GLboolean green, GLboolean blue, GLboolean alpha);
```

```c
void glColorMaski(GLuint buf, GLboolean red, GLboolean green, GLboolean blue, GLboolean alpha);
```

## Parameters

**buf**

For `glColorMaski`, specifies the index of the
 draw buffer whose color mask to set.

**red**

**green**

**blue**

**alpha**

Specify whether red, green, blue, and alpha are to be written
 into the frame buffer.
 The initial values are all `GL_TRUE`,
 indicating that the color components are written.

## Description

`glColorMask` and `glColorMaski` specify whether the individual color components in the frame buffer
 can or cannot be written. `glColorMaski` sets the mask for a specific draw buffer, whereas
 `glColorMask` sets the mask for all draw buffers.
 If `red` is `GL_FALSE`,
 for example,
 no change is made to the red component of any pixel in any of the
 color buffers,
 regardless of the drawing operation attempted.

Changes to individual bits of components cannot be controlled.
 Rather,
 changes are either enabled or disabled for entire color components.

## Associated Gets

glGet with argument `GL_COLOR_WRITEMASK`

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glColorMask | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
glColorMaski | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glClear,
 glDepthMask,
 glStencilMask

## Copyright

Copyright 1991-2006 Silicon Graphics, Inc.
 Copyright 2010-2014 Khronos Group.
 This document is licensed under the SGI
 Free Software B License. For details, see
 https://khronos.org/registry/OpenGL-Refpages/LICENSES/LicenseRef-FreeB.txt.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glClear](glClear.md), [glGet](glGet.md), [glStencilMask](glStencilMask.md).
