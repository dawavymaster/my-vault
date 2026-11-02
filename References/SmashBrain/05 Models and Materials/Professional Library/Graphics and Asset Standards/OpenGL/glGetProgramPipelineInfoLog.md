---
title: "glGetProgramPipelineInfoLog"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgramPipelineInfoLog.xml"
license: "OPUBL-1.0"
---

# glGetProgramPipelineInfoLog

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgramPipelineInfoLog.xml). Copyright Copyright 2010-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glGetProgramPipelineInfoLog — 
 retrieve the info log string from a program pipeline object

## C Specification

```c
void glGetProgramPipelineInfoLog(GLuint pipeline, GLsizei bufSize, GLsizei *length, GLchar *infoLog);
```

## Parameters

**pipeline**

Specifies the name of a program pipeline object from which to retrieve the info log.

**bufSize**

Specifies the maximum number of characters, including the null terminator, that may be written into `infoLog`.

**length**

Specifies the address of a variable into which will be written the number of characters written into `infoLog`.

**infoLog**

Specifies the address of an array of characters into which will be written the info log for `pipeline`.

## Description

`glGetProgramPipelineInfoLog` retrieves the info log for the program
 pipeline object `pipeline`. The info log, including its null terminator,
 is written into the array of characters whose address is given by `infoLog`.
 The maximum number of characters that may be written into `infoLog`
 is given by `bufSize`, and the actual number of characters written
 into `infoLog` is returned in the integer whose address is given
 by `length`. If `length` is `NULL`,
 no length is returned.

The actual length of the info log for the program pipeline may be determined by calling
 glGetProgramPipeline with
 `pname` set to `GL_INFO_LOG_LENGTH`.

## Errors

`GL_INVALID_OPERATION` is generated if `pipeline` is not
 a name previously returned from a call to glGenProgramPipelines
 or if such a name has been deleted by a call to
 glDeleteProgramPipelines.

## Associated Gets

glGetProgramPipeline
 with parameter `GL_INFO_LOG_LENGTH`.

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glGetProgramPipelineInfoLog | - | - | - | - | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glGenProgramPipelines,
 glBindProgramPipeline,
 glDeleteProgramPipelines,
 glGetProgramPipeline

## Copyright

Copyright 2010-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glBindProgramPipeline](glBindProgramPipeline.md), [glGetProgramPipeline](glGetProgramPipeline.md).
