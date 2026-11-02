---
title: "vkGetDataGraphPipelineSessionBindPointRequirementsARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_ARM_data_graph/graphs.adoc"
license: "CC-BY-4.0"
---

# vkGetDataGraphPipelineSessionBindPointRequirementsARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_ARM_data_graph/graphs.adoc). Copyright 2022-2025 Arm Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetDataGraphPipelineSessionBindPointRequirementsARM - Get the bind point requirements of a data graph pipeline session

## C Specification

To determine the bind point requirements for a data graph pipeline session,
call:

```c
VkResult vkGetDataGraphPipelineSessionBindPointRequirementsARM(
    VkDevice                                    device,
    const VkDataGraphPipelineSessionBindPointRequirementsInfoARM* pInfo,
    uint32_t*                                   pBindPointRequirementCount,
    VkDataGraphPipelineSessionBindPointRequirementARM* pBindPointRequirements);
```

## Parameters

  * `device` is the logical device that owns the data graph pipeline
    session.
  * `pInfo` is a pointer to a
    `VkDataGraphPipelineSessionBindPointRequirementsInfoARM` structure
    containing parameters for the bind point requirements query.
  * `pBindPointRequirementCount` is a pointer to an integer related to
    the number of bind points available or queried, as described below.
  * `pBindPointRequirements` is either `NULL` or a pointer to an array
    of `VkDataGraphPipelineSessionBindPointRequirementARM` structures.

## Description

If `pBindPointRequirements` is `NULL`, then the number of bind points
associated with the data graph pipeline session is returned in
`pBindPointRequirementCount`.
Otherwise, `pBindPointRequirementCount` must point to a variable set by
the user to the number of elements in the `pBindPointRequirements`
array, and on return the variable is overwritten with the number of
structures actually written to `pBindPointRequirements`.
If `pBindPointRequirementCount` is less than the number of bind points
associated with the data graph pipeline session, at most
`pBindPointRequirementCount` structures will be written, and
`VK_INCOMPLETE` will be returned instead of `VK_SUCCESS`, to
indicate that not all the required bind points were returned.

### Valid Usage
  * 
    The `session` member of `pInfo` must have been created with
    `device`
### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pInfo` must be a valid pointer to a valid `VkDataGraphPipelineSessionBindPointRequirementsInfoARM` structure
*  `pBindPointRequirementCount` must be a valid pointer to a `uint32_t` value
*  If the value referenced by `pBindPointRequirementCount` is not `0`, and `pBindPointRequirements` is not `NULL`, `pBindPointRequirements` must be a valid pointer to an array of `pBindPointRequirementCount` `VkDataGraphPipelineSessionBindPointRequirementARM` structures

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

reflink:VK_ARM_data_graph, `VkDataGraphPipelineSessionBindPointRequirementARM`, `VkDataGraphPipelineSessionBindPointRequirementsInfoARM`, `VkDevice`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetDataGraphPipelineSessionBindPointRequirementsARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkResult](VkResult.md).
