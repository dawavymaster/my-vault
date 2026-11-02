---
title: "glMultiDrawArraysIndirectCount"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMultiDrawArraysIndirectCount.xml"
license: "OPUBL-1.0"
---

# glMultiDrawArraysIndirectCount

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMultiDrawArraysIndirectCount.xml). Copyright Copyright 2012-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glMultiDrawArraysIndirectCount — 
 render multiple sets of primitives from array data, taking parameters and count from memory

## C Specification

```c
void glMultiDrawArraysIndirectCount(GLenum mode, const void *indirect, GLintptr drawcount, GLsizei maxdrawcount, GLsizei stride);
```

## Parameters

**mode**

Specifies what kind of primitives to render.
 Symbolic constants
 `GL_POINTS`,
 `GL_LINE_STRIP`,
 `GL_LINE_LOOP`,
 `GL_LINES`,
 `GL_LINE_STRIP_ADJACENCY`,
 `GL_LINES_ADJACENCY`,
 `GL_TRIANGLE_STRIP`,
 `GL_TRIANGLE_FAN`,
 `GL_TRIANGLES`,
 `GL_TRIANGLE_STRIP_ADJACENCY`,
 `GL_TRIANGLES_ADJACENCY`, and
 `GL_PATCHES`
 are accepted.

**indirect**

Specifies the address of an array of structures containing the draw parameters.

**drawcount**

Specifies an offset (in bytes) into the buffer object bound to the `GL_PARAMETER_BUFFER` 
 binding point at which a single sizei typed value is stored. Must be a multiple of four.

**maxdrawcount**

Specifies the maximum number of draws that are expected to be stored in the buffer.
 If the value stored at `drawcount` into the buffer is greater than `maxdrawcount`,
 the implementation stops processing draws after `maxdrawcount` parameter sets.

**stride**

Specifies the distance in basic machine units between elements of the draw parameter array.

## Description

`glMultiDrawArraysIndirectCount` specifies multiple geometric primitives
 with very few subroutine calls. `glMultiDrawArraysIndirectCount` behaves
 similarly to glMultiDrawArraysIndirect,
 execept that the `drawcount` parameter is stored in the buffer bound to the 
 `GL_PARAMETER_BUFFER` binding at the offset specified by `drawcount`.

The parameters addressed by `indirect` are packed into an array of structures,
 each element of which takes the form (in C):

```text
typedef struct {
 uint count;
 uint instanceCount;
 uint first;
 uint baseInstance;
 } DrawArraysIndirectCommand;
```

If a buffer is bound to the `GL_DRAW_INDIRECT_BUFFER` binding at the time
 of a call to `glMultiDrawArraysIndirectCount`, `indirect`
 is interpreted as an offset, in basic machine units, into that buffer and the parameter
 data is read from the buffer rather than from client memory.

In contrast to glDrawArraysInstancedBaseInstance,
 the `first` member of the parameter structure is unsigned, and out-of-range indices
 do not generate an error.

Vertex attributes that are modified by `glMultiDrawArraysIndirectCount` have an
 unspecified value after `glMultiDrawArraysIndirectCount` returns. Attributes that aren't
 modified remain well defined.

## Errors

`GL_INVALID_ENUM` is generated if `mode` is not an accepted value.

`GL_INVALID_VALUE` is generated if `stride` is not a multiple of four.

`GL_INVALID_VALUE` is generated if `drawcount` is negative.

`GL_INVALID_OPERATION` is generated if a non-zero buffer object name is bound to an
 enabled array or to the `GL_DRAW_INDIRECT_BUFFER` binding and the buffer object's data store is currently mapped.

`GL_INVALID_OPERATION` is generated if a geometry shader is active and `mode`
 is incompatible with the input primitive type of the geometry shader in the currently installed program object.

`GL_INVALID_OPERATION` is generated if `mode` is `GL_PATCHES`
 and no tessellation control shader is active.

`GL_INVALID_OPERATION` error is generated if no buffer is bound to the `GL_PARAMETER_BUFFER` binding point.

`GL_INVALID_OPERATION` error is generated if `drawcount` is not a multiple of four.

`GL_INVALID_OPERATION` error is generated if reading a sizei typed value
 from the buffer bound to the `GL_PARAMETER_BUFFER` target at the offset specified
 by `drawcount` would result in an out-of-bounds access.

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glMultiDrawArraysIndirectCount | - | - | - | - | - | - | - | - | - | - | - | - | ✔
```

## See Also

glDrawArrays,
 glDrawArraysInstanced,
 glDrawElements,
 glDrawRangeElements,
 glDrawArraysIndirect,
 glMultiDrawArraysIndirect,
 glMultiDrawElementsIndirect
 glMultiDrawElementsIndirectCount

## Copyright

Copyright 2012-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glDrawArrays](glDrawArrays.md), [glDrawArraysIndirect](glDrawArraysIndirect.md), [glDrawArraysInstanced](glDrawArraysInstanced.md), [glDrawArraysInstancedBaseInstance](glDrawArraysInstancedBaseInstance.md), [glDrawElements](glDrawElements.md), [glDrawRangeElements](glDrawRangeElements.md), [glMultiDrawArraysIndirect](glMultiDrawArraysIndirect.md), [glMultiDrawElementsIndirect](glMultiDrawElementsIndirect.md), [glMultiDrawElementsIndirectCount](glMultiDrawElementsIndirectCount.md).
