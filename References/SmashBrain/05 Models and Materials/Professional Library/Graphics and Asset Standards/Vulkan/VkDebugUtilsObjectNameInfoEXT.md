---
title: "VkDebugUtilsObjectNameInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc"
license: "CC-BY-4.0"
---

# VkDebugUtilsObjectNameInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDebugUtilsObjectNameInfoEXT - Specify parameters of a name to give to an object

## C Specification

The `VkDebugUtilsObjectNameInfoEXT` structure is defined as:

```c
typedef struct VkDebugUtilsObjectNameInfoEXT {
    VkStructureType    sType;
    const void*        pNext;
    VkObjectType       objectType;
    uint64_t           objectHandle;
    const char*        pObjectName;
} VkDebugUtilsObjectNameInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `objectType` is a `VkObjectType` specifying the type of the
    object to be named.
  * `objectHandle` is the object to be named.
  * `pObjectName` is either `NULL` or a null-terminated UTF-8 string
    specifying the name to apply to `objectHandle`.

## Description

Applications may change the name associated with an object simply by
calling `vkSetDebugUtilsObjectNameEXT` again with a new string.
If `pObjectName` is either `NULL` or an empty string, then any
previously set name is removed.

The [`graphicsPipelineLibrary`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-graphicsPipelineLibrary)
feature allows the specification of pipelines without the creation of
`VkShaderModule` objects beforehand.
In order to continue to allow naming these shaders independently,
`VkDebugUtilsObjectNameInfoEXT` can be included in the `pNext`
chain of [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md), which associates a static
name with that particular shader.

This structure can be included in the `pNext` chain of
[VkResourceDescriptorInfoEXT](VkResourceDescriptorInfoEXT.md) or [VkSamplerCreateInfo](VkSamplerCreateInfo.md) to label a
descriptor or embedded sampler.
This structure may be ignored when included in the `pNext` chain of
[VkSamplerCreateInfo](VkSamplerCreateInfo.md) when creating a sampler object.
The label must remain valid while the descriptor is valid; it may be
discarded if it becomes invalid.

### Valid Usage
  * 
    If `objectType` is `VK_OBJECT_TYPE_UNKNOWN`, `objectHandle`
    must not be dlink:VK_NULL_HANDLE
  * 
    If `objectType` is not `VK_OBJECT_TYPE_UNKNOWN`,
    `objectHandle` must be dlink:VK_NULL_HANDLE or a valid Vulkan
    handle of the type associated with `objectType` as defined in the
    [`VkObjectType` and Vulkan Handle
    Relationship](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#debugging-object-types) table

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DEBUG_UTILS_OBJECT_NAME_INFO_EXT`
*  `objectType` must be a valid `VkObjectType` value
*  If `pObjectName` is not `NULL`, `pObjectName` must be a null-terminated UTF-8 string

### Structure Chaining
Extends the structures::
  * [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md)
  * [VkResourceDescriptorInfoEXT](VkResourceDescriptorInfoEXT.md)
  * [VkSamplerCreateInfo](VkSamplerCreateInfo.md)

## See Also

reflink:VK_EXT_debug_utils, [VkDebugUtilsMessengerCallbackDataEXT](VkDebugUtilsMessengerCallbackDataEXT.md), `VkObjectType`, [VkStructureType](VkStructureType.md), `vkSetDebugUtilsObjectNameEXT`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDebugUtilsObjectNameInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDebugUtilsMessengerCallbackDataEXT](VkDebugUtilsMessengerCallbackDataEXT.md), [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md), [VkResourceDescriptorInfoEXT](VkResourceDescriptorInfoEXT.md), [VkSamplerCreateInfo](VkSamplerCreateInfo.md), [VkStructureType](VkStructureType.md).
