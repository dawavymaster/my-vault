---
title: "glDeleteVertexArrays"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteVertexArrays.xml"
license: "OPUBL-1.0"
---

# glDeleteVertexArrays

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteVertexArrays.xml). Copyright Copyright 2010-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glDeleteVertexArrays — 
 delete vertex array objects

## C Specification

```c
void glDeleteVertexArrays(GLsizei n, const GLuint *arrays);
```

## Parameters

**n**

Specifies the number of vertex array objects to be deleted.

**arrays**

Specifies the address of an array containing the `n` names of the objects to be deleted.

## Description

`glDeleteVertexArrays` deletes `n` vertex array objects whose names are stored in the
 array addressed by `arrays`. Once a vertex array object is deleted it has no contents and its name is
 again unused. If a vertex array object that is currently bound is deleted, the binding for that object reverts to zero
 and the default vertex array becomes current. Unused names in `arrays` are silently ignored, as is the value zero.

## Errors

`GL_INVALID_VALUE` is generated if `n` is negative.

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glDeleteVertexArrays | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glGenVertexArrays,
 glIsVertexArray,
 glBindVertexArray

## Copyright

Copyright 2010-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glBindVertexArray](glBindVertexArray.md), [glGenVertexArrays](glGenVertexArrays.md).
