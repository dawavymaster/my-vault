---
title: "glFenceSync"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFenceSync.xml"
license: "OPUBL-1.0"
---

# glFenceSync

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glFenceSync.xml). Copyright Copyright 2010-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glFenceSync — 
 create a new sync object and insert it into the GL command stream

## C Specification

```c
GLsync glFenceSync(GLenum condition, GLbitfield flags);
```

## Parameters

**condition**

Specifies the condition that must be met to set the sync object's state to signaled. `condition`
 must be `GL_SYNC_GPU_COMMANDS_COMPLETE`.

**flags**

Specifies a bitwise combination of flags controlling the behavior of the sync object. No flags are presently defined
 for this operation and `flags` must be zero.

`flags` is a placeholder for anticipated future extensions of fence sync object capabilities.

## Description

`glFenceSync` creates a new fence sync object, inserts a fence command into the GL command stream and
 associates it with that sync object, and returns a non-zero name corresponding to the sync object.

When the specified `condition` of the sync object is satisfied by the fence command, the sync object
 is signaled by the GL, causing any glWaitSync,
 glClientWaitSync commands blocking in `sync`
 to unblock. No other state is affected by `glFenceSync` or by the execution
 of the associated fence command.

`condition` must be `GL_SYNC_GPU_COMMANDS_COMPLETE`. This condition is satisfied by
 completion of the fence command corresponding to the sync object and all preceding commands in the same command stream.
 The sync object will not be signaled until all effects from these commands on GL client and server state and the
 framebuffer are fully realized. Note that completion of the fence command occurs once the state of the corresponding sync
 object has been changed, but commands waiting on that sync object may not be unblocked until after the fence command completes.

## Notes

`glFenceSync` is only supported if the GL version is 3.2 or greater, or if
 the `ARB_sync` extension is supported.

## Errors

`GL_INVALID_ENUM` is generated if `condition` is not
 `GL_SYNC_GPU_COMMANDS_COMPLETE`.

`GL_INVALID_VALUE` is generated if `flags` is not zero.

Additionally, if `glFenceSync` fails, it will return zero.

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glFenceSync | - | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glDeleteSync,
 glGetSync,
 glWaitSync,
 glClientWaitSync

## Copyright

Copyright 2010-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glClientWaitSync](glClientWaitSync.md), [glDeleteSync](glDeleteSync.md), [glGetSync](glGetSync.md), [glWaitSync](glWaitSync.md).
