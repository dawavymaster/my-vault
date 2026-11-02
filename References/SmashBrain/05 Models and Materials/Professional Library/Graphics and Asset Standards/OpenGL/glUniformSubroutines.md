---
title: "glUniformSubroutines"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniformSubroutines.xml"
license: "OPUBL-1.0"
---

# glUniformSubroutines

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUniformSubroutines.xml). Copyright Copyright 2010-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glUniformSubroutines — 
 load active subroutine uniforms

## C Specification

```c
void glUniformSubroutinesuiv(GLenum shadertype, GLsizei count, const GLuint *indices);
```

## Parameters

**shadertype**

Specifies the shader stage from which to query for subroutine uniform index.
 `shadertype`
 must be one of `GL_VERTEX_SHADER`, `GL_TESS_CONTROL_SHADER`,
 `GL_TESS_EVALUATION_SHADER`, `GL_GEOMETRY_SHADER` or
 `GL_FRAGMENT_SHADER`.

**count**

Specifies the number of uniform indices stored in `indices`.

**indices**

Specifies the address of an array holding the indices to load into the shader subroutine variables.

## Description

`glUniformSubroutines` loads all active subroutine uniforms for shader stage
 `shadertype` of the current program with subroutine indices from `indices`,
 storing `indices[i]` into the uniform at location `i`.
 `count` must be equal to the value of `GL_ACTIVE_SUBROUTINE_UNIFORM_LOCATIONS`
 for the program currently in use at shader stage `shadertype`. Furthermore, all values in
 `indices` must be less than the value of `GL_ACTIVE_SUBROUTINES`
 for the shader stage.

## Errors

`GL_INVALID_OPERATION` is generated if no program object is current.

`GL_INVALID_VALUE` is generated if `count` is not equal to the value
 of `GL_ACTIVE_SUBROUTINE_UNIFORM_LOCATIONS` for the shader stage `shadertype`
 of the current program.

`GL_INVALID_VALUE` is generated if any value in `indices` is geater
 than or equal to the value of `GL_ACTIVE_SUBROUTINES` for the shader stage `shadertype`
 of the current program.

`GL_INVALID_ENUM` is generated if `shadertype` is not one of the accepted values.

## Associated Gets

glGetProgramStage with argument `GL_ACTIVE_SUBROUTINES`

glGetProgramStage with argument `GL_ACTIVE_SUBROUTINE_UNIFORM_LOCATIONS`

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glUniformSubroutinesuiv | - | - | - | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glGetProgram,
 glGetActiveSubroutineUniform,
 glGetActiveSubroutineUniformName,
 glGetProgramStage

## Copyright

Copyright 2010-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glGetActiveSubroutineUniform](glGetActiveSubroutineUniform.md), [glGetActiveSubroutineUniformName](glGetActiveSubroutineUniformName.md), [glGetProgram](glGetProgram.md), [glGetProgramStage](glGetProgramStage.md).
