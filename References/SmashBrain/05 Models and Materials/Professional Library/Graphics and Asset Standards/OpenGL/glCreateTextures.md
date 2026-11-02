---
title: "glCreateTextures"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateTextures.xml"
license: "OPUBL-1.0"
---

# glCreateTextures

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateTextures.xml). Copyright Copyright 2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glCreateTextures — 
 create texture objects

## C Specification

```c
void glCreateTextures(GLenum target, GLsizei n, GLuint *textures);
```

## Parameters

**target**

Specifies the effective texture target
 of each created texture.

**n**

Number of texture objects to create.

**textures**

Specifies an array in which names of the new texture
 objects are stored.

## Description

`glCreateTextures`
 returns `n` previously unused texture names
 in `textures`, each representing a new
 texture object of the dimensionality and type specified by
 `target` and initialized to the default values
 for that texture type.

`target` must be one of
 `GL_TEXTURE_1D`,
 `GL_TEXTURE_2D`,
 `GL_TEXTURE_3D`,
 `GL_TEXTURE_1D_ARRAY`,
 `GL_TEXTURE_2D_ARRAY`,
 `GL_TEXTURE_RECTANGLE`,
 `GL_TEXTURE_CUBE_MAP`,
 `GL_TEXTURE_CUBE_MAP_ARRAY`,
 `GL_TEXTURE_BUFFER`,
 `GL_TEXTURE_2D_MULTISAMPLE` or
 `GL_TEXTURE_2D_MULTISAMPLE_ARRAY`.

## Errors

`GL_INVALID_ENUM` is generated if
 `target` is not one of the allowable
 values.

`GL_INVALID_VALUE` is generated if
 `n` is negative.

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glCreateTextures | - | - | - | - | - | - | - | - | - | - | - | ✔ | ✔
```

## See Also

glBindTexture,
 glDeleteTextures,
 glGenTextures,
 glGet,
 glGetTexParameter,
 glIsTexture,
 glTexBuffer,
 glTexImage1D,
 glTexImage2D,
 glTexImage2DMultisample,
 glTexImage3D,
 glTexImage3DMultisample,
 glTexParameter

## Copyright

Copyright 2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glBindTexture](glBindTexture.md), [glDeleteTextures](glDeleteTextures.md), [glGenTextures](glGenTextures.md), [glGet](glGet.md), [glGetTexParameter](glGetTexParameter.md), [glTexBuffer](glTexBuffer.md), [glTexImage1D](glTexImage1D.md), [glTexImage2D](glTexImage2D.md), [glTexImage2DMultisample](glTexImage2DMultisample.md), [glTexImage3D](glTexImage3D.md), [glTexImage3DMultisample](glTexImage3DMultisample.md), [glTexParameter](glTexParameter.md).
