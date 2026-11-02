---
title: "vkCreateDescriptorUpdateTemplate"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc"
license: "CC-BY-4.0"
---

# vkCreateDescriptorUpdateTemplate

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkCreateDescriptorUpdateTemplate - Create a new descriptor update template

## C Specification

Updating a large `VkDescriptorSet` array can be an expensive operation
since an application must specify one [VkWriteDescriptorSet](VkWriteDescriptorSet.md) structure
for each descriptor or descriptor array to update, each of which
re-specifies the same state when updating the same descriptor in multiple
descriptor sets.
For cases when an application wishes to update the same set of descriptors
in multiple descriptor sets allocated using the same
`VkDescriptorSetLayout`, [vkUpdateDescriptorSetWithTemplate](vkUpdateDescriptorSetWithTemplate.md) can be
used as a replacement for [vkUpdateDescriptorSets](vkUpdateDescriptorSets.md).

`VkDescriptorUpdateTemplate` allows implementations to convert a set of
descriptor update operations on a single descriptor set to an internal
format.
In conjunction with
[vkCmdPushDescriptorSetWithTemplate](vkCmdPushDescriptorSetWithTemplate.md) or
[vkUpdateDescriptorSetWithTemplate](vkUpdateDescriptorSetWithTemplate.md), this can be more efficient
compared to calling
[vkCmdPushDescriptorSet](vkCmdPushDescriptorSet.md) or
[vkUpdateDescriptorSets](vkUpdateDescriptorSets.md).
The descriptors themselves are not specified in the
`VkDescriptorUpdateTemplate`, rather, offsets into an application
provided pointer to host memory are specified, which are combined with a
pointer passed to
[vkCmdPushDescriptorSetWithTemplate](vkCmdPushDescriptorSetWithTemplate.md) or
[vkUpdateDescriptorSetWithTemplate](vkUpdateDescriptorSetWithTemplate.md).
This allows large batches of updates to be executed without having to
convert application data structures into a strictly-defined Vulkan data
structure.

To create a descriptor update template, call:

```c
VkResult vkCreateDescriptorUpdateTemplate(
    VkDevice                                    device,
    const VkDescriptorUpdateTemplateCreateInfo* pCreateInfo,
    const VkAllocationCallbacks*                pAllocator,
    VkDescriptorUpdateTemplate*                 pDescriptorUpdateTemplate);
```

```c
VkResult vkCreateDescriptorUpdateTemplateKHR(
    VkDevice                                    device,
    const VkDescriptorUpdateTemplateCreateInfo* pCreateInfo,
    const VkAllocationCallbacks*                pAllocator,
    VkDescriptorUpdateTemplate*                 pDescriptorUpdateTemplate);
```

## Parameters

  * `device` is the logical device that creates the descriptor update
    template.
  * `pCreateInfo` is a pointer to a
    [VkDescriptorUpdateTemplateCreateInfo](VkDescriptorUpdateTemplateCreateInfo.md) structure specifying the set
    of descriptors to update with a single call to
[vkCmdPushDescriptorSetWithTemplate](vkCmdPushDescriptorSetWithTemplate.md) or
    [vkUpdateDescriptorSetWithTemplate](vkUpdateDescriptorSetWithTemplate.md).
  * `pAllocator` controls host memory allocation as described in the
    [Memory Allocation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-allocation) chapter.
  * `pDescriptorUpdateTemplate` is a pointer to a
    `VkDescriptorUpdateTemplate` handle in which the resulting
    descriptor update template object is returned.

## Description

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pCreateInfo` must be a valid pointer to a valid [VkDescriptorUpdateTemplateCreateInfo](VkDescriptorUpdateTemplateCreateInfo.md) structure
*  If `pAllocator` is not `NULL`, `pAllocator` must be a valid pointer to a valid [VkAllocationCallbacks](VkAllocationCallbacks.md) structure
*  `pDescriptorUpdateTemplate` must be a valid pointer to a `VkDescriptorUpdateTemplate` handle
*  The device must have been created with at least `1` queue

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_KHR_descriptor_update_template, reflink:VK_VERSION_1_1, [VkAllocationCallbacks](VkAllocationCallbacks.md), `VkDescriptorUpdateTemplate`, [VkDescriptorUpdateTemplateCreateInfo](VkDescriptorUpdateTemplateCreateInfo.md), `VkDevice`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCreateDescriptorUpdateTemplate).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAllocationCallbacks](VkAllocationCallbacks.md), [VkDescriptorUpdateTemplateCreateInfo](VkDescriptorUpdateTemplateCreateInfo.md), [VkResult](VkResult.md), [VkWriteDescriptorSet](VkWriteDescriptorSet.md), [vkCmdPushDescriptorSet](vkCmdPushDescriptorSet.md), [vkCmdPushDescriptorSetWithTemplate](vkCmdPushDescriptorSetWithTemplate.md), [vkUpdateDescriptorSetWithTemplate](vkUpdateDescriptorSetWithTemplate.md), [vkUpdateDescriptorSets](vkUpdateDescriptorSets.md).
