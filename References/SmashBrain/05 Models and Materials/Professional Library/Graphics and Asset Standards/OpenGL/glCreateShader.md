---
title: "glCreateShader"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateShader.xml"
license: "OPUBL-1.0"
---

# glCreateShader

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateShader.xml). Copyright Copyright 2003-2005 3Dlabs Inc. Ltd. Copyright 2010-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glCreateShader — 
 Creates a shader object

## C Specification

```c
GLuint glCreateShader(GLenum shaderType);
```

## Parameters

**shaderType**

Specifies the type of shader to be created.
 Must be one of `GL_COMPUTE_SHADER`,
 `GL_VERTEX_SHADER`,
 `GL_TESS_CONTROL_SHADER`,
 `GL_TESS_EVALUATION_SHADER`,
 `GL_GEOMETRY_SHADER`,
 or `GL_FRAGMENT_SHADER`.

## Description

`glCreateShader` creates an empty
 shader object and returns a non-zero value by which it can be
 referenced. A shader object is used to maintain the source code
 strings that define a shader. `shaderType`
 indicates the type of shader to be created. Five types of shader
 are supported. A shader of type
 `GL_COMPUTE_SHADER` is a shader that is
 intended to run on the programmable compute processor. A shader of type
 `GL_VERTEX_SHADER` is a shader that is
 intended to run on the programmable vertex processor.
 A shader of type `GL_TESS_CONTROL_SHADER` is a shader that
 is intended to run on the programmable tessellation processor in the control stage.
 A shader of type `GL_TESS_EVALUATION_SHADER` is a shader that
 is intended to run on the programmable tessellation processor in the evaluation stage.
 A shader of type
 `GL_GEOMETRY_SHADER` is a shader that is intended to
 run on the programmable geometry processor. A shader of
 type `GL_FRAGMENT_SHADER` is a shader that is
 intended to run on the programmable fragment processor.

When created, a shader object's
 `GL_SHADER_TYPE` parameter is set to either
 `GL_COMPUTE_SHADER`, `GL_VERTEX_SHADER`, `GL_TESS_CONTROL_SHADER`,
 `GL_TESS_EVALUATION_SHADER`, `GL_GEOMETRY_SHADER`
 or `GL_FRAGMENT_SHADER`, depending on the value
 of `shaderType`.

## Notes

Like buffer and texture objects, the name space for
 shader objects may be shared across a set of contexts, as long
 as the server sides of the contexts share the same address
 space. If the name space is shared across contexts, any attached
 objects and the data associated with those attached objects are
 shared as well.

Applications are responsible for providing the
 synchronization across API calls when objects are accessed from
 different execution threads.

`GL_COMPUTE_SHADER` is available only if the GL version is 4.3 or higher.

## Errors

This function returns 0 if an error occurs creating the
 shader object.

`GL_INVALID_ENUM` is generated if
 `shaderType` is not an accepted value.

## Associated Gets

glGetShader
 with a valid shader object and the parameter to be queried

glGetShaderInfoLog
 with a valid shader object

glGetShaderSource
 with a valid shader object

glIsShader

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glCreateShader | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glAttachShader,
 glCompileShader,
 glDeleteShader,
 glDetachShader,
 glShaderSource

## Copyright

Copyright 2003-2005 3Dlabs Inc. Ltd.
 Copyright 2010-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glAttachShader](glAttachShader.md), [glCompileShader](glCompileShader.md), [glDeleteShader](glDeleteShader.md), [glDetachShader](glDetachShader.md), [glGetShader](glGetShader.md), [glGetShaderInfoLog](glGetShaderInfoLog.md), [glGetShaderSource](glGetShaderSource.md), [glShaderSource](glShaderSource.md).
