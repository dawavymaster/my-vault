---
title: "glGetProgramPipeline"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgramPipeline.xml"
license: "OPUBL-1.0"
---

# glGetProgramPipeline

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgramPipeline.xml). Copyright Copyright 2010-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glGetProgramPipeline — 
 retrieve properties of a program pipeline object

## C Specification

```c
void glGetProgramPipelineiv(GLuint pipeline, GLenum pname, GLint *params);
```

## Parameters

**pipeline**

Specifies the name of a program pipeline object whose parameter retrieve.

**pname**

Specifies the name of the parameter to retrieve.

**params**

Specifies the address of a variable into which will be written the value or values
 of `pname` for `pipeline`.

## Description

`glGetProgramPipelineiv` retrieves the value of a property of the program
 pipeline object `pipeline`. `pname` specifies the
 name of the parameter whose value to retrieve. The value of the parameter is written to
 the variable whose address is given by `params`.

If `pname` is `GL_ACTIVE_PROGRAM`, the name of the
 active program object of the program pipeline object is returned in `params`.

If `pname` is `GL_VERTEX_SHADER`, the name of the
 current program object for the vertex shader type of the program pipeline object is
 returned in `params`.

If `pname` is `GL_TESS_CONTROL_SHADER`, the name of the
 current program object for the tessellation control shader type of the program pipeline object is
 returned in `params`.

If `pname` is `GL_TESS_EVALUATION_SHADER`, the name of the
 current program object for the tessellation evaluation shader type of the program pipeline object is
 returned in `params`.

If `pname` is `GL_GEOMETRY_SHADER`, the name of the
 current program object for the geometry shader type of the program pipeline object is
 returned in `params`.

If `pname` is `GL_FRAGMENT_SHADER`, the name of the
 current program object for the fragment shader type of the program pipeline object is
 returned in `params`.

If `pname` is `GL_INFO_LOG_LENGTH`, the length of the
 info log, including the null terminator, is returned in `params`. If there
 is no info log, zero is returned.

## Errors

`GL_INVALID_OPERATION` is generated if `pipeline` is not zero or
 a name previously returned from a call to glGenProgramPipelines
 or if such a name has been deleted by a call to
 glDeleteProgramPipelines.

`GL_INVALID_ENUM` is generated if `pname` is not one
 of the accepted values.

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glGetProgramPipelineiv | - | - | - | - | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glGenProgramPipelines,
 glBindProgramPipeline,
 glDeleteProgramPipelines

## Copyright

Copyright 2010-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glBindProgramPipeline](glBindProgramPipeline.md).
