---
title: "SubgroupSize"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc"
license: "CC-BY-4.0"
---

# SubgroupSize

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
SubgroupSize - Size of a subgroup

## Description

`SubgroupSize`::
Decorating a variable with the `SubgroupSize` builtin decoration will
make that variable contain the implementation-dependent
[number of invocations in a subgroup](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-subgroupSize).
This value must be a power-of-two integer.
If the shader was created with [varying
subgroup size allowed](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#shaders-varying-subgroup-size), the `SubgroupSize` decorated variable will
contain the subgroup size for each subgroup that gets dispatched.
This value must be between [`minSubgroupSize`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-minSubgroupSize) and [`maxSubgroupSize`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxSubgroupSize) and must be uniform with [subgroup scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#shaders-scope-subgroup).
If the shader was created with a [required
subgroup size](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#shaders-required-subgroup-size), the `SubgroupSize` decorated variable will match that
value.
If the shader does not allow [varying
subgroup sizes](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#shaders-varying-subgroup-size), the
variable decorated with `SubgroupSize` will match [`subgroupSize`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-subgroupSize).
The maximum number of invocations that an implementation can support per
subgroup is 128.

### Valid Usage
  * 
    The variable decorated with `SubgroupSize` must be declared using
    the `Input` {StorageClass}
  * 
    The variable decorated with `SubgroupSize` must be declared as a
    scalar 32-bit integer value

## See Also

No cross-references are available

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#SubgroupSize).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).
