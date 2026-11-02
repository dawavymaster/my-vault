---
title: "LocalInvocationId"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc"
license: "CC-BY-4.0"
---

# LocalInvocationId

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
LocalInvocationId - Local invocation ID

## Description

`LocalInvocationId`::

Decorating a variable with the `LocalInvocationId` built-in decoration
will make that variable contain the location of the current
cluster culling, 
task, mesh, or
compute shader invocation within the local workgroup.
Each component ranges from zero through to the size of the workgroup in that
dimension minus one.

**NOTE**
If the size of the workgroup in a particular dimension is one, then the
`LocalInvocationId` in that dimension will be zero.
If the workgroup is effectively two-dimensional, then
`LocalInvocationId`.z will be zero.
If the workgroup is effectively one-dimensional, then both
`LocalInvocationId`.y and `LocalInvocationId`.z will be zero.

### Valid Usage
  * 
    The `LocalInvocationId` decoration must be used only within the
    `GLCompute`, `MeshEXT`, `TaskEXT`, `MeshNV`, or `TaskNV`
    {ExecutionModel}
  * 
    The variable decorated with `LocalInvocationId` must be declared
    using the `Input` {StorageClass}
  * 
    The variable decorated with `LocalInvocationId` must be declared as
    a three-component vector of 32-bit integer values

## See Also

No cross-references are available

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#LocalInvocationId).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).
