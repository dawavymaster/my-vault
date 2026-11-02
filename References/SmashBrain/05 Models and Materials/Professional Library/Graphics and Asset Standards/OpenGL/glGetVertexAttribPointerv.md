---
title: "glGetVertexAttribPointerv"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttribPointerv.xml"
license: "OPUBL-1.0"
---

# glGetVertexAttribPointerv

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetVertexAttribPointerv.xml). Copyright Copyright 2003-2005 3Dlabs Inc. Ltd. Copyright 2010-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glGetVertexAttribPointerv — 
 return the address of the specified generic vertex attribute pointer

## C Specification

```c
void glGetVertexAttribPointerv(GLuint index, GLenum pname, void **pointer);
```

## Parameters

**index**

Specifies the generic vertex attribute
 parameter to be returned.

**pname**

Specifies the symbolic name of the generic
 vertex attribute parameter to be returned. Must be
 `GL_VERTEX_ATTRIB_ARRAY_POINTER`.

**pointer**

Returns the pointer value.

## Description

`glGetVertexAttribPointerv` returns
 pointer information. `index` is the generic
 vertex attribute to be queried, `pname` is
 a symbolic constant indicating the pointer to be returned, and
 `params` is a pointer to a location in
 which to place the returned data.

The `pointer` returned is a byte offset into the data store of the buffer object
 that was bound to the `GL_ARRAY_BUFFER` target
 (see glBindBuffer) when the desired pointer was previously specified.

## Notes

The state returned is retrieved from the currently bound vertex array object.

The initial value for each pointer is 0.

## Errors

`GL_INVALID_OPERATION` is generated if no vertex array object is currently bound.

`GL_INVALID_VALUE`
 is generated if `index`
 is greater than or equal to `GL_MAX_VERTEX_ATTRIBS`.

`GL_INVALID_ENUM`
 is generated if `pname`
 is not an accepted value.

## Associated Gets

glGet
 with argument `GL_MAX_VERTEX_ATTRIBS`

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glGetVertexAttribPointerv | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glGetVertexAttrib,
 glVertexAttribPointer

## Copyright

Copyright 2003-2005 3Dlabs Inc. Ltd.
 Copyright 2010-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glBindBuffer](glBindBuffer.md), [glGet](glGet.md), [glGetVertexAttrib](glGetVertexAttrib.md), [glVertexAttribPointer](glVertexAttribPointer.md).
