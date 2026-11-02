---
title: "glGetActiveSubroutineName"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveSubroutineName.xml"
license: "OPUBL-1.0"
---

# glGetActiveSubroutineName

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveSubroutineName.xml). Copyright Copyright 2010-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glGetActiveSubroutineName — 
 query the name of an active shader subroutine

## C Specification

```c
void glGetActiveSubroutineName(GLuint program, GLenum shadertype, GLuint index, GLsizei bufSize, GLsizei *length, GLchar *name);
```

## Parameters

**program**

Specifies the name of the program containing the subroutine.

**shadertype**

Specifies the shader stage from which to query the subroutine name.

**index**

Specifies the index of the shader subroutine uniform.

**bufSize**

Specifies the size of the buffer whose address is given in `name`.

**length**

Specifies the address of a variable which is to receive the length of the shader subroutine uniform name.

**name**

Specifies the address of an array into which the name of the shader subroutine uniform will be written.

## Description

`glGetActiveSubroutineName` queries the name of an active shader subroutine uniform from the
 program object given in `program`. `index` specifies the index of
 the shader subroutine uniform within the shader stage given by `stage`, and must between
 zero and the value of `GL_ACTIVE_SUBROUTINES` minus one for the shader stage.

The name of the selected subroutine is returned as a null-terminated string in `name`. The
 actual number of characters written into `name`, not including the null-terminator, is
 returned in `length`. If `length` is `NULL`,
 no length is returned. The maximum number of characters that may be written into `name`,
 including the null-terminator, is given in `bufSize`.

## Errors

`GL_INVALID_VALUE` is generated if `index` is greater than or equal to
 the value of `GL_ACTIVE_SUBROUTINES`.

`GL_INVALID_VALUE` is generated if `program` is not the name of an
 existing program object.

## Associated Gets

glGetProgramStage with argument `GL_ACTIVE_SUBROUTINE_UNIFORM_MAX_LENGTH`

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glGetActiveSubroutineName | - | - | - | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glGetSubroutineIndex,
 glGetActiveSubroutineUniform,
 glGetProgramStage

## Copyright

Copyright 2010-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glGetActiveSubroutineUniform](glGetActiveSubroutineUniform.md), [glGetProgramStage](glGetProgramStage.md), [glGetSubroutineIndex](glGetSubroutineIndex.md).
