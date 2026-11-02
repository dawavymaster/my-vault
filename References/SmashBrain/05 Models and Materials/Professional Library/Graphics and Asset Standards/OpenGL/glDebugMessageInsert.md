---
title: "glDebugMessageInsert"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDebugMessageInsert.xml"
license: "OPUBL-1.0"
---

# glDebugMessageInsert

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDebugMessageInsert.xml). Copyright Copyright 2013-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glDebugMessageInsert — 
 inject an application-supplied message into the debug message queue

## C Specification

```c
void glDebugMessageInsert(GLenum source, GLenum type, GLuint id, GLenum severity, GLsizei length, const char *message);
```

## Parameters

**source**

The source of the debug message to insert.

**type**

The type of the debug message insert.

**id**

The user-supplied identifier of the message to insert.

**severity**

The severity of the debug messages to insert.

**length**

The length string contained in the character array whose address is given by `message`.

**message**

The address of a character array containing the message to insert.

## Description

`glDebugMessageInsert` inserts a user-supplied message into the
 debug output queue. `source` specifies the source that will be
 used to classify the message and must be `GL_DEBUG_SOURCE_APPLICATION`
 or `GL_DEBUG_SOURCE_THIRD_PARTY`. All other sources are reserved for
 use by the GL implementation. `type` indicates the type of the message
 to be inserted and may be one of `GL_DEBUG_TYPE_ERROR`, `GL_DEBUG_TYPE_DEPRECATED_BEHAVIOR`,
 `GL_DEBUG_TYPE_UNDEFINED_BEHAVIOR`, `GL_DEBUG_TYPE_PORTABILITY`,
 `GL_DEBUG_TYPE_PERFORMANCE`, `GL_DEBUG_TYPE_MARKER`, `GL_DEBUG_TYPE_PUSH_GROUP`, `GL_DEBUG_TYPE_POP_GROUP`, or `GL_DEBUG_TYPE_OTHER`.
 `severity` indicates the severity of the message and may be `GL_DEBUG_SEVERITY_LOW`,
 `GL_DEBUG_SEVERITY_MEDIUM`, `GL_DEBUG_SEVERITY_HIGH` or `GL_DEBUG_SEVERITY_NOTIFICATION`.
 `id` is available for application defined use and may be any value. This value
 will be recorded and used to identify the message.

`length` contains a count of the characters in the character array
 whose address is given in `message`. If `length`
 is negative then `message` is treated as a null-terminated string.
 The length of the message, whether specified explicitly or implicitly, must be less than
 or equal to the implementation defined constant `GL_MAX_DEBUG_MESSAGE_LENGTH`.

## Notes

`GL_DEBUG_TYPE_MARKER`, `GL_DEBUG_TYPE_PUSH_GROUP`, `GL_DEBUG_TYPE_POP_GROUP`, and `GL_DEBUG_SEVERITY_NOTIFICATION`
 are available only if the GL version is 4.3 or higher.

## Errors

`GL_INVALID_ENUM` is generated if any of `source`, `type`
 or `severity` is not one of the accepted interface types.

`GL_INVALID_VALUE` is generated if the length of the message is greater than the
 value of `GL_MAX_DEBUG_MESSAGE_LENGTH`.

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glDebugMessageInsert | - | - | - | - | - | - | - | - | - | ✔ | ✔ | ✔ | ✔
```

## See Also

glDebugMessageControl,
 glDebugMessageCallback,
 glGetDebugMessageLog.

## Copyright

Copyright 2013-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glDebugMessageCallback](glDebugMessageCallback.md), [glDebugMessageControl](glDebugMessageControl.md), [glGetDebugMessageLog](glGetDebugMessageLog.md).
