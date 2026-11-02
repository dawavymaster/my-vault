---
title: "VkPushConstantsInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc"
license: "CC-BY-4.0"
---

# VkPushConstantsInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkPushConstantsInfo - Structure specifying a push constant update operation

## C Specification

The `VkPushConstantsInfo` structure is defined as:

```c
typedef struct VkPushConstantsInfo {
    VkStructureType       sType;
    const void*           pNext;
    VkPipelineLayout      layout;
    VkShaderStageFlags    stageFlags;
    uint32_t              offset;
    uint32_t              size;
    const void*           pValues;
} VkPushConstantsInfo;
```

```c
typedef VkPushConstantsInfo VkPushConstantsInfoKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `layout` is the pipeline layout used to program the push constant
    updates.
    If the [`dynamicPipelineLayout`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-dynamicPipelineLayout)
    feature is enabled, `layout` can be dlink:VK_NULL_HANDLE and the
    layout must be specified by chaining a [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md)
    structure off the `pNext`.
  * `stageFlags` is a bitmask of [VkShaderStageFlagBits](VkShaderStageFlagBits.md) specifying
    the shader stages that will use the push constants in the updated range.
  * `offset` is the start offset of the push constant range to update,
    in units of bytes.
  * `size` is the size of the push constant range to update, in units of
    bytes.
  * `pValues` is a pointer to an array of `size` bytes containing
    the new push constant values.

## Description

### Valid Usage

  * 
    For each byte in the range specified by `offset` and `size` and
    for each shader stage in `stageFlags`, there must be a push
    constant range in `layout` that includes that byte and that stage
  * 
    For each byte in the range specified by `offset` and `size` and
    for each push constant range that overlaps that byte, `stageFlags`
    must include all stages in that push constant range's
    [VkPushConstantRange](VkPushConstantRange.md)::`stageFlags`
  * 
    `offset` must be a multiple of `4`
  * 
    `size` must be a multiple of `4`
  * 
    `offset` must be less than
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxPushConstantsSize`
  * 
    `size` must be less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxPushConstantsSize` minus
    `offset`

  * 
    {empty}
    If the `dynamicPipelineLayout`
    feature is not enabled,
    `layout` must be a valid [VkPipelineLayout](VkPipelineLayout.md) handle
  * 
    If `layout` is dlink:VK_NULL_HANDLE, the `pNext` chain must
    include a valid [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md) structure

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PUSH_CONSTANTS_INFO`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md) or [VkPushConstantBankInfoNV](VkPushConstantBankInfoNV.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `layout` is not dlink:VK_NULL_HANDLE, `layout` must be a valid [VkPipelineLayout](VkPipelineLayout.md) handle
*  `stageFlags` must be a valid combination of [VkShaderStageFlagBits](VkShaderStageFlagBits.md) values
*  `pValues` must be a valid pointer to an array of `size` bytes
*  `size` must be greater than `0`

## See Also

reflink:VK_KHR_maintenance6, reflink:VK_VERSION_1_4, [VkPipelineLayout](VkPipelineLayout.md), tlink:VkShaderStageFlags, [VkStructureType](VkStructureType.md), `vkCmdPushConstants2`, `vkCmdPushConstants2`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPushConstantsInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkPipelineLayout](VkPipelineLayout.md), [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md), [VkPushConstantBankInfoNV](VkPushConstantBankInfoNV.md), [VkPushConstantRange](VkPushConstantRange.md), [VkShaderStageFlagBits](VkShaderStageFlagBits.md), [VkStructureType](VkStructureType.md).
