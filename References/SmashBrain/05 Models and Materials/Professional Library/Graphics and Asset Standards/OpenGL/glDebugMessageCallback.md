---
title: "glDebugMessageCallback"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDebugMessageCallback.xml"
license: "OPUBL-1.0"
---

# glDebugMessageCallback

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDebugMessageCallback.xml). Copyright Copyright 2013-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glDebugMessageCallback — 
 specify a callback to receive debugging messages from the GL

## C Specification

```c
void glDebugMessageCallback(DEBUGPROC callback, const void * userParam);
```

## Parameters

**callback**

The address of a callback function that will be called when a debug message is generated.

**userParam**

A user supplied pointer that will be passed on each invocation of `callback`.

## Description

`glDebugMessageCallback` sets the current debug output callback function to
 the function whose address is given in `callback`. The callback function
 should have the following prototype (in C), or be otherwise compatible with such a prototype:

```text
typedef void (APIENTRY *DEBUGPROC)(GLenum source,
 GLenum type,
 GLuint id,
 GLenum severity,
 GLsizei length,
 const GLchar *message,
 const void *userParam);
```

This function is defined to have the same calling convention as
 the GL API functions. In most cases this is defined as
 `APIENTRY`, although it will vary depending on
 platform, language and compiler.

Each time a debug message is generated the debug callback
 function will be invoked with `source`,
 `type`, `id`, and
 `severity` associated with the message, and
 `length` set to the length of debug message
 whose character string is in the array pointed to by
 `message`. `userParam`
 will be set to the value passed in the
 `userParam` parameter to the most recent
 call to `glDebugMessageCallback`.

## Notes

When the GL is in use remotely, the server may not be able to
 call functions in the client's address space. In such cases, the
 callback function may not be invoked and the user should
 retrieve debug messages from the context's debug message log by
 calling
 glGetDebugMessageLog.

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glDebugMessageCallback | - | - | - | - | - | - | - | - | - | ✔ | ✔ | ✔ | ✔
```

## See Also

glDebugMessageControl,
 glDebugMessageInsert,
 glGetDebugMessageLog.

## Copyright

Copyright 2013-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glDebugMessageControl](glDebugMessageControl.md), [glDebugMessageInsert](glDebugMessageInsert.md), [glGetDebugMessageLog](glGetDebugMessageLog.md).
