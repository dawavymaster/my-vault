---
title: "glDeleteSync"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteSync.xml"
license: "OPUBL-1.0"
---

# glDeleteSync

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteSync.xml). Copyright Copyright 2010-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glDeleteSync — 
 delete a sync object

## C Specification

```c
void glDeleteSync(GLsync sync);
```

## Parameters

**sync**

The sync object to be deleted.

## Description

`glDeleteSync` deletes the sync object specified by `sync`. If the fence command
 corresponding to the specified sync object has completed, or if no glWaitSync
 or glClientWaitSync commands are blocking on `sync`,
 the object is deleted immediately. Otherwise, `sync` is flagged for deletion and will be deleted when
 it is no longer associated with any fence command and is no longer blocking any glWaitSync
 or glClientWaitSync command. In either case, after
 `glDeleteSync` returns, the name `sync` is invalid and can no longer be used to
 refer to the sync object.

`glDeleteSync` will silently ignore a `sync` value of zero.

## Notes

`glSync` is only supported if the GL version is 3.2 or greater, or if
 the `ARB_sync` extension is supported.

## Errors

`GL_INVALID_VALUE` is generated if `sync` is neither zero or the name of a sync object.

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glDeleteSync | - | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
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
