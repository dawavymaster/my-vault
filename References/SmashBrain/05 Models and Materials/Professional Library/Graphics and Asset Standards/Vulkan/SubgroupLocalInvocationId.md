---
title: "SubgroupLocalInvocationId"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc"
license: "CC-BY-4.0"
---

# SubgroupLocalInvocationId

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
SubgroupLocalInvocationId - ID of the invocation within a subgroup

## Description

`SubgroupLocalInvocationId`::
Decorating a variable with the `SubgroupLocalInvocationId` builtin
decoration will make that variable contain the index of the invocation
within the subgroup.
This variable is in range [0,`SubgroupSize`-1].

**NOTE**
There is no direct relationship between `SubgroupLocalInvocationId` and
`LocalInvocationId` or `LocalInvocationIndex`.
If the shader was created with [full subgroups](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#shaders-full-subgroups),
applications can compute their own local invocation index to serve the same
purpose:

$index = `SubgroupLocalInvocationId` + `SubgroupId` {times}
`SubgroupSize`$

If full subgroups are not enabled, some subgroups may be dispatched with
inactive invocations that do not correspond to a local workgroup invocation,
making the value of $index$ unreliable.

### Valid Usage
  * 
    The variable decorated with `SubgroupLocalInvocationId` must be
    declared using the `Input` {StorageClass}
  * 
    The variable decorated with `SubgroupLocalInvocationId` must be
    declared as a scalar 32-bit integer value

## See Also

No cross-references are available

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#SubgroupLocalInvocationId).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).
