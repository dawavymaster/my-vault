---
title: "glGetPointerv"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetPointerv.xml"
license: "OPUBL-1.0"
---

# glGetPointerv

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetPointerv.xml). Copyright Copyright 2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glGetPointerv — 
 return the address of the specified pointer

## C Specification

```c
void glGetPointerv(GLenum pname, void ** params);
```

## Parameters

**pname**

Specifies the pointer to be returned. Must be one of
 `GL_DEBUG_CALLBACK_FUNCTION` or
 `GL_DEBUG_CALLBACK_USER_PARAM`.

**params**

Returns the pointer value specified by `pname`.

## Description

`glGetPointerv` returns pointer information.
 `pname` indicates the pointer to be
 returned, and `params` is a pointer to a
 location in which to place the returned data. The parameters
 that may be queried include:

**GL_DEBUG_CALLBACK_FUNCTION**

Returns the current callback function set with the
 `callback` argument of
 glDebugMessageCallback.

**GL_DEBUG_CALLBACK_USER_PARAM**

Returns the user parameter to the current callback
 function set with the
 `userParam` argument of
 glDebugMessageCallback.

## Notes

`glGetPointerv` is available in the OpenGL
 core profile only if the GL version is 4.3 or later. It is
 available in the compatibility profile for all GL versions, and
 accepts additional queries. However, these reference pages
 document only the core profile.

## Errors

`GL_INVALID_ENUM` is generated if
 `pname` is not an accepted value.

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glGetPointerv | - | - | - | - | - | - | - | - | - | ✔ | ✔ | ✔ | ✔
```

## See Also

glDebugMessageCallback

## Copyright

Copyright 2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glDebugMessageCallback](glDebugMessageCallback.md).
