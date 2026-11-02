---
title: "glBindProgramPipeline"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindProgramPipeline.xml"
license: "OPUBL-1.0"
---

# glBindProgramPipeline

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindProgramPipeline.xml). Copyright Copyright 2010-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glBindProgramPipeline — 
 bind a program pipeline to the current context

## C Specification

```c
void glBindProgramPipeline(GLuint pipeline);
```

## Parameters

**pipeline**

Specifies the name of the pipeline object to bind to the context.

## Description

`glBindProgramPipeline` binds a program pipeline object to the current
 context. `pipeline` must be a name previously returned from a call
 to glGenProgramPipelines. If
 no program pipeline exists with name `pipeline` then a new pipeline object
 is created with that name and initialized to the default state vector.

When a program pipeline object is bound using `glBindProgramPipeline`, any previous
 binding is broken and is replaced with a binding to the specified pipeline object. If `pipeline`
 is zero, the previous binding is broken and is not replaced, leaving no pipeline object bound.
 If no current program object has been established by glUseProgram,
 the program objects used for each stage and for uniform updates are taken from the bound program
 pipeline object, if any. If there is a current program object established by glUseProgram,
 the bound program pipeline object has no effect on rendering or uniform updates. When a bound program
 pipeline object is used for rendering, individual shader executables are taken from its program objects.

## Errors

`GL_INVALID_OPERATION` is generated if `pipeline` is not zero or
 a name previously returned from a call to glGenProgramPipelines
 or if such a name has been deleted by a call to
 glDeleteProgramPipelines.

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glBindProgramPipeline | - | - | - | - | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glCreateShader,
 glCreateProgram,
 glCompileShader,
 glLinkProgram,
 glGenProgramPipelines,
 glDeleteProgramPipelines,
 glIsProgramPipeline

## Copyright

Copyright 2010-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glCompileShader](glCompileShader.md), [glCreateProgram](glCreateProgram.md), [glCreateShader](glCreateShader.md), [glLinkProgram](glLinkProgram.md), [glUseProgram](glUseProgram.md).
