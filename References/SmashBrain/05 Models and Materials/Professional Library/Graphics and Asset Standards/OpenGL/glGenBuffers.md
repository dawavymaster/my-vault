---
title: "glGenBuffers"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenBuffers.xml"
license: "OPUBL-1.0"
---

# glGenBuffers

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenBuffers.xml). Copyright Copyright 2005 Addison-Wesley. Copyright 2010-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glGenBuffers — 
 generate buffer object names

## C Specification

```c
void glGenBuffers(GLsizei n, GLuint * buffers);
```

## Parameters

**n**

Specifies the number of buffer object names to be generated.

**buffers**

Specifies an array in which the generated buffer object names are stored.

## Description

`glGenBuffers` returns `n` buffer object names in `buffers`.
 There is no guarantee that the names form a contiguous set of integers;
 however, it is guaranteed that none of the returned names was in use
 immediately before the call to `glGenBuffers`.

Buffer object names returned by a call to `glGenBuffers` are not returned by
 subsequent calls, unless they are first deleted with
 glDeleteBuffers.

No buffer objects are associated with the returned buffer object names until they are first bound by calling
 glBindBuffer.

## Errors

`GL_INVALID_VALUE` is generated if `n` is negative.

## Associated Gets

glIsBuffer

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glGenBuffers | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glBindBuffer,
 glDeleteBuffers,
 glGet

## Copyright

Copyright 2005 Addison-Wesley.
 Copyright 2010-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glBindBuffer](glBindBuffer.md), [glDeleteBuffers](glDeleteBuffers.md), [glGet](glGet.md).
