---
title: "glDrawRangeElementsBaseVertex"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawRangeElementsBaseVertex.xml"
license: "OPUBL-1.0"
---

# glDrawRangeElementsBaseVertex

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawRangeElementsBaseVertex.xml). Copyright Copyright 2010-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glDrawRangeElementsBaseVertex — 
 render primitives from array data with a per-element offset

## C Specification

```c
void glDrawRangeElementsBaseVertex(GLenum mode, GLuint start, GLuint end, GLsizei count, GLenum type, void *indices, GLint basevertex);
```

## Parameters

**mode**

Specifies what kind of primitives to render.
 Symbolic constants
 `GL_POINTS`, `GL_LINE_STRIP`, `GL_LINE_LOOP`,
 `GL_LINES`, `GL_TRIANGLE_STRIP`, `GL_TRIANGLE_FAN`,
 `GL_TRIANGLES`, `GL_LINES_ADJACENCY`, `GL_LINE_STRIP_ADJACENCY`,
 `GL_TRIANGLES_ADJACENCY`, `GL_TRIANGLE_STRIP_ADJACENCY` and `GL_PATCHES` are accepted.

**start**

Specifies the minimum array index contained in `indices`.

**end**

Specifies the maximum array index contained in `indices`.

**count**

Specifies the number of elements to be rendered.

**type**

Specifies the type of the values in indices. Must be one of `GL_UNSIGNED_BYTE`,
 `GL_UNSIGNED_SHORT`, or `GL_UNSIGNED_INT`.

**indices**

Specifies a byte offset (cast to a pointer type) into the buffer bound to `GL_ELEMENT_ARRAY_BUFFER`
 to start reading indices from.

**basevertex**

Specifies a constant that should be added to each element of `indices`
 when chosing elements from the enabled vertex arrays.

## Description

`glDrawRangeElementsBaseVertex` is a restricted form of
 glDrawElementsBaseVertex. `mode`,
 `count` and `basevertex` match
 the corresponding arguments to glDrawElementsBaseVertex, with the additional
 constraint that all values in the array `indices` must lie between `start` and `end`,
 inclusive, prior to adding `basevertex`. Index values lying outside the range [`start`, `end`]
 are treated in the same way as glDrawElementsBaseVertex. The ith element
 transferred by the corresponding draw call will be taken from element `indices`[i] + `basevertex` of each enabled
 array. If the resulting value is larger than the maximum value representable by `type`, it is as if the calculation were upconverted to
 32-bit unsigned integers (with wrapping on overflow conditions). The operation is undefined if the sum would be negative.

## Errors

`GL_INVALID_ENUM` is generated if `mode` is not an accepted value.

`GL_INVALID_VALUE` is generated if `count` is negative.

`GL_INVALID_VALUE` is generated if `end` < `start`.

`GL_INVALID_OPERATION` is generated if a geometry shader is active and `mode`
 is incompatible with the input primitive type of the geometry shader in the currently installed program object.

`GL_INVALID_OPERATION` is generated if a non-zero buffer object name is bound to an
 enabled array or the element array and the buffer object's data store is currently mapped.

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glDrawRangeElementsBaseVertex | - | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glDrawElements,
 glDrawElementsBaseVertex,
 glDrawRangeElements,
 glDrawElementsInstanced,
 glDrawElementsInstancedBaseVertex

## Copyright

Copyright 2010-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glDrawElements](glDrawElements.md), [glDrawElementsBaseVertex](glDrawElementsBaseVertex.md), [glDrawElementsInstanced](glDrawElementsInstanced.md), [glDrawElementsInstancedBaseVertex](glDrawElementsInstancedBaseVertex.md), [glDrawRangeElements](glDrawRangeElements.md).
