---
title: "glCreateProgram"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateProgram.xml"
license: "OPUBL-1.0"
---

# glCreateProgram

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateProgram.xml). Copyright Copyright 2003-2005 3Dlabs Inc. Ltd. Copyright 2010-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glCreateProgram — 
 Creates a program object

## C Specification

```c
GLuint glCreateProgram(void);
```

## Description

`glCreateProgram` creates an empty
 program object and returns a non-zero value by which it can be
 referenced. A program object is an object to which shader
 objects can be attached. This provides a mechanism to specify
 the shader objects that will be linked to create a program. It
 also provides a means for checking the compatibility of the
 shaders that will be used to create a program (for instance,
 checking the compatibility between a vertex shader and a
 fragment shader). When no longer needed as part of a program
 object, shader objects can be detached.

One or more executables are created in a program object by
 successfully attaching shader objects to it with
 glAttachShader,
 successfully compiling the shader objects with
 glCompileShader,
 and successfully linking the program object with
 glLinkProgram.
 These executables are made part of current state when
 glUseProgram
 is called. Program objects can be deleted by calling
 glDeleteProgram.
 The memory associated with the program object will be deleted
 when it is no longer part of current rendering state for any
 context.

## Notes

Like buffer and texture objects, the name space for
 program objects may be shared across a set of contexts, as long
 as the server sides of the contexts share the same address
 space. If the name space is shared across contexts, any attached
 objects and the data associated with those attached objects are
 shared as well.

Applications are responsible for providing the
 synchronization across API calls when objects are accessed from
 different execution threads.

## Errors

This function returns 0 if an error occurs creating the program object.

## Associated Gets

glGet
 with the argument `GL_CURRENT_PROGRAM`

glGetActiveAttrib
 with a valid program object and the index of an active attribute
 variable

glGetActiveUniform
 with a valid program object and the index of an active uniform
 variable

glGetAttachedShaders
 with a valid program object

glGetAttribLocation
 with a valid program object and the name of an attribute
 variable

glGetProgram
 with a valid program object and the parameter to be queried

glGetProgramInfoLog
 with a valid program object

glGetUniform
 with a valid program object and the location of a uniform
 variable

glGetUniformLocation
 with a valid program object and the name of a uniform
 variable

glIsProgram

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glCreateProgram | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glAttachShader,
 glBindAttribLocation,
 glCreateShader,
 glDeleteProgram,
 glDetachShader,
 glLinkProgram,
 glUniform,
 glUseProgram,
 glValidateProgram

## Copyright

Copyright 2003-2005 3Dlabs Inc. Ltd.
 Copyright 2010-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glAttachShader](glAttachShader.md), [glBindAttribLocation](glBindAttribLocation.md), [glCompileShader](glCompileShader.md), [glCreateShader](glCreateShader.md), [glDeleteProgram](glDeleteProgram.md), [glDetachShader](glDetachShader.md), [glGet](glGet.md), [glGetActiveAttrib](glGetActiveAttrib.md), [glGetActiveUniform](glGetActiveUniform.md), [glGetAttachedShaders](glGetAttachedShaders.md), [glGetAttribLocation](glGetAttribLocation.md), [glGetProgram](glGetProgram.md), [glGetProgramInfoLog](glGetProgramInfoLog.md), [glGetUniform](glGetUniform.md), [glGetUniformLocation](glGetUniformLocation.md), [glLinkProgram](glLinkProgram.md), [glUniform](glUniform.md), [glUseProgram](glUseProgram.md), [glValidateProgram](glValidateProgram.md).
