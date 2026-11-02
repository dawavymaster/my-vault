---
title: "glDeleteSamplers"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteSamplers.xml"
license: "OPUBL-1.0"
---

# glDeleteSamplers

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteSamplers.xml). Copyright Copyright 2010-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glDeleteSamplers — 
 delete named sampler objects

## C Specification

```c
void glDeleteSamplers(GLsizei n, const GLuint * samplers);
```

## Parameters

**n**

Specifies the number of sampler objects to be deleted.

**samplers**

Specifies an array of sampler objects to be deleted.

## Description

`glDeleteSamplers` deletes `n` sampler objects named by the elements of the array `samplers`.
 After a sampler object is deleted, its name is again unused. If a sampler object that is currently bound to a sampler unit is deleted, it is as
 though glBindSampler is called with unit set to the unit the sampler is bound to and
 sampler zero. Unused names in samplers are silently ignored, as is the reserved name zero.

## Notes

`glDeleteSamplers` is available only if the GL version is 3.3 or higher.

## Errors

`GL_INVALID_VALUE` is generated if `n` is negative.

## Associated Gets

glIsSampler

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glDeleteSamplers | - | - | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glGenSamplers,
 glBindSampler,
 glDeleteSamplers,
 glIsSampler

## Copyright

Copyright 2010-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glBindSampler](glBindSampler.md), [glGenSamplers](glGenSamplers.md).
