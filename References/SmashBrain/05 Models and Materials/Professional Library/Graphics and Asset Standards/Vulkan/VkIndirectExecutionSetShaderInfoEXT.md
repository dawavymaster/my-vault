---
title: "VkIndirectExecutionSetShaderInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/device_generated_commands/generatedcommands.adoc"
license: "CC-BY-4.0"
---

# VkIndirectExecutionSetShaderInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/device_generated_commands/generatedcommands.adoc). Copyright (c) 2019-2020 NVIDIA Corporation Copyright (c) 2024 VALVE Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkIndirectExecutionSetShaderInfoEXT - Struct specifying parameters of a newly created indirect execution set containing only shader objects

## C Specification

The `VkIndirectExecutionSetShaderInfoEXT` structure is defined as:

```c
typedef struct VkIndirectExecutionSetShaderInfoEXT {
    VkStructureType                                     sType;
    const void*                                         pNext;
    uint32_t                                            shaderCount;
    const VkShaderEXT*                                  pInitialShaders;
    const VkIndirectExecutionSetShaderLayoutInfoEXT*    pSetLayoutInfos;
    uint32_t                                            maxShaderCount;
    uint32_t                                            pushConstantRangeCount;
    const VkPushConstantRange*                          pPushConstantRanges;
} VkIndirectExecutionSetShaderInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `shaderCount` is the number of members in the `pInitialShaders`
    and `pSetLayoutInfos` arrays.
  * `pInitialShaders` is a pointer to an array containing a
    `VkShaderEXT` object for each shader stage that will be used in the
    set.
    These shaders will be automatically added to the set beginning at index
    `0`.
  * `pSetLayoutInfos` is `NULL` or a pointer to an array containing a
    [VkIndirectExecutionSetShaderLayoutInfoEXT](VkIndirectExecutionSetShaderLayoutInfoEXT.md) used by each
    corresponding `pInitialShaders` shader stage in the set.
  * `maxShaderCount` is the maximum number of shader objects stored in
    the set.
  * `pushConstantRangeCount` is the number of members in the
    `pPushConstantRanges` array.
  * `pPushConstantRanges` is a pointer to the array of
    [VkPushConstantRange](VkPushConstantRange.md) ranges used by all shaders in the set.

## Description

The characteristics of `pInitialShaders` will be used to validate all
shaders added to the set even if they are removed from the set or destroyed.

When an Indirect Execution Set created with shader objects is used,
`pInitialShaders` constitutes the initial shader state.

If `pSetLayoutInfos` is `NULL`, the descriptor layout parameters are
inherited from the shader object.

### Valid Usage
  * 
    All members of `pInitialShaders` must have a `stage` supported
    by [[VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT](VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT.md)::`supportedIndirectCommandsShaderStagesShaderBinding`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-supportedIndirectCommandsShaderStagesShaderBinding)
  * 
    `maxShaderCount` must not be zero
  * 
    `maxShaderCount` must be less than or equal to
    [VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT](VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT.md)::`maxIndirectShaderObjectCount`
  * 
    `maxShaderCount` must be greater than or equal to `shaderCount`
  * 
    The `stage` of each element in the `pInitialShaders` array must
    be unique
  * 
    Each member of `pInitialShaders` must have been created with
    `VK_SHADER_CREATE_INDIRECT_BINDABLE_BIT_EXT`
  * 
    If `pSetLayoutInfos` is not `NULL`, the descriptor layout values
    specified must be compatible with the descriptor set layouts defined at
    the creation of the shader object
  * 
    If any element of `pInitialShaders` was created with
    `VK_SHADER_CREATE_DESCRIPTOR_HEAP_BIT_EXT`, all elements of
    `pInitialShaders` must have been created with
    `VK_SHADER_CREATE_DESCRIPTOR_HEAP_BIT_EXT`
  * 
    If any element of `pInitialShaders` was created without
    `VK_SHADER_CREATE_DESCRIPTOR_HEAP_BIT_EXT`, all elements of
    `pInitialShaders` must have been created without
    `VK_SHADER_CREATE_DESCRIPTOR_HEAP_BIT_EXT`
  * 
    If elements of `pInitialShaders` were created with
    `VK_SHADER_CREATE_DESCRIPTOR_HEAP_BIT_EXT`, `pSetLayoutInfos`
    must be `NULL`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_INDIRECT_EXECUTION_SET_SHADER_INFO_EXT`
*  `pInitialShaders` must be a valid pointer to an array of `shaderCount` valid `VkShaderEXT` handles
*  If `pSetLayoutInfos` is not `NULL`, `pSetLayoutInfos` must be a valid pointer to an array of `shaderCount` valid [VkIndirectExecutionSetShaderLayoutInfoEXT](VkIndirectExecutionSetShaderLayoutInfoEXT.md) structures
*  If `pushConstantRangeCount` is not `0`, `pPushConstantRanges` must be a valid pointer to an array of `pushConstantRangeCount` valid [VkPushConstantRange](VkPushConstantRange.md) structures
*  `shaderCount` must be greater than `0`

## See Also

reflink:VK_EXT_device_generated_commands, `VkIndirectExecutionSetInfoEXT`, [VkIndirectExecutionSetShaderLayoutInfoEXT](VkIndirectExecutionSetShaderLayoutInfoEXT.md), [VkPushConstantRange](VkPushConstantRange.md), `VkShaderEXT`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkIndirectExecutionSetShaderInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkIndirectExecutionSetShaderLayoutInfoEXT](VkIndirectExecutionSetShaderLayoutInfoEXT.md), [VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT](VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT.md), [VkPushConstantRange](VkPushConstantRange.md), [VkStructureType](VkStructureType.md).
