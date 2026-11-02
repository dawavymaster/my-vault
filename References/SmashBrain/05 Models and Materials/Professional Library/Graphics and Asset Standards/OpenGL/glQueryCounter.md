---
title: "glQueryCounter"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glQueryCounter.xml"
license: "OPUBL-1.0"
---

# glQueryCounter

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glQueryCounter.xml). Copyright Copyright 2010-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glQueryCounter — 
 record the GL time into a query object after all previous commands have reached the GL server but have not yet necessarily executed.

## C Specification

```c
void glQueryCounter(GLuint id, GLenum target);
```

## Parameters

**id**

Specify the name of a query object into which to record the GL time.

**target**

Specify the counter to query. `target` must be `GL_TIMESTAMP`.

## Description

`glQueryCounter` causes the GL to record the current time into the query object named `id`.
 `target` must be `GL_TIMESTAMP`. The time is recorded after all previous commands on the
 GL client and server state and the framebuffer have been fully realized. When the time is recorded, the query result for that object
 is marked available. `glQueryCounter` timer queries can be used within a glBeginQuery /
 `glEndQuery` block where the target is `GL_TIME_ELAPSED` and it does
 not affect the result of that query object.

## Notes

`glQueryCounter` is available only if the GL version is 3.3 or higher.

## Errors

`GL_INVALID_OPERATION` is generated if `id` is the name
 of a query object that is already in use within a glBeginQuery /
 `glEndQuery` block.

`GL_INVALID_VALUE` is generated if `id` is not the name of a query object returned
 from a previous call to glGenQueries.

`GL_INVALID_ENUM` is generated if `target` is not `GL_TIMESTAMP`.

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glQueryCounter | - | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glGenQueries,
 glBeginQuery,
 `glEndQuery`,
 glDeleteQueries,
 glGetQueryObject,
 glGetQueryiv,
 glGet

## Copyright

Copyright 2010-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glBeginQuery](glBeginQuery.md), [glDeleteQueries](glDeleteQueries.md), [glGenQueries](glGenQueries.md), [glGet](glGet.md), [glGetQueryObject](glGetQueryObject.md), [glGetQueryiv](glGetQueryiv.md).
