---
title: "glClientWaitSync"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClientWaitSync.xml"
license: "OPUBL-1.0"
---

# glClientWaitSync

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClientWaitSync.xml). Copyright Copyright 2010-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glClientWaitSync — 
 block and wait for a sync object to become signaled

## C Specification

```c
GLenum glClientWaitSync(GLsync sync, GLbitfield flags, GLuint64 timeout);
```

## Parameters

**sync**

The sync object whose status to wait on.

**flags**

A bitfield controlling the command flushing behavior. `flags` may be `GL_SYNC_FLUSH_COMMANDS_BIT`.

**timeout**

The timeout, specified in nanoseconds, for which the implementation should wait for `sync` to become signaled.

## Description

`glClientWaitSync` causes the client to block and wait for the sync object specified by `sync` to become signaled. If
 `sync` is signaled when `glClientWaitSync` is called, `glClientWaitSync` returns immediately, otherwise
 it will block and wait for up to `timeout` nanoseconds for `sync` to become signaled.

The return value is one of four status values:

`GL_ALREADY_SIGNALED` indicates that `sync` was signaled at the time that `glClientWaitSync`
 was called.

`GL_TIMEOUT_EXPIRED` indicates that at least `timeout` nanoseconds passed and `sync` did not
 become signaled.

`GL_CONDITION_SATISFIED` indicates that `sync` was signaled before the timeout expired.

`GL_WAIT_FAILED` indicates that an error occurred. Additionally, an OpenGL error will be generated.

## Notes

`glClientWaitSync` is available only if the GL version is 3.2 or greater.

## Errors

`GL_INVALID_VALUE` is generated if `sync` is not the name of an existing sync object.

`GL_INVALID_VALUE` is generated if `flags` contains any unsupported flag.

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glClientWaitSync | - | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glFenceSync,
 glIsSync
 glWaitSync

## Copyright

Copyright 2010-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glFenceSync](glFenceSync.md), [glWaitSync](glWaitSync.md).
