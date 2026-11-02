---
title: "glSampleMaski"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSampleMaski.xml"
license: "OPUBL-1.0"
---

# glSampleMaski

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glSampleMaski.xml). Copyright Copyright 2010-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glSampleMaski — 
 set the value of a sub-word of the sample mask

## C Specification

```c
void glSampleMaski(GLuint maskNumber, GLbitfield mask);
```

## Parameters

**maskNumber**

Specifies which 32-bit sub-word of the sample mask to update.

**mask**

Specifies the new value of the mask sub-word.

## Description

`glSampleMaski` sets one 32-bit sub-word of the multi-word sample mask, `GL_SAMPLE_MASK_VALUE`.

`maskIndex` specifies which 32-bit sub-word of the sample mask to update, and `mask` specifies
 the new value to use for that sub-word. `maskIndex` must be less than the value of
 `GL_MAX_SAMPLE_MASK_WORDS`. Bit B of mask word M corresponds to sample
 32 x M + B.

## Notes

`glSampleMaski` is available only if the GL version is 3.2 or greater, or if the `ARB_texture_multisample`
 extension is supported.

## Errors

`GL_INVALID_VALUE` is generated if `maskIndex` is greater than or equal to the value
 of `GL_MAX_SAMPLE_MASK_WORDS`.

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glSampleMaski | - | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glGenRenderbuffers,
 glBindRenderbuffer,
 glRenderbufferStorageMultisample,
 glFramebufferRenderbuffer,
 glDeleteRenderbuffers

## Copyright

Copyright 2010-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glDeleteRenderbuffers](glDeleteRenderbuffers.md), [glFramebufferRenderbuffer](glFramebufferRenderbuffer.md), [glGenRenderbuffers](glGenRenderbuffers.md), [glRenderbufferStorageMultisample](glRenderbufferStorageMultisample.md).
