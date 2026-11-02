---
title: "glBindSampler"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindSampler.xml"
license: "OPUBL-1.0"
---

# glBindSampler

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindSampler.xml). Copyright Copyright 2010-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glBindSampler — 
 bind a named sampler to a texturing target

## C Specification

```c
void glBindSampler(GLuint unit, GLuint sampler);
```

## Parameters

**unit**

Specifies the index of the texture unit to which the sampler is bound.

**sampler**

Specifies the name of a sampler.

## Description

`glBindSampler` binds `sampler` to the texture unit at index `unit`.
 `sampler` must be zero or the name of a sampler object previously returned from a call to
 glGenSamplers. `unit` must be less than the value
 of `GL_MAX_COMBINED_TEXTURE_IMAGE_UNITS`.

When a sampler object is bound to a texture unit, its state supersedes that of
 the texture object bound to that texture unit. If the sampler name zero is bound to
 a texture unit, the currently bound texture's sampler state becomes active. A single
 sampler object may be bound to multiple texture units simultaneously.

## Notes

`glBindSampler` is available only if the GL version is 3.3 or higher.

## Errors

`GL_INVALID_VALUE` is generated if `unit` is greater than or equal to the value of
 `GL_MAX_COMBINED_TEXTURE_IMAGE_UNITS`.

`GL_INVALID_OPERATION` is generated if `sampler` is not zero or a name previously
 returned from a call to glGenSamplers, or if such a name has
 been deleted by a call to glDeleteSamplers.

## Associated Gets

glGet with argument `GL_SAMPLER_BINDING`

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glBindSampler | - | - | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glGenSamplers,
 glDeleteSamplers,
 glGet,
 glSamplerParameter,
 glGetSamplerParameter,
 glGenTextures,
 glBindTexture,
 glDeleteTextures

## Copyright

Copyright 2010-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glBindTexture](glBindTexture.md), [glDeleteSamplers](glDeleteSamplers.md), [glDeleteTextures](glDeleteTextures.md), [glGenSamplers](glGenSamplers.md), [glGenTextures](glGenTextures.md), [glGet](glGet.md), [glGetSamplerParameter](glGetSamplerParameter.md), [glSamplerParameter](glSamplerParameter.md).
