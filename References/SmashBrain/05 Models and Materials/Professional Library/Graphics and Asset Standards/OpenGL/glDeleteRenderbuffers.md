---
title: "glDeleteRenderbuffers"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteRenderbuffers.xml"
license: "OPUBL-1.0"
---

# glDeleteRenderbuffers

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteRenderbuffers.xml). Copyright Copyright 2010-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glDeleteRenderbuffers — 
 delete renderbuffer objects

## C Specification

```c
void glDeleteRenderbuffers(GLsizei n, GLuint *renderbuffers);
```

## Parameters

**n**

Specifies the number of renderbuffer objects to be deleted.

**renderbuffers**

A pointer to an array containing `n` renderbuffer objects to be deleted.

## Description

`glDeleteRenderbuffers` deletes the `n` renderbuffer objects whose names are stored in
 the array addressed by `renderbuffers`. The name zero is reserved by the GL and is silently ignored, should it
 occur in `renderbuffers`, as are other unused names. Once a renderbuffer object is deleted, its name is again
 unused and it has no contents. If a renderbuffer that is currently bound to the target `GL_RENDERBUFFER`
 is deleted, it is as though glBindRenderbuffer
 had been executed with a `target` of `GL_RENDERBUFFER` and a `name` of zero.

If a renderbuffer object is attached to one or more attachment points in the currently bound framebuffer, then it as if
 glFramebufferRenderbuffer had been called, with a `renderbuffer`
 of zero for each attachment point to which this image was attached in the currently bound framebuffer. In other words,
 this renderbuffer object is first detached from all attachment ponits in the currently bound framebuffer. Note that the renderbuffer
 image is specifically not detached from any non-bound framebuffers.

## Errors

`GL_INVALID_VALUE` is generated if `n` is negative.

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glDeleteRenderbuffers | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glGenRenderbuffers,
 glFramebufferRenderbuffer,
 glRenderbufferStorage,
 glRenderbufferStorageMultisample

## Copyright

Copyright 2010-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glFramebufferRenderbuffer](glFramebufferRenderbuffer.md), [glGenRenderbuffers](glGenRenderbuffers.md), [glRenderbufferStorage](glRenderbufferStorage.md), [glRenderbufferStorageMultisample](glRenderbufferStorageMultisample.md).
