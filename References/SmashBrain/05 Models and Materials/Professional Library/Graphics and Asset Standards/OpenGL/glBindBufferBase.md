---
title: "glBindBufferBase"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindBufferBase.xml"
license: "OPUBL-1.0"
---

# glBindBufferBase

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindBufferBase.xml). Copyright Copyright 2010-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glBindBufferBase — 
 bind a buffer object to an indexed buffer target

## C Specification

```c
void glBindBufferBase(GLenum target, GLuint index, GLuint buffer);
```

## Parameters

**target**

Specify the target of the bind operation. `target` must be
 one of `GL_ATOMIC_COUNTER_BUFFER`,
 `GL_TRANSFORM_FEEDBACK_BUFFER`, `GL_UNIFORM_BUFFER` or
 `GL_SHADER_STORAGE_BUFFER`.

**index**

Specify the index of the binding point within the array specified by `target`.

**buffer**

The name of a buffer object to bind to the specified binding point.

## Description

`glBindBufferBase` binds the buffer object `buffer`
 to the binding point at index `index` of the array of targets specified
 by `target`. Each `target` represents an indexed
 array of buffer binding points, as well as a single general binding point that can be used by
 other buffer manipulation functions such as glBindBuffer
 or glMapBuffer. In addition to binding
 `buffer` to the indexed buffer binding target, `glBindBufferBase`
 also binds `buffer` to the generic buffer binding point specified by `target`.

## Notes

Calling `glBindBufferBase` is equivalent to calling
 glBindBufferRange with `offset`
 zero and `size` equal to the size of the buffer.

The `GL_ATOMIC_COUNTER_BUFFER` target is available only if the GL version is 4.2 or greater.

The `GL_SHADER_STORAGE_BUFFER` target is available only if the GL version is 4.3 or greater.

## Errors

`GL_INVALID_ENUM` is generated if `target` is not
 `GL_ATOMIC_COUNTER_BUFFER`,
 `GL_TRANSFORM_FEEDBACK_BUFFER`, `GL_UNIFORM_BUFFER` or
 `GL_SHADER_STORAGE_BUFFER`.

`GL_INVALID_VALUE` is generated if `index` is greater
 than or equal to the number of `target`-specific indexed binding points.

`GL_INVALID_VALUE` is generated if `buffer` does
 not have an associated data store, or if the size of that store is zero.

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glBindBufferBase | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glGenBuffers,
 glDeleteBuffers,
 glBindBuffer,
 glBindBufferRange,
 glMapBuffer,
 glUnmapBuffer,

## Copyright

Copyright 2010-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glBindBuffer](glBindBuffer.md), [glBindBufferRange](glBindBufferRange.md), [glDeleteBuffers](glDeleteBuffers.md), [glGenBuffers](glGenBuffers.md), [glMapBuffer](glMapBuffer.md), [glUnmapBuffer](glUnmapBuffer.md).
