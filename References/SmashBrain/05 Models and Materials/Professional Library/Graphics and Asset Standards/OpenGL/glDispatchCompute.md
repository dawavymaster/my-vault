---
title: "glDispatchCompute"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDispatchCompute.xml"
license: "OPUBL-1.0"
---

# glDispatchCompute

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDispatchCompute.xml). Copyright Copyright 2013-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glDispatchCompute — 
 launch one or more compute work groups

## C Specification

```c
void glDispatchCompute(GLuint num_groups_x, GLuint num_groups_y, GLuint num_groups_z);
```

## Parameters

**num_groups_x**

The number of work groups to be launched in the X dimension.

**num_groups_y**

The number of work groups to be launched in the Y dimension.

**num_groups_z**

The number of work groups to be launched in the Z dimension.

## Description

`glDispatchCompute` launches one or more compute
 work groups. Each work group is processed by the active program object for the compute
 shader stage. While the individual shader invocations within a work group are
 executed as a unit, work groups are executed completely independently and in
 unspecified order. `num_groups_x`, `num_groups_y`
 and `num_groups_z` specify the number of local
 work groups that will be dispatched in the X, Y and Z dimensions, respectively.

## Errors

`GL_INVALID_OPERATION` is generated if there is no active program
 for the compute shader stage.

`GL_INVALID_VALUE` is generated if any of `num_groups_x`,
 `num_groups_y`, or `num_groups_z` is greater than or
 equal to the maximum work-group count for the corresponding dimension.

## Associated Gets

glGet with argument `GL_MAX_COMPUTE_WORK_GROUP_COUNT`

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glDispatchCompute | - | - | - | - | - | - | - | - | - | ✔ | ✔ | ✔ | ✔
```

## See Also

glDispatchComputeIndirect.

## Copyright

Copyright 2013-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glDispatchComputeIndirect](glDispatchComputeIndirect.md), [glGet](glGet.md).
