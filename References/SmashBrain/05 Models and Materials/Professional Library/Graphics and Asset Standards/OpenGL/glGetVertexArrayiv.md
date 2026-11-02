---
title: "glGetVertexArrayiv"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexArrayiv.xml"
license: "OPUBL-1.0"
---

# glGetVertexArrayiv

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexArrayiv.xml). Copyright Copyright 2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glGetVertexArrayiv — 

 retrieve parameters of a vertex array object

## C Specification

```c
void glGetVertexArrayiv(GLuint vaobj, GLenum pname, GLint *param);
```

## Parameters

**vaobj**

specifies the name of the vertex array object to use for the
 query.

**pname**

Name of the property to use for the query. Must be
 `GL_ELEMENT_ARRAY_BUFFER_BINDING`.

**param**

Returns the requested value.

## Description

This function provides a mean of querying properties of an existing
 vertex array object. The vertex array object does not have to be bound to
 the rendering context at the time of the call, but must have been bound at
 least once prior to this call.

`glGetVertexArrayiv` can be used to retrieve ID
 of a buffer object that will be bound to the
 `GL_ELEMENT_ARRAY_BUFFER` binding point whenever the
 queried vertex array object is bound to the rendering context. The binding
 can be changed for an active vertex array object with a
 [glBindBuffer](glBindBuffer.md) call.

## Errors

`GL_INVALID_OPERATION` error is generated if
 `vaobj` is not the name of an existing vertex array
 object.

`GL_INVALID_ENUM` error is generated if
 `pname` is not
 `GL_ELEMENT_ARRAY_BUFFER_BINDING`.

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glGetVertexArrayiv | - | - | - | - | - | - | - | - | - | - | - | ✔ | ✔
```

## See Also

glBindBuffer,
 glBindVertexArray,
 glGet

## Copyright

Copyright 2014 Khronos Group. This
 material may be distributed subject to the terms and conditions set forth
 in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glBindBuffer](glBindBuffer.md), [glBindVertexArray](glBindVertexArray.md), [glGet](glGet.md).
