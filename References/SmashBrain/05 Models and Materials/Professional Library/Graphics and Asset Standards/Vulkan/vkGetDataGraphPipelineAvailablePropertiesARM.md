---
title: "vkGetDataGraphPipelineAvailablePropertiesARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_ARM_data_graph/graphs.adoc"
license: "CC-BY-4.0"
---

# vkGetDataGraphPipelineAvailablePropertiesARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_ARM_data_graph/graphs.adoc). Copyright 2022-2025 Arm Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetDataGraphPipelineAvailablePropertiesARM - Query available properties of a data graph pipeline

## C Specification

To query the properties of a data graph pipeline that can be obtained, call:

```c
VkResult vkGetDataGraphPipelineAvailablePropertiesARM(
    VkDevice                                    device,
    const VkDataGraphPipelineInfoARM*           pPipelineInfo,
    uint32_t*                                   pPropertiesCount,
    VkDataGraphPipelinePropertyARM*             pProperties);
```

## Parameters

  * `device` is the logical device that created the data graph pipeline.
  * `pPipelineInfo` is a `VkDataGraphPipelineInfoARM` that describes
    the `VkPipeline` being queried.
  * `pPropertiesCount` is a pointer to an integer related to the number
    of properties available or queried, as described below.
  * `pProperties` is either `NULL` or a pointer to an array of
    [VkDataGraphPipelinePropertyARM](VkDataGraphPipelinePropertyARM.md) enums.

## Description

If `pProperties` is `NULL`, then the number of properties associated
with the data graph pipeline is returned in `pPropertiesCount`.
Otherwise, `pPropertiesCount` must point to a variable set by the user
to the number of elements in the `pProperties` array, and on return the
variable is overwritten with the number of enums actually written to
`pProperties`.
If `pPropertiesCount` is less than the number of properties associated
with the data graph pipeline, at most `pPropertiesCount` structures will
be written, and `VK_INCOMPLETE` will be returned instead of
`VK_SUCCESS`, to indicate that not all the available properties were
returned.

### Valid Usage
  * 
    The `dataGraphPipeline` member of `pPipelineInfo` must have
    been created with `device`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pPipelineInfo` must be a valid pointer to a valid `VkDataGraphPipelineInfoARM` structure
*  `pPropertiesCount` must be a valid pointer to a `uint32_t` value
*  If the value referenced by `pPropertiesCount` is not `0`, and `pProperties` is not `NULL`, `pProperties` must be a valid pointer to an array of `pPropertiesCount` [VkDataGraphPipelinePropertyARM](VkDataGraphPipelinePropertyARM.md) values

### Return Codes
Success::
* `VK_INCOMPLETE`
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_ARM_data_graph, `VkDataGraphPipelineInfoARM`, [VkDataGraphPipelinePropertyARM](VkDataGraphPipelinePropertyARM.md), `VkDevice`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetDataGraphPipelineAvailablePropertiesARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDataGraphPipelinePropertyARM](VkDataGraphPipelinePropertyARM.md), [VkResult](VkResult.md).
