---
title: "vkDestroyShaderEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc"
license: "CC-BY-4.0"
---

# vkDestroyShaderEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2021 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkDestroyShaderEXT - Destroy a shader object

## C Specification

To destroy a shader object, call:

```c
void vkDestroyShaderEXT(
    VkDevice                                    device,
    VkShaderEXT                                 shader,
    const VkAllocationCallbacks*                pAllocator);
```

## Parameters

  * `device` is the logical device that destroys the shader object.
  * `shader` is the handle of the shader object to destroy.
  * `pAllocator` controls host memory allocation as described in the
    [Memory Allocation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-allocation) chapter.

## Description

Destroying a shader object used by one or more command buffers in the
[recording or executable state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#commandbuffers-lifecycle) causes those
command buffers to move into the _invalid state_.

### Valid Usage
  * 
    The [`shaderObject`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderObject) feature must be
    enabled
  * 
    All submitted commands that refer to `shader` must have completed
    execution
  * 
    If [VkAllocationCallbacks](VkAllocationCallbacks.md) were provided when `shader` was
    created, a compatible set of callbacks must be provided here
  * 
    If no [VkAllocationCallbacks](VkAllocationCallbacks.md) were provided when `shader` was
    created, `pAllocator` must be `NULL`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  If `shader` is not dlink:VK_NULL_HANDLE, `shader` must be a valid `VkShaderEXT` handle
*  If `pAllocator` is not `NULL`, `pAllocator` must be a valid pointer to a valid [VkAllocationCallbacks](VkAllocationCallbacks.md) structure
*  If `shader` is a valid handle, it must have been created, allocated, or retrieved from `device`

### {externsynctitle}
* {externsyncprefix} `shader` must be externally synchronized

## See Also

reflink:VK_EXT_shader_object, [VkAllocationCallbacks](VkAllocationCallbacks.md), `VkDevice`, `VkShaderEXT`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkDestroyShaderEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAllocationCallbacks](VkAllocationCallbacks.md).
