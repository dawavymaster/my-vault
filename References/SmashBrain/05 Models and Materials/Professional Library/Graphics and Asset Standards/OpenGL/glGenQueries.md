---
title: "glGenQueries"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenQueries.xml"
license: "OPUBL-1.0"
---

# glGenQueries

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenQueries.xml). Copyright Copyright 2005 Addison-Wesley. Copyright 2010-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glGenQueries — 
 generate query object names

## C Specification

```c
void glGenQueries(GLsizei n, GLuint * ids);
```

## Parameters

**n**

Specifies the number of query object names to be generated.

**ids**

Specifies an array in which the generated query object names are stored.

## Description

`glGenQueries` returns `n` query object names in `ids`.
 There is no guarantee that the names form a contiguous set of integers;
 however, it is guaranteed that none of the returned names was in use
 immediately before the call to `glGenQueries`.

Query object names returned by a call to `glGenQueries` are not returned by
 subsequent calls, unless they are first deleted with
 glDeleteQueries.

No query objects are associated with the returned query object names until they are first used by calling
 glBeginQuery.

## Errors

`GL_INVALID_VALUE` is generated if `n` is negative.

## Associated Gets

glIsQuery

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glGenQueries | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glBeginQuery,
 glDeleteQueries,
 `glEndQuery`

## Copyright

Copyright 2005 Addison-Wesley.
 Copyright 2010-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glBeginQuery](glBeginQuery.md), [glDeleteQueries](glDeleteQueries.md).
