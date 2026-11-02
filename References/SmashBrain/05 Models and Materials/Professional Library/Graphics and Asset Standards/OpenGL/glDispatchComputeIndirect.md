---
title: "glDispatchComputeIndirect"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDispatchComputeIndirect.xml"
license: "OPUBL-1.0"
---

# glDispatchComputeIndirect

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDispatchComputeIndirect.xml). Copyright Copyright 2013-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glDispatchComputeIndirect — 
 launch one or more compute work groups using parameters stored in a buffer

## C Specification

```c
void glDispatchComputeIndirect(GLintptr indirect);
```

## Parameters

**indirect**

The offset into the buffer object currently bound to the
 `GL_DISPATCH_INDIRECT_BUFFER` buffer target at
 which the dispatch parameters are stored.

## Description

`glDispatchComputeIndirect` launches one or more compute
 work groups using parameters stored in the buffer object currently bound
 to the `GL_DISPATCH_INDIRECT_BUFFER` target.
 Each work group is processed by the active program object for the compute
 shader stage. While the individual shader invocations within a work group are
 executed as a unit, work groups are executed completely independently and in
 unspecified order. `indirect` contains the offset
 into the data store of the buffer object bound to the `GL_DISPATCH_INDIRECT_BUFFER`
 target at which the parameters are stored.

The parameters addressed by `indirect` are packed a structure,
 which takes the form (in C):

```text
typedef struct {
 uint num_groups_x;
 uint num_groups_y;
 uint num_groups_z;
 } DispatchIndirectCommand;
```

A call to `glDispatchComputeIndirect` is equivalent, assuming no
 errors are generated, to:

```text
cmd = (const DispatchIndirectCommand *)indirect;
 glDispatchCompute(cmd->num_groups_x, cmd->num_groups_y, cmd->num_groups_z);
```

Unlike glDispatchCompute,
 no error is generated if any of the `num_groups_x`,
 `num_groups_y` or `num_groups_z` members
 of the `DispatchIndirectCommand` is larger than the
 value of `GL_MAX_COMPUTE_WORK_GROUP_COUNT` for the
 corresponding dimension. In such circumstances, behavior is undefined and
 may lead to application termination.

## Errors

`GL_INVALID_OPERATION` is generated if there is no active program
 for the compute shader stage.

`GL_INVALID_VALUE` is generated if `indirect` is
 less than zero or not a multiple of four.

`GL_INVALID_OPERATION` is generated if no buffer is bound to the
 `GL_DISPATCH_INDIRECT_BUFFER` target or if the command would
 source data beyond the end of the buffer object's data store.

## Associated Gets

glGet with argument `GL_MAX_COMPUTE_WORK_GROUP_COUNT`

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glDispatchComputeIndirect | - | - | - | - | - | - | - | - | - | ✔ | ✔ | ✔ | ✔
```

## See Also

glDispatchCompute.

## Copyright

Copyright 2013-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glDispatchCompute](glDispatchCompute.md), [glGet](glGet.md).
