---
title: "glMultiDrawElementsIndirect"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMultiDrawElementsIndirect.xml"
license: "OPUBL-1.0"
---

# glMultiDrawElementsIndirect

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMultiDrawElementsIndirect.xml). Copyright Copyright 2010-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glMultiDrawElementsIndirect — 
 render indexed primitives from array data, taking parameters from memory

## C Specification

```c
void glMultiDrawElementsIndirect(GLenum mode, GLenum type, const void *indirect, GLsizei drawcount, GLsizei stride);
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

**type**

Specifies the type of data in the buffer bound to the `GL_ELEMENT_ARRAY_BUFFER` binding. Must be one of
 `GL_UNSIGNED_BYTE`, `GL_UNSIGNED_SHORT`, or
 `GL_UNSIGNED_INT`.

**indirect**

Specifies a byte offset (cast to a pointer type) into the buffer bound to `GL_DRAW_INDIRECT_BUFFER`
 to start reading indirect draw parameters from.

**drawcount**

Specifies the number of elements in the array addressed by `indirect`.

**stride**

Specifies the distance in basic machine units between elements of the draw parameter array.

## Description

`glMultiDrawElementsIndirect` specifies multiple indexed geometric primitives
 with very few subroutine calls. `glMultiDrawElementsIndirect` behaves
 similarly to a multitude of calls to glDrawElementsInstancedBaseVertexBaseInstance,
 except that the parameters to glDrawElementsInstancedBaseVertexBaseInstance
 are stored in an array in memory at the address given by `indirect`, separated
 by the stride, in basic machine units, specified by `stride`. If `stride`
 is zero, then the array is assumed to be tightly packed in memory.

The parameters addressed by `indirect` are packed into a structure
 that takes the form (in C):

```text
typedef struct {
 uint count;
 uint instanceCount;
 uint firstIndex;
 int baseVertex;
 uint baseInstance;
 } DrawElementsIndirectCommand;
```

A single call to `glMultiDrawElementsIndirect` is equivalent, assuming no errors
 are generated to:

```text
GLsizei n;
 for (n = 0; n < drawcount; n++) {
 const DrawElementsIndirectCommand *cmd;
 if (stride != 0) {
 cmd = (const DrawElementsIndirectCommand *)((uintptr)indirect + n * stride);
 } else {
 cmd = (const DrawElementsIndirectCommand *)indirect + n;
 }

 glDrawElementsInstancedBaseVertexBaseInstance(mode,
 cmd->count,
 type,
 cmd->firstIndex * size-of-type,
 cmd->instanceCount,
 cmd->baseVertex,
 cmd->baseInstance);
 }
```

If a buffer is bound to the `GL_DRAW_INDIRECT_BUFFER` binding at the time
 of a call to [glDrawElementsIndirect](glDrawElementsIndirect.md), `indirect`
 is interpreted as an offset, in basic machine units, into that buffer and the parameter
 data is read from the buffer. If no buffer is bound to the
 `GL_ELEMENT_ARRAY_BUFFER` binding, an error will be generated.

The results of the operation are undefined if the `reservedMustBeZero` member
 of the parameter structure is non-zero. However, no error is generated in this case.

Vertex attributes that are modified by [glDrawElementsIndirect](glDrawElementsIndirect.md) have an
 unspecified value after [glDrawElementsIndirect](glDrawElementsIndirect.md) returns. Attributes that aren't
 modified remain well defined.

## Notes

The `baseInstance` member of the `DrawElementsIndirectCommand`
 structure is defined only if the GL version is 4.2 or greater. For versions of the GL less than 4.2,
 this parameter is present but is reserved and should be set to zero. On earlier versions of the GL,
 behavior is undefined if it is non-zero.

## Errors

`GL_INVALID_ENUM` is generated if `mode` is not an accepted value.

`GL_INVALID_VALUE` is generated if `stride` is not a multiple
 of four.

`GL_INVALID_VALUE` is generated if `drawcount` is negative.

`GL_INVALID_OPERATION` is generated if no buffer is bound to the `GL_ELEMENT_ARRAY_BUFFER`
 binding, or if such a buffer's data store is currently mapped.

`GL_INVALID_OPERATION` is generated if a non-zero buffer object name is bound to an
 enabled array or to the `GL_DRAW_INDIRECT_BUFFER` binding and the buffer object's data store is currently mapped.

`GL_INVALID_OPERATION` is generated if a geometry shader is active and `mode`
 is incompatible with the input primitive type of the geometry shader in the currently installed program object.

`GL_INVALID_OPERATION` is generated if `mode` is `GL_PATCHES`
 and no tessellation control shader is active.

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glMultiDrawElementsIndirect | - | - | - | - | - | - | - | - | - | ✔ | ✔ | ✔ | ✔
```

## See Also

glDrawArrays,
 glDrawArraysInstanced,
 glDrawArraysIndirect,
 glDrawElements,
 glDrawRangeElements,
 glDrawElementsIndirect,
 glMultiDrawArraysIndirect

## Copyright

Copyright 2010-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glDrawArrays](glDrawArrays.md), [glDrawArraysIndirect](glDrawArraysIndirect.md), [glDrawArraysInstanced](glDrawArraysInstanced.md), [glDrawElements](glDrawElements.md), [glDrawElementsIndirect](glDrawElementsIndirect.md), [glDrawElementsInstancedBaseVertexBaseInstance](glDrawElementsInstancedBaseVertexBaseInstance.md), [glDrawRangeElements](glDrawRangeElements.md), [glMultiDrawArraysIndirect](glMultiDrawArraysIndirect.md).
