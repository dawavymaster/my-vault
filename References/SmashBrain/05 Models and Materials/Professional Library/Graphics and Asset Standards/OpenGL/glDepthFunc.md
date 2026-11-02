---
title: "glDepthFunc"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDepthFunc.xml"
license: "SGI-B-2.0"
---

# glDepthFunc

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDepthFunc.xml). Copyright Copyright 1991-2006 Silicon Graphics, Inc. Copyright 2010-2014 Khronos Group. This document is licensed under the SGI Free Software B License. For details, see https://khronos.org/registry/OpenGL-Refpages/LICENSES/LicenseRef-FreeB.txt .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glDepthFunc — 
 specify the value used for depth buffer comparisons

## C Specification

```c
void glDepthFunc(GLenum func);
```

## Parameters

**func**

Specifies the depth comparison function.
 Symbolic constants
 `GL_NEVER`,
 `GL_LESS`,
 `GL_EQUAL`,
 `GL_LEQUAL`,
 `GL_GREATER`,
 `GL_NOTEQUAL`,
 `GL_GEQUAL`, and
 `GL_ALWAYS` are accepted.
 The initial value is `GL_LESS`.

## Description

`glDepthFunc` specifies the function used to compare each incoming pixel depth value
 with the depth value present in the depth buffer.
 The comparison is performed only if depth testing is enabled.
 (See glEnable and `glDisable` of `GL_DEPTH_TEST`.)

`func` specifies the conditions under which the pixel will be drawn.
 The comparison functions are as follows:

**GL_NEVER**

Never passes.

**GL_LESS**

Passes if the incoming depth value is less than the stored depth value.

**GL_EQUAL**

Passes if the incoming depth value is equal to the stored depth value.

**GL_LEQUAL**

Passes if the incoming depth value is less than or equal to
 the stored depth value.

**GL_GREATER**

Passes if the incoming depth value is greater than the stored depth value.

**GL_NOTEQUAL**

Passes if the incoming depth value is not equal to the stored depth value.

**GL_GEQUAL**

Passes if the incoming depth value is greater than or equal to
 the stored depth value.

**GL_ALWAYS**

Always passes.

The initial value of `func` is `GL_LESS`.
 Initially, depth testing is disabled. If depth testing is disabled or if no
 depth buffer exists, it is as if the depth test always passes.

## Notes

Even if the depth buffer exists and the depth mask is non-zero, the
 depth buffer is not updated if the depth test is disabled. In order to
 unconditionally write to the depth buffer, the depth test should be enabled
 and set to `GL_ALWAYS`.

## Errors

`GL_INVALID_ENUM` is generated if `func` is not an accepted value.

## Associated Gets

glGet with argument `GL_DEPTH_FUNC`

glIsEnabled with argument `GL_DEPTH_TEST`

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glDepthFunc | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glDepthRange,
 glEnable,
 glPolygonOffset

## Copyright

Copyright 1991-2006 Silicon Graphics, Inc.
 Copyright 2010-2014 Khronos Group.
 This document is licensed under the SGI Free Software B License.
 For details, see
 https://khronos.org/registry/OpenGL-Refpages/LICENSES/LicenseRef-FreeB.txt.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glDepthRange](glDepthRange.md), [glEnable](glEnable.md), [glGet](glGet.md), [glIsEnabled](glIsEnabled.md), [glPolygonOffset](glPolygonOffset.md).
