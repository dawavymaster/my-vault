---
title: "VkPushDescriptorSetWithTemplateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc"
license: "CC-BY-4.0"
---

# VkPushDescriptorSetWithTemplateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkPushDescriptorSetWithTemplateInfo - Structure specifying a descriptor set push operation using a descriptor update template

## C Specification

The `VkPushDescriptorSetWithTemplateInfo` structure is defined as:

```c
typedef struct VkPushDescriptorSetWithTemplateInfo {
    VkStructureType               sType;
    const void*                   pNext;
    VkDescriptorUpdateTemplate    descriptorUpdateTemplate;
    VkPipelineLayout              layout;
    uint32_t                      set;
    const void*                   pData;
} VkPushDescriptorSetWithTemplateInfo;
```

```c
typedef VkPushDescriptorSetWithTemplateInfo VkPushDescriptorSetWithTemplateInfoKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `descriptorUpdateTemplate` is a descriptor update template defining
    how to interpret the descriptor information in `pData`.
  * `layout` is a [VkPipelineLayout](VkPipelineLayout.md) object used to program the
    bindings.
    It must be compatible with the layout used to create the
    `descriptorUpdateTemplate` handle.
    If the [`dynamicPipelineLayout`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-dynamicPipelineLayout)
    feature is enabled, `layout` can be dlink:VK_NULL_HANDLE and the
    layout must be specified by chaining a [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md)
    structure off the `pNext`.
  * `set` is the set number of the descriptor set in the pipeline layout
    that will be updated.
    This must be the same number used to create the
    `descriptorUpdateTemplate` handle.
  * `pData` is a pointer to memory containing descriptors for the
    templated update.

## Description

### Valid Usage

  * 
    The `pipelineBindPoint` specified during the creation of the
    descriptor update template must be supported by the
    `commandBuffer`'s parent `VkCommandPool`'s queue family
  * 
    `pData` must be a valid pointer to memory containing one or more
    valid instances of [VkDescriptorImageInfo](VkDescriptorImageInfo.md),
    [VkDescriptorBufferInfo](VkDescriptorBufferInfo.md), or `VkBufferView` in a layout defined
    by `descriptorUpdateTemplate` when it was created with
    [vkCreateDescriptorUpdateTemplate](vkCreateDescriptorUpdateTemplate.md)
  * 
    `layout` must be compatible with the layout used to create
    `descriptorUpdateTemplate`
  * 
    `descriptorUpdateTemplate` must have been created with a
    `templateType` of
    `VK_DESCRIPTOR_UPDATE_TEMPLATE_TYPE_PUSH_DESCRIPTORS`
  * 
    `set` must be the same value used to create
    `descriptorUpdateTemplate`
  * 
    `set` must be less than
    [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md)::`setLayoutCount` provided when
    `layout` was created
  * 
    `set` must reference a valid `VkDescriptorSetLayout` handle in
    `layout`
  * 
    `set` must be the unique set number in the pipeline layout that
    uses a descriptor set layout that was created with
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_PUSH_DESCRIPTOR_BIT`

  * 
    {empty}
    If the `dynamicPipelineLayout`
    feature is not enabled,
    `layout` must be a valid [VkPipelineLayout](VkPipelineLayout.md) handle
  * 
    If `layout` is dlink:VK_NULL_HANDLE, the `pNext` chain must
    include a valid [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md) structure
  * 
    {empty}
    If the `VK_KHR_push_descriptor` extension is not enabled,
    [`pushDescriptor`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-pushDescriptor) must be enabled

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PUSH_DESCRIPTOR_SET_WITH_TEMPLATE_INFO`
*  `pNext` must be `NULL` or a pointer to a valid instance of [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  `descriptorUpdateTemplate` must be a valid `VkDescriptorUpdateTemplate` handle
*  If `layout` is not dlink:VK_NULL_HANDLE, `layout` must be a valid [VkPipelineLayout](VkPipelineLayout.md) handle
*  `pData` must be a pointer value
*  Both of `descriptorUpdateTemplate`, and `layout` that are valid handles of non-ignored parameters must have been created, allocated, or retrieved from the same `VkDevice`

## See Also

reflink:VK_KHR_maintenance6, reflink:VK_KHR_push_descriptor, reflink:VK_VERSION_1_4, `VkDescriptorUpdateTemplate`, [VkPipelineLayout](VkPipelineLayout.md), [VkStructureType](VkStructureType.md), `vkCmdPushDescriptorSetWithTemplate2`, `vkCmdPushDescriptorSetWithTemplate2`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPushDescriptorSetWithTemplateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDescriptorBufferInfo](VkDescriptorBufferInfo.md), [VkDescriptorImageInfo](VkDescriptorImageInfo.md), [VkPipelineLayout](VkPipelineLayout.md), [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md), [VkStructureType](VkStructureType.md), [vkCreateDescriptorUpdateTemplate](vkCreateDescriptorUpdateTemplate.md).
