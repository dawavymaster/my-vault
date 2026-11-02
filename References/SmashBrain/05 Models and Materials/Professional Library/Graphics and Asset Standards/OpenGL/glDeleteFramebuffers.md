---
title: "glDeleteFramebuffers"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteFramebuffers.xml"
license: "OPUBL-1.0"
---

# glDeleteFramebuffers

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteFramebuffers.xml). Copyright Copyright 2010-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glDeleteFramebuffers — 
 delete framebuffer objects

## C Specification

```c
void glDeleteFramebuffers(GLsizei n, GLuint *framebuffers);
```

## Parameters

**n**

Specifies the number of framebuffer objects to be deleted.

**framebuffers**

A pointer to an array containing `n` framebuffer objects to be deleted.

## Description

`glDeleteFramebuffers` deletes the `n` framebuffer objects whose names are stored in
 the array addressed by `framebuffers`. The name zero is reserved by the GL and is silently ignored, should it
 occur in `framebuffers`, as are other unused names. Once a framebuffer object is deleted, its name is again
 unused and it has no attachments. If a framebuffer that is currently bound to one or more of the targets `GL_DRAW_FRAMEBUFFER`
 or `GL_READ_FRAMEBUFFER` is deleted, it is as though glBindFramebuffer
 had been executed with the corresponding `target` and `framebuffer` zero.

## Errors

`GL_INVALID_VALUE` is generated if `n` is negative.

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glDeleteFramebuffers | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glGenFramebuffers,
 glBindFramebuffer,
 glCheckFramebufferStatus

## Copyright

Copyright 2010-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glBindFramebuffer](glBindFramebuffer.md), [glCheckFramebufferStatus](glCheckFramebufferStatus.md), [glGenFramebuffers](glGenFramebuffers.md).
