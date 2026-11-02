---
title: "glCreateShaderProgram"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateShaderProgram.xml"
license: "OPUBL-1.0"
---

# glCreateShaderProgram

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateShaderProgram.xml). Copyright Copyright 2010-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glCreateShaderProgramv — 
 create a stand-alone program from an array of null-terminated source code strings

## C Specification

```c
GLuint glCreateShaderProgramv(GLenum type, GLsizei count, const char **strings);
```

## Parameters

**type**

Specifies the type of shader to create.

**count**

Specifies the number of source code strings in the array `strings`.

**strings**

Specifies the address of an array of pointers to source code strings from which to create the program object.

## Description

`glCreateShaderProgram` creates a program object containing compiled and linked
 shaders for a single stage specified by `type`. `strings`
 refers to an array of `count` strings from which to create the shader executables.

`glCreateShaderProgram` is equivalent (assuming no errors are generated) to:

```text
const GLuint shader = glCreateShader(type);
 if (shader) {
 glShaderSource(shader, count, strings, NULL);
 glCompileShader(shader);
 const GLuint program = glCreateProgram();
 if (program) {
 GLint compiled = GL_FALSE;
 glGetShaderiv(shader, GL_COMPILE_STATUS, &compiled);
 glProgramParameteri(program, GL_PROGRAM_SEPARABLE, GL_TRUE);
 if (compiled) {
 glAttachShader(program, shader);
 glLinkProgram(program);
 glDetachShader(program, shader);
 }
 /* append-shader-info-log-to-program-info-log */
 }
 glDeleteShader(shader);
 return program;
 } else {
 return 0;
 }
```

The program object created by `glCreateShaderProgram` has its `GL_PROGRAM_SEPARABLE`
 status set to `GL_TRUE`.

## Errors

`GL_INVALID_ENUM` is generated if `type` is not
 an accepted shader type.

`GL_INVALID_VALUE` is generated if `count` is
 negative.

Other errors are generated if the supplied shader code fails to compile
 and link, as described for the commands in the pseudocode sequence above,
 but all such errors are generated without any side effects of executing those
 commands.

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glCreateShaderProgramv | - | - | - | - | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glCreateShader,
 glCreateProgram,
 glCompileShader,
 glLinkProgram

## Copyright

Copyright 2010-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glCompileShader](glCompileShader.md), [glCreateProgram](glCreateProgram.md), [glCreateShader](glCreateShader.md), [glLinkProgram](glLinkProgram.md).
