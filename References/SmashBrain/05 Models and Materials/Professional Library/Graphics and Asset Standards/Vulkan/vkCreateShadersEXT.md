---
title: "vkCreateShadersEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc"
license: "CC-BY-4.0"
---

# vkCreateShadersEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2021 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCreateShadersEXT - Create one or more new shaders

## C Specification

To create one or more shader objects, call:

```c
VkResult vkCreateShadersEXT(
    VkDevice                                    device,
    uint32_t                                    createInfoCount,
    const VkShaderCreateInfoEXT*                pCreateInfos,
    const VkAllocationCallbacks*                pAllocator,
    VkShaderEXT*                                pShaders);
```

## Parameters

  * `device` is the logical device that creates the shader objects.
  * `createInfoCount` is the length of the `pCreateInfos` and
    `pShaders` arrays.
  * `pCreateInfos` is a pointer to an array of
    [VkShaderCreateInfoEXT](VkShaderCreateInfoEXT.md) structures.
  * `pAllocator` controls host memory allocation as described in the
    [Memory Allocation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-allocation) chapter.
  * `pShaders` is a pointer to an array of `VkShaderEXT` handles in
    which the resulting shader objects are returned.

## Description

When this function returns, whether or not it succeeds, it is guaranteed
that every element of `pShaders` will have been overwritten by either
dlink:VK_NULL_HANDLE or a valid `VkShaderEXT` handle.

This means that whenever shader creation fails, the application can
determine which shader the returned error pertains to by locating the first
dlink:VK_NULL_HANDLE element in `pShaders`.
It also means that an application can reliably clean up from a failed call
by iterating over the `pShaders` array and destroying every element that
is not dlink:VK_NULL_HANDLE.

### Valid Usage
  * 
    If the `stage` member of any element of `pCreateInfos` is
    `VK_SHADER_STAGE_COMPUTE_BIT`, `device` must support at least
    one queue family with the `VK_QUEUE_COMPUTE_BIT` capability
  * 
    If the `stage` member of any element of `pCreateInfos` is
    `VK_SHADER_STAGE_TASK_BIT_EXT`, `VK_SHADER_STAGE_MESH_BIT_EXT`,
    `VK_SHADER_STAGE_VERTEX_BIT`,
    `VK_SHADER_STAGE_TESSELLATION_CONTROL_BIT`,
    `VK_SHADER_STAGE_TESSELLATION_EVALUATION_BIT`,
    `VK_SHADER_STAGE_GEOMETRY_BIT`, or
    `VK_SHADER_STAGE_FRAGMENT_BIT`, `device` must support at least
    one queue family with the `VK_QUEUE_GRAPHICS_BIT` capability
  * 
    The [`shaderObject`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderObject) feature must be
    enabled
  * 
    If the `flags` member of any element of `pCreateInfos` includes
    `VK_SHADER_CREATE_LINK_STAGE_BIT_EXT`, the `flags` member of all
    other elements of `pCreateInfos` whose `stage` is
    `VK_SHADER_STAGE_VERTEX_BIT`,
    `VK_SHADER_STAGE_TESSELLATION_CONTROL_BIT`,
    `VK_SHADER_STAGE_TESSELLATION_EVALUATION_BIT`,
    `VK_SHADER_STAGE_GEOMETRY_BIT`, or
    `VK_SHADER_STAGE_FRAGMENT_BIT` must also include
    `VK_SHADER_CREATE_LINK_STAGE_BIT_EXT`
  * 
    If the `flags` member of any element of `pCreateInfos` includes
    `VK_SHADER_CREATE_LINK_STAGE_BIT_EXT`, the `flags` member of all
    other elements of `pCreateInfos` whose `stage` is
    `VK_SHADER_STAGE_TASK_BIT_EXT` or `VK_SHADER_STAGE_MESH_BIT_EXT`
    must also include `VK_SHADER_CREATE_LINK_STAGE_BIT_EXT`
  * 
    If the `flags` member of any element of `pCreateInfos` whose
    `stage` is `VK_SHADER_STAGE_TASK_BIT_EXT` or
    `VK_SHADER_STAGE_MESH_BIT_EXT` includes
    `VK_SHADER_CREATE_LINK_STAGE_BIT_EXT`, there must be no member of
    `pCreateInfos` whose `flags` member includes
    `VK_SHADER_CREATE_LINK_STAGE_BIT_EXT` and whose `stage` is any
    of `VK_SHADER_STAGE_VERTEX_BIT`, `VK_SHADER_STAGE_GEOMETRY_BIT`,
    `VK_SHADER_STAGE_TESSELLATION_CONTROL_BIT`, or
    `VK_SHADER_STAGE_TESSELLATION_EVALUATION_BIT`
  * 
    If there is any element of `pCreateInfos` whose `stage` is
    `VK_SHADER_STAGE_MESH_BIT_EXT` and whose `flags` member includes
    both `VK_SHADER_CREATE_LINK_STAGE_BIT_EXT` and
    `VK_SHADER_CREATE_NO_TASK_SHADER_BIT_EXT`, there must be no element
    of `pCreateInfos` whose `stage` is
    `VK_SHADER_STAGE_TASK_BIT_EXT` and whose `flags` member includes
    `VK_SHADER_CREATE_LINK_STAGE_BIT_EXT`
  * 
    For each element of `pCreateInfos` whose `flags` member includes
    `VK_SHADER_CREATE_LINK_STAGE_BIT_EXT`, if there is any other element
    of `pCreateInfos` whose `stage` is logically later than the
    `stage` of the former and whose `flags` member also includes
    `VK_SHADER_CREATE_LINK_STAGE_BIT_EXT`, the `nextStage` of the
    former must be equal to the `stage` of the element with the
    logically earliest `stage` following the `stage` of the former
    whose `flags` member also includes
    `VK_SHADER_CREATE_LINK_STAGE_BIT_EXT`
  * 
    The `stage` member of each element of `pCreateInfos` whose
    `flags` member includes `VK_SHADER_CREATE_LINK_STAGE_BIT_EXT`
    must be unique
  * 
    The `codeType` member of all elements of `pCreateInfos` whose
    `flags` member includes `VK_SHADER_CREATE_LINK_STAGE_BIT_EXT`
    must be the same
  * 
    If `pCreateInfos` contains elements with both
    `VK_SHADER_STAGE_TESSELLATION_CONTROL_BIT` and
    `VK_SHADER_STAGE_TESSELLATION_EVALUATION_BIT`, both elements'
    `flags` include `VK_SHADER_CREATE_LINK_STAGE_BIT_EXT`, both
    elements' `codeType` is `VK_SHADER_CODE_TYPE_SPIRV_EXT`, at
    least one must contain an `OpExecutionMode` instruction specifying
    the orientation of triangles generated by the tessellator
  * 
    If `pCreateInfos` contains elements with both
    `VK_SHADER_STAGE_TESSELLATION_CONTROL_BIT` and
    `VK_SHADER_STAGE_TESSELLATION_EVALUATION_BIT`, both elements'
    `flags` include `VK_SHADER_CREATE_LINK_STAGE_BIT_EXT`, both
    elements' `codeType` is `VK_SHADER_CODE_TYPE_SPIRV_EXT`, at
    least one must contain an `OpExecutionMode` instruction specifying
    the spacing of segments on the edges of tessellated primitives
  * 
    If `pCreateInfos` contains elements with both
    `VK_SHADER_STAGE_TESSELLATION_CONTROL_BIT` and
    `VK_SHADER_STAGE_TESSELLATION_EVALUATION_BIT`, both elements'
    `flags` include `VK_SHADER_CREATE_LINK_STAGE_BIT_EXT`, both
    elements' `codeType` is `VK_SHADER_CODE_TYPE_SPIRV_EXT`, and
    both stages contain an `OpExecutionMode` instruction specifying the
    type of subdivision, they must be the same
  * 
    If `pCreateInfos` contains elements with both
    `VK_SHADER_STAGE_TESSELLATION_CONTROL_BIT` and
    `VK_SHADER_STAGE_TESSELLATION_EVALUATION_BIT`, both elements'
    `flags` include `VK_SHADER_CREATE_LINK_STAGE_BIT_EXT`, both
    elements' `codeType` is `VK_SHADER_CODE_TYPE_SPIRV_EXT`, and
    both stages contain an `OpExecutionMode` instruction specifying the
    orientation of triangles, they must be the same
  * 
    If `pCreateInfos` contains elements with both
    `VK_SHADER_STAGE_TESSELLATION_CONTROL_BIT` and
    `VK_SHADER_STAGE_TESSELLATION_EVALUATION_BIT`, both elements'
    `flags` include `VK_SHADER_CREATE_LINK_STAGE_BIT_EXT`, both
    elements' `codeType` is `VK_SHADER_CODE_TYPE_SPIRV_EXT`, and
    both stages contain an `OpExecutionMode` instruction specifying the
    spacing of segments on the edges of tessellated primitives, they must
    be the same
  * 
    If `pCreateInfos` contains elements with both
    `VK_SHADER_STAGE_TESSELLATION_CONTROL_BIT` and
    `VK_SHADER_STAGE_TESSELLATION_EVALUATION_BIT`, both elements'
    `flags` include `VK_SHADER_CREATE_LINK_STAGE_BIT_EXT`, both
    elements' `codeType` is `VK_SHADER_CODE_TYPE_SPIRV_EXT`, and
    both stages contain an `OpExecutionMode` instruction specifying the
    output patch size, they must be the same
  * 
    If `pCreateInfos` contains a `VK_SHADER_STAGE_MESH_BIT_EXT` with
    `codeType` of `VK_SHADER_CODE_TYPE_SPIRV_EXT` and
    `VK_SHADER_CREATE_NO_TASK_SHADER_BIT_EXT` is not set, then the mesh
    shader's entry point must not declare a variable with a `DrawIndex`
    `BuiltIn` decoration
  * 
    If any element of `pCreateInfos` sets
    `VK_SHADER_CREATE_DESCRIPTOR_HEAP_BIT_EXT` and includes embedded
    sampler mappings, there must be less than
    $([`maxSamplerAllocationCount`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html$limits-maxSamplerAllocationCount)
    {minus} ([`minSamplerHeapReservedRangeWithEmbedded`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-minSamplerHeapReservedRangeWithEmbedded) /
    [`samplerDescriptorSize`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-samplerDescriptorSize)))#
    `VkSampler` objects currently created on the device
  * 
    If any element of `pCreateInfos` sets
    `VK_SHADER_CREATE_DESCRIPTOR_HEAP_BIT_EXT` and includes embedded
    sampler mappings, this command must not cause the total number of
    unique embedded samplers in pipelines and shaders on this device to
    exceed [`maxDescriptorHeapEmbeddedSamplers`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxDescriptorHeapEmbeddedSamplers)
  * 
    If the `flags` member of any element of `pCreateInfos` includes
    `VK_SHADER_CREATE_LINK_STAGE_BIT_EXT` and
    `VK_SHADER_CREATE_DESCRIPTOR_HEAP_BIT_EXT`, the `flags` member
    of all other elements of `pCreateInfos` whose `stage` is
    `VK_SHADER_STAGE_VERTEX_BIT`,
    `VK_SHADER_STAGE_TESSELLATION_CONTROL_BIT`,
    `VK_SHADER_STAGE_TESSELLATION_EVALUATION_BIT`,
    `VK_SHADER_STAGE_GEOMETRY_BIT`,
    `VK_SHADER_STAGE_TASK_BIT_EXT`, `VK_SHADER_STAGE_MESH_BIT_EXT`,
    or `VK_SHADER_STAGE_FRAGMENT_BIT` must also include
    `VK_SHADER_CREATE_DESCRIPTOR_HEAP_BIT_EXT`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pCreateInfos` must be a valid pointer to an array of `createInfoCount` valid [VkShaderCreateInfoEXT](VkShaderCreateInfoEXT.md) structures
*  If `pAllocator` is not `NULL`, `pAllocator` must be a valid pointer to a valid [VkAllocationCallbacks](VkAllocationCallbacks.md) structure
*  `pShaders` must be a valid pointer to an array of `createInfoCount` `VkShaderEXT` handles
*  `createInfoCount` must be greater than `0`

### Return Codes
Success::
* `VK_INCOMPATIBLE_SHADER_BINARY_EXT`
* `VK_SUCCESS`
Failure::
* `VK_ERROR_INITIALIZATION_FAILED`
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_EXT_shader_object, [VkAllocationCallbacks](VkAllocationCallbacks.md), `VkDevice`, [VkShaderCreateInfoEXT](VkShaderCreateInfoEXT.md), `VkShaderEXT`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCreateShadersEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAllocationCallbacks](VkAllocationCallbacks.md), [VkResult](VkResult.md), [VkShaderCreateInfoEXT](VkShaderCreateInfoEXT.md).
