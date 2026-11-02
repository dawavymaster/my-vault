---
title: "glGenTextures"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenTextures.xml"
license: "SGI-B-2.0"
---

# glGenTextures

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenTextures.xml). Copyright Copyright 1991-2006 Silicon Graphics, Inc. Copyright 2010-2014 Khronos Group. This document is licensed under the SGI Free Software B License. For details, see https://khronos.org/registry/OpenGL-Refpages/LICENSES/LicenseRef-FreeB.txt .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glGenTextures — 
 generate texture names

## C Specification

```c
void glGenTextures(GLsizei n, GLuint * textures);
```

## Parameters

**n**

Specifies the number of texture names to be generated.

**textures**

Specifies an array in which the generated texture names are stored.

## Description

`glGenTextures` returns `n` texture names in `textures`.
 There is no guarantee that the names form a contiguous set of integers;
 however, it is guaranteed that none of the returned names was in use
 immediately before the call to `glGenTextures`.

The generated textures have no dimensionality; they assume the dimensionality
 of the texture target to which they are first bound
 (see glBindTexture).

Texture names returned by a call to `glGenTextures` are not returned by
 subsequent calls, unless they are first deleted with
 glDeleteTextures.

## Errors

`GL_INVALID_VALUE` is generated if `n` is negative.

## Associated Gets

glIsTexture

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glGenTextures | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glBindTexture,
 glCopyTexImage1D,
 glCopyTexImage2D,
 glDeleteTextures,
 glGet,
 glGetTexParameter,
 glTexImage1D,
 glTexImage2D,
 glTexImage3D,
 glTexParameter

## Copyright

Copyright 1991-2006 Silicon Graphics, Inc.
 Copyright 2010-2014 Khronos Group.
 This document is licensed under the SGI Free Software B License.
 For details, see
 https://khronos.org/registry/OpenGL-Refpages/LICENSES/LicenseRef-FreeB.txt.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glBindTexture](glBindTexture.md), [glCopyTexImage1D](glCopyTexImage1D.md), [glCopyTexImage2D](glCopyTexImage2D.md), [glDeleteTextures](glDeleteTextures.md), [glGet](glGet.md), [glGetTexParameter](glGetTexParameter.md), [glTexImage1D](glTexImage1D.md), [glTexImage2D](glTexImage2D.md), [glTexImage3D](glTexImage3D.md), [glTexParameter](glTexParameter.md).
