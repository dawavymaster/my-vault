---
title: "glPrimitiveRestartIndex"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPrimitiveRestartIndex.xml"
license: "OPUBL-1.0"
---

# glPrimitiveRestartIndex

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPrimitiveRestartIndex.xml). Copyright Copyright 2010-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glPrimitiveRestartIndex — 
 specify the primitive restart index

## C Specification

```c
void glPrimitiveRestartIndex(GLuint index);
```

## Parameters

**index**

Specifies the value to be interpreted as the primitive restart index.

## Description

`glPrimitiveRestartIndex` specifies a vertex array element that is treated specially when
 primitive restarting is enabled. This is known as the primitive restart index.

When one of the `Draw*` commands transfers a set of generic attribute array elements to
 the GL, if the index within the vertex arrays corresponding to that set is equal to the primitive restart
 index, then the GL does not process those elements as a vertex. Instead, it is as if the drawing command
 ended with the immediately preceding transfer, and another drawing command is immediately started with
 the same parameters, but only transferring the immediately following element through the end of the
 originally specified elements.

When either glDrawElementsBaseVertex,
 glDrawElementsInstancedBaseVertex or
 glMultiDrawElementsBaseVertex is used, the primitive restart
 comparison occurs before the basevertex offset is added to the array index.

## Notes

`glPrimitiveRestartIndex` is available only if the GL version is 3.1 or greater.

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glPrimitiveRestartIndex | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glDrawArrays,
 glDrawElements,
 glDrawElementsBaseVertex,
 glDrawElementsInstancedBaseVertex

## Copyright

Copyright 2010-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glDrawArrays](glDrawArrays.md), [glDrawElements](glDrawElements.md), [glDrawElementsBaseVertex](glDrawElementsBaseVertex.md), [glDrawElementsInstancedBaseVertex](glDrawElementsInstancedBaseVertex.md).
