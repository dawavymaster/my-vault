---
title: "glGetSubroutineUniformLocation"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSubroutineUniformLocation.xml"
license: "OPUBL-1.0"
---

# glGetSubroutineUniformLocation

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSubroutineUniformLocation.xml). Copyright Copyright 2010-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glGetSubroutineUniformLocation — 
 retrieve the location of a subroutine uniform of a given shader stage within a program

## C Specification

```c
GLint glGetSubroutineUniformLocation(GLuint program, GLenum shadertype, const GLchar *name);
```

## Parameters

**program**

Specifies the name of the program containing shader stage.

**shadertype**

Specifies the shader stage from which to query for subroutine uniform index.
 `shadertype`
 must be one of `GL_VERTEX_SHADER`, `GL_TESS_CONTROL_SHADER`,
 `GL_TESS_EVALUATION_SHADER`, `GL_GEOMETRY_SHADER` or
 `GL_FRAGMENT_SHADER`.

**name**

Specifies the name of the subroutine uniform whose index to query.

## Description

`glGetSubroutineUniformLocation` returns the location of the subroutine uniform variable
 `name` in the shader stage of type `shadertype` attached to
 `program`, with behavior otherwise identical to
 glGetUniformLocation.

If `name` is not the name of a subroutine uniform in the shader stage, -1
 is returned, but no error is generated. If `name` is the name of a subroutine uniform in the shader stage,
 a value between zero and the value of `GL_ACTIVE_SUBROUTINE_LOCATIONS` minus one will be returned.
 Subroutine locations are assigned using consecutive integers in the range from zero to the value
 of `GL_ACTIVE_SUBROUTINE_LOCATIONS` minus one for the shader stage. For active subroutine uniforms
 declared as arrays, the declared array elements are assigned consecutive locations.

## Errors

`GL_INVALID_ENUM` is generated if `shadertype` or `pname`
 is not one of the accepted values.

`GL_INVALID_VALUE` is generated if `program` is not the name of an
 existing program object.

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glGetSubroutineUniformLocation | - | - | - | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glGetProgram,
 glGetActiveSubroutineUniform,
 glGetActiveSubroutineUniformName,
 glGetUniformLocation

## Copyright

Copyright 2010-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glGetActiveSubroutineUniform](glGetActiveSubroutineUniform.md), [glGetActiveSubroutineUniformName](glGetActiveSubroutineUniformName.md), [glGetProgram](glGetProgram.md), [glGetUniformLocation](glGetUniformLocation.md).
