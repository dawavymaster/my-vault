---
title: "glGetSync"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSync.xml"
license: "OPUBL-1.0"
---

# glGetSync

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSync.xml). Copyright Copyright 2010-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glGetSynciv — 
 query the properties of a sync object

## C Specification

```c
void glGetSynciv(GLsync sync, GLenum pname, GLsizei bufSize, GLsizei *length, GLint *values);
```

## Parameters

**sync**

Specifies the sync object whose properties to query.

**pname**

Specifies the parameter whose value to retrieve from the sync object specified in `sync`.

**bufSize**

Specifies the size of the buffer whose address is given in `values`.

**length**

Specifies the address of an variable to receive the number of integers placed in `values`.

**values**

Specifies the address of an array to receive the values of the queried parameter.

## Description

`glGetSynciv` retrieves properties of a sync object. `sync` specifies the name of the sync
 object whose properties to retrieve.

On success, `glGetSynciv` replaces up to `bufSize` integers in `values` with the
 corresponding property values of the object being queried. The actual number of integers replaced is returned in the variable whose address is
 specified in `length`. If `length` is `NULL`, no length is returned.

If `pname` is `GL_OBJECT_TYPE`, a single value representing the specific type of the sync object is
 placed in `values`. The only type supported is `GL_SYNC_FENCE`.

If `pname` is `GL_SYNC_STATUS`, a single value representing the status of the sync object
 (`GL_SIGNALED` or `GL_UNSIGNALED`) is placed in `values`.

If `pname` is `GL_SYNC_CONDITION`, a single value representing the condition of the sync object
 is placed in `values`. The only condition supported is `GL_SYNC_GPU_COMMANDS_COMPLETE`.

If `pname` is `GL_SYNC_FLAGS`, a single value representing the flags with which the sync object
 was created is placed in `values`. No flags are currently supported

`flags` is
 expected to be used in future extensions to the sync objects.

.

If an error occurs, nothing will be written to `values` or `length`.

## Errors

`GL_INVALID_VALUE` is generated if `sync` is not the name of a sync object.

`GL_INVALID_ENUM` is generated if `pname` is not one of the accepted tokens.

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glGetSynciv | - | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glFenceSync,
 glWaitSync,
 glClientWaitSync

## Copyright

Copyright 2010-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glClientWaitSync](glClientWaitSync.md), [glFenceSync](glFenceSync.md), [glWaitSync](glWaitSync.md).
