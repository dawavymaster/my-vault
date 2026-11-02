---
title: "glBeginConditionalRender"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBeginConditionalRender.xml"
license: "OPUBL-1.0"
---

# glBeginConditionalRender

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBeginConditionalRender.xml). Copyright Copyright 2010-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glBeginConditionalRender — 
 start conditional rendering

## C Specification

```c
void glBeginConditionalRender(GLuint id, GLenum mode);
```

```c
void glEndConditionalRender(void);
```

## Parameters for glBeginConditionalRender

**id**

Specifies the name of an occlusion query object whose results are used to determine if the rendering commands are discarded.

**mode**

Specifies how `glBeginConditionalRender` interprets the results of the occlusion query.

## Description

Conditional rendering is started using `glBeginConditionalRender` and ended using `glEndConditionalRender`.
 During conditional rendering, all vertex array commands, as well as glClear and
 glClearBuffer have no effect if the (`GL_SAMPLES_PASSED`) result
 of the query object `id` is zero, or if the (`GL_ANY_SAMPLES_PASSED`) result is `GL_FALSE`.
 The results of commands setting the current vertex state, such as glVertexAttrib are
 undefined. If the (`GL_SAMPLES_PASSED`) result is non-zero or if the (`GL_ANY_SAMPLES_PASSED`) result is
 `GL_TRUE`, such commands are not discarded. The `id` parameter to `glBeginConditionalRender`
 must be the name of a query object previously returned from a call to glGenQueries.
 `mode` specifies how the results of the query object are to be interpreted. If `mode` is
 `GL_QUERY_WAIT`, the GL waits for the results of the query to be available and then uses the results to determine if subsequent
 rendering commands are discarded. If `mode` is `GL_QUERY_NO_WAIT`, the GL may choose to unconditionally
 execute the subsequent rendering commands without waiting for the query to complete.

If `mode` is `GL_QUERY_BY_REGION_WAIT`, the GL will also wait for occlusion query results and discard
 rendering commands if the result of the occlusion query is zero. If the query result is non-zero, subsequent rendering commands are executed,
 but the GL may discard the results of the commands for any region of the framebuffer that did not contribute to the sample count in the specified
 occlusion query. Any such discarding is done in an implementation-dependent manner, but the rendering command results may not be discarded for
 any samples that contributed to the occlusion query sample count. If `mode` is `GL_QUERY_BY_REGION_NO_WAIT`,
 the GL operates as in `GL_QUERY_BY_REGION_WAIT`, but may choose to unconditionally execute the subsequent rendering commands
 without waiting for the query to complete.

## Notes

`glBeginConditionalRender` and `glEndConditionalRender` are available only if the GL version is 3.0 or greater.

The `GL_ANY_SAMPLES_PASSED` query result is available only if the GL version is 3.3 or greater.

## Errors

`GL_INVALID_VALUE` is generated if `id` is not the name of an existing query object.

`GL_INVALID_ENUM` is generated if `mode` is not one of the accepted tokens.

`GL_INVALID_OPERATION` is generated if `glBeginConditionalRender` is called while conditional rendering is active,
 or if `glEndConditionalRender` is called while conditional rendering is inactive.

`GL_INVALID_OPERATION` is generated if `id` is the name of a query object with a target other than
 `GL_SAMPLES_PASSED` or `GL_ANY_SAMPLES_PASSED`.

`GL_INVALID_OPERATION` is generated if `id` is the name of a query currently in progress.

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glBeginConditionalRender | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
glEndConditionalRender | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glGenQueries,
 glDeleteQueries,
 glBeginQuery

## Copyright

Copyright 2010-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glBeginQuery](glBeginQuery.md), [glClear](glClear.md), [glClearBuffer](glClearBuffer.md), [glDeleteQueries](glDeleteQueries.md), [glGenQueries](glGenQueries.md), [glVertexAttrib](glVertexAttrib.md).
