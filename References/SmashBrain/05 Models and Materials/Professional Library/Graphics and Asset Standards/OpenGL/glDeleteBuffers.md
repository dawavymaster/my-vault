---
title: "glDeleteBuffers"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/es3/glDeleteBuffers.xml"
license: "OPUBL-1.0"
---

# glDeleteBuffers

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/es3/glDeleteBuffers.xml). Copyright Copyright 2005 Addison-Wesley. Copyright 2010-2015 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glDeleteBuffers — 
 delete named buffer objects

## C Specification

```c
void glDeleteBuffers(GLsizei n, const GLuint * buffers);
```

## Parameters

**n**

Specifies the number of buffer objects to be deleted.

**buffers**

Specifies an array of buffer objects to be deleted.

## Description

`glDeleteBuffers` deletes `n` buffer objects named by the elements of the array `buffers`.
 After a buffer object is deleted it has no contents, and its name is again unused. Unused names in
 `buffers` that have been marked as used for the purposes of
 glGenBuffers are marked as unused again.
 Unused names in buffers are silently ignored, as is the value zero. If a buffer object is deleted while it is bound,
 all bindings to that object in the current context are reset to zero. Bindings to that buffer in other contexts are not affected.

`glDeleteBuffers` silently ignores 0's and names that do not correspond to
 existing buffer objects.

## Errors

`GL_INVALID_VALUE` is generated if `n` is negative.

## Associated Gets

glIsBuffer

## API Version Support

```text
 | OpenGL ES API Version
Function Name | 2.0 | 3.0 | 3.1 | 3.2
glDeleteBuffers | ✔ | ✔ | ✔ | ✔
```

## See Also

glBindBuffer,
 glGenBuffers,
 glGet

## Copyright

Copyright 2005 Addison-Wesley.
 Copyright 2010-2015 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glBindBuffer](glBindBuffer.md), [glGenBuffers](glGenBuffers.md), [glGet](glGet.md).
