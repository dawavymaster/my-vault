---
title: "glGenRenderbuffers"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenRenderbuffers.xml"
license: "OPUBL-1.0"
---

# glGenRenderbuffers

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenRenderbuffers.xml). Copyright Copyright 2010-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glGenRenderbuffers — 
 generate renderbuffer object names

## C Specification

```c
void glGenRenderbuffers(GLsizei n, GLuint *renderbuffers);
```

## Parameters

**n**

Specifies the number of renderbuffer object names to generate.

**renderbuffers**

Specifies an array in which the generated renderbuffer object names are stored.

## Description

`glGenRenderbuffers` returns `n` renderbuffer object names in `renderbuffers`.
 There is no guarantee that the names form a contiguous set of integers; however, it is guaranteed that none of the returned names
 was in use immediately before the call to `glGenRenderbuffers`.

Renderbuffer object names returned by a call to `glGenRenderbuffers` are not returned by subsequent calls, unless
 they are first deleted with glDeleteRenderbuffers.

The names returned in `renderbuffers` are marked as used, for the purposes of `glGenRenderbuffers` only,
 but they acquire state and type only when they are first bound.

## Errors

`GL_INVALID_VALUE` is generated if `n` is negative.

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glGenRenderbuffers | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glFramebufferRenderbuffer,
 glDeleteRenderbuffers

## Copyright

Copyright 2010-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glDeleteRenderbuffers](glDeleteRenderbuffers.md), [glFramebufferRenderbuffer](glFramebufferRenderbuffer.md).
