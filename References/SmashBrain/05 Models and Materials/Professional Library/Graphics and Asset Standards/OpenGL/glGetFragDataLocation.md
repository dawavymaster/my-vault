---
title: "glGetFragDataLocation"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/es3/glGetFragDataLocation.xml"
license: "OPUBL-1.0"
---

# glGetFragDataLocation

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/es3/glGetFragDataLocation.xml). Copyright Copyright 2010-2015 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glGetFragDataLocation — 
 query the bindings of color numbers to user-defined varying out variables

## C Specification

```c
GLint glGetFragDataLocation(GLuint program, const char * name);
```

## Parameters

**program**

The name of the program containing varying out variable whose binding to query

**name**

The name of the user-defined varying out variable whose binding to query

## Description

`glGetFragDataLocation` retrieves the assigned color number binding for the user-defined
 varying out variable `name` for program `program`. `program`
 must have previously been linked. `name` must be a null-terminated string. If `name`
 is not the name of an active user-defined varying out fragment shader variable within `program`, -1 will
 be returned.

## Notes

In OpenGL ES Shading Language version 3.00, output variables must be explicitly bound to fragment colors within
 the shader text. This query simply returns that binding information.

## Errors

`GL_INVALID_OPERATION` is generated if `program` is not the name of a program object.

## API Version Support

```text
 | OpenGL ES API Version
Function Name | 2.0 | 3.0 | 3.1 | 3.2
glGetFragDataLocation | - | ✔ | ✔ | ✔
```

## See Also

glCreateProgram,

## Copyright

Copyright 2010-2015 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glCreateProgram](glCreateProgram.md).
