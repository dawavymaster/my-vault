---
title: "glDeleteTextures"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/es3/glDeleteTextures.xml"
license: "SGI-B-2.0"
---

# glDeleteTextures

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/es3/glDeleteTextures.xml). Copyright Copyright 1991-2006 Silicon Graphics, Inc. Copyright 2010-2015 Khronos Group. This document is licensed under the SGI Free Software B License. For details, see https://khronos.org/registry/OpenGL-Refpages/LICENSES/LicenseRef-FreeB.txt .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glDeleteTextures — 
 delete named textures

## C Specification

```c
void glDeleteTextures(GLsizei n, const GLuint * textures);
```

## Parameters

**n**

Specifies the number of textures to be deleted.

**textures**

Specifies an array of textures to be deleted.

## Description

`glDeleteTextures` deletes `n` textures named by the elements of the array `textures`.
 After a texture is deleted, it has no contents or dimensionality,
 and its name is again unused.
 If a texture that is currently bound is deleted, the binding reverts
 to 0 (the default texture).

Unused names in `textures` that have been marked as used for the purposes of
 glGenTextures are marked as unused again.
 `glDeleteTextures` silently ignores 0's and names that do not correspond to
 existing textures.

## Errors

`GL_INVALID_VALUE` is generated if `n` is negative.

## Associated Gets

glIsTexture

## API Version Support

```text
 | OpenGL ES API Version
Function Name | 2.0 | 3.0 | 3.1 | 3.2
glDeleteTextures | ✔ | ✔ | ✔ | ✔
```

## See Also

glBindTexture,
 glCopyTexImage2D,
 glGenTextures,
 glGet,
 glGetTexParameter,
 glTexImage2D,
 glTexStorage2D,
 glTexImage3D,
 glTexStorage3D,
 glTexParameter

## Copyright

Copyright 1991-2006 Silicon Graphics, Inc.
 Copyright 2010-2015 Khronos Group.
 This document is licensed under the SGI Free Software B License.
 For details, see
 https://khronos.org/registry/OpenGL-Refpages/LICENSES/LicenseRef-FreeB.txt.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glBindTexture](glBindTexture.md), [glCopyTexImage2D](glCopyTexImage2D.md), [glGenTextures](glGenTextures.md), [glGet](glGet.md), [glGetTexParameter](glGetTexParameter.md), [glTexImage2D](glTexImage2D.md), [glTexImage3D](glTexImage3D.md), [glTexParameter](glTexParameter.md), [glTexStorage2D](glTexStorage2D.md), [glTexStorage3D](glTexStorage3D.md).
