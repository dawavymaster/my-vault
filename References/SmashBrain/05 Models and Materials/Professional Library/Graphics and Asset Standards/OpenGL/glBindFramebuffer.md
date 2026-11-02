---
title: "glBindFramebuffer"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindFramebuffer.xml"
license: "OPUBL-1.0"
---

# glBindFramebuffer

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindFramebuffer.xml). Copyright Copyright 2010-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glBindFramebuffer — 
 bind a framebuffer to a framebuffer target

## C Specification

```c
void glBindFramebuffer(GLenum target, GLuint framebuffer);
```

## Parameters

**target**

Specifies the framebuffer target of the binding operation.

**framebuffer**

Specifies the name of the framebuffer object to bind.

## Description

`glBindFramebuffer` binds the framebuffer object with name `framebuffer` to the framebuffer target specified
 by `target`. `target` must be either `GL_DRAW_FRAMEBUFFER`,
 `GL_READ_FRAMEBUFFER` or `GL_FRAMEBUFFER`. If a framebuffer object is bound to
 `GL_DRAW_FRAMEBUFFER` or `GL_READ_FRAMEBUFFER`, it becomes the target for
 rendering or readback operations, respectively, until it is deleted or another framebuffer is bound to the corresponding bind point.
 Calling `glBindFramebuffer` with `target` set to `GL_FRAMEBUFFER` binds
 `framebuffer` to both the read and draw framebuffer targets. `framebuffer` is the name of a framebuffer
 object previously returned from a call to glGenFramebuffers, or zero to break the existing
 binding of a framebuffer object to `target`.

## Errors

`GL_INVALID_ENUM` is generated if `target` is not `GL_DRAW_FRAMEBUFFER`,
 `GL_READ_FRAMEBUFFER` or `GL_FRAMEBUFFER`.

`GL_INVALID_OPERATION` is generated if `framebuffer` is not zero or the name of a framebuffer
 previously returned from a call to glGenFramebuffers.

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glBindFramebuffer | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glGenFramebuffers,
 glFramebufferRenderbuffer,
 glFramebufferTexture,
 `glFramebufferTexture1D`,
 `glFramebufferTexture2D`,
 `glFramebufferTexture3D`,
 glFramebufferTextureLayer,
 glDeleteFramebuffers,
 glIsFramebuffer

## Copyright

Copyright 2010-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glDeleteFramebuffers](glDeleteFramebuffers.md), [glFramebufferRenderbuffer](glFramebufferRenderbuffer.md), [glFramebufferTexture](glFramebufferTexture.md), [glFramebufferTextureLayer](glFramebufferTextureLayer.md), [glGenFramebuffers](glGenFramebuffers.md).
