---
title: "glDeleteQueries"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/es3/glDeleteQueries.xml"
license: "OPUBL-1.0"
---

# glDeleteQueries

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/es3/glDeleteQueries.xml). Copyright Copyright 2005 Addison-Wesley. Copyright 2010-2015 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glDeleteQueries — 
 delete named query objects

## C Specification

```c
void glDeleteQueries(GLsizei n, const GLuint * ids);
```

## Parameters

**n**

Specifies the number of query objects to be deleted.

**ids**

Specifies an array of query objects to be deleted.

## Description

`glDeleteQueries` deletes `n` query objects named by the elements of the array `ids`.
 After a query object is deleted, its name is again unused. Unused names in `ids`
 that have been marked as used for the purposes of
 glGenQueries are marked as unused again.
 If an active query object is deleted its name immediately becomes unused, but the underlying object
 is not deleted until it is no longer active.

`glDeleteQueries` silently ignores 0's and names that do not correspond to
 existing query objects.

## Errors

`GL_INVALID_VALUE` is generated if `n` is negative.

## Associated Gets

glIsQuery

## API Version Support

```text
 | OpenGL ES API Version
Function Name | 2.0 | 3.0 | 3.1 | 3.2
glDeleteQueries | - | ✔ | ✔ | ✔
```

## See Also

glBeginQuery,
 glEndQuery,
 glGenQueries,
 glGetQueryiv,
 glGetQueryObjectuiv

## Copyright

Copyright 2005 Addison-Wesley.
 Copyright 2010-2015 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glBeginQuery](glBeginQuery.md), [glGenQueries](glGenQueries.md), [glGetQueryObjectuiv](glGetQueryObjectuiv.md), [glGetQueryiv](glGetQueryiv.md).
