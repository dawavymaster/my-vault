---
title: "VkDescriptorUpdateTemplateCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc"
license: "CC-BY-4.0"
---

# VkDescriptorUpdateTemplateCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkDescriptorUpdateTemplateCreateInfo - Structure specifying parameters of a newly created descriptor update template

## C Specification

The `VkDescriptorUpdateTemplateCreateInfo` structure is defined as:

```c
typedef struct VkDescriptorUpdateTemplateCreateInfo {
    VkStructureType                           sType;
    const void*                               pNext;
    VkDescriptorUpdateTemplateCreateFlags     flags;
    uint32_t                                  descriptorUpdateEntryCount;
    const VkDescriptorUpdateTemplateEntry*    pDescriptorUpdateEntries;
    VkDescriptorUpdateTemplateType            templateType;
    VkDescriptorSetLayout                     descriptorSetLayout;
    VkPipelineBindPoint                       pipelineBindPoint;
    VkPipelineLayout                          pipelineLayout;
    uint32_t                                  set;
} VkDescriptorUpdateTemplateCreateInfo;
```

```c
typedef VkDescriptorUpdateTemplateCreateInfo VkDescriptorUpdateTemplateCreateInfoKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is reserved for future use.
  * `descriptorUpdateEntryCount` is the number of elements in the
    `pDescriptorUpdateEntries` array.
  * `pDescriptorUpdateEntries` is a pointer to an array of
    [VkDescriptorUpdateTemplateEntry](VkDescriptorUpdateTemplateEntry.md) structures describing the
    descriptors to be updated by the descriptor update template.
  * `templateType` specifies the type of the descriptor update template.
    If set to `VK_DESCRIPTOR_UPDATE_TEMPLATE_TYPE_DESCRIPTOR_SET` it
    can only be used to update descriptor sets with a fixed
    `descriptorSetLayout`.
    If set to `VK_DESCRIPTOR_UPDATE_TEMPLATE_TYPE_PUSH_DESCRIPTORS` it
    can only be used to push descriptor sets using the provided
    `pipelineBindPoint`, `pipelineLayout`, and `set` number.
  * `descriptorSetLayout` is the descriptor set layout used to build the
    descriptor update template.
    All descriptor sets which are going to be updated through the newly
    created descriptor update template must be created with a layout that
    matches (is the same as, or defined identically to) this layout.
    This parameter is ignored if `templateType` is not
    `VK_DESCRIPTOR_UPDATE_TEMPLATE_TYPE_DESCRIPTOR_SET`.
    The implementation must not access this object outside of the duration
    of the command this structure is passed to.
  * `pipelineBindPoint` is a `VkPipelineBindPoint` indicating the
    type of the pipeline that will use the descriptors.
    This parameter is ignored if `templateType` is not
    `VK_DESCRIPTOR_UPDATE_TEMPLATE_TYPE_PUSH_DESCRIPTORS`
  * `pipelineLayout` is a [VkPipelineLayout](VkPipelineLayout.md) object used to program
    the bindings.
    This parameter is ignored if `templateType` is not
    `VK_DESCRIPTOR_UPDATE_TEMPLATE_TYPE_PUSH_DESCRIPTORS`
  * `set` is the set number of the descriptor set in the pipeline layout
    that will be updated.
    This parameter is ignored if `templateType` is not
    `VK_DESCRIPTOR_UPDATE_TEMPLATE_TYPE_PUSH_DESCRIPTORS`

## Description

### Valid Usage
  * 
    If `templateType` is
    `VK_DESCRIPTOR_UPDATE_TEMPLATE_TYPE_DESCRIPTOR_SET`,
    `descriptorSetLayout` must be a valid `VkDescriptorSetLayout`
    handle
  * 
    If `templateType` is
    `VK_DESCRIPTOR_UPDATE_TEMPLATE_TYPE_PUSH_DESCRIPTORS`,
    and the `VK_KHR_push_descriptor` extension is not enabled,
    [`pushDescriptor`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-pushDescriptor) must be enabled
  * 
    If `templateType` is
    `VK_DESCRIPTOR_UPDATE_TEMPLATE_TYPE_PUSH_DESCRIPTORS`,
    `pipelineBindPoint` must be a valid `VkPipelineBindPoint` value
  * 
    If `templateType` is
    `VK_DESCRIPTOR_UPDATE_TEMPLATE_TYPE_PUSH_DESCRIPTORS`,
    `pipelineLayout` must be a valid [VkPipelineLayout](VkPipelineLayout.md) handle
  * 
    If `templateType` is
    `VK_DESCRIPTOR_UPDATE_TEMPLATE_TYPE_PUSH_DESCRIPTORS`, `set`
    must be the unique set number in the pipeline layout that uses a
    descriptor set layout that was created with
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_PUSH_DESCRIPTOR_BIT`
  * 
    If `templateType` is
    `VK_DESCRIPTOR_UPDATE_TEMPLATE_TYPE_DESCRIPTOR_SET`,
    `descriptorSetLayout` must not contain a binding with type
    `VK_DESCRIPTOR_TYPE_MUTABLE_EXT`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DESCRIPTOR_UPDATE_TEMPLATE_CREATE_INFO`
*  `pNext` must be `NULL`
*  `flags` must be `0`
*  `pDescriptorUpdateEntries` must be a valid pointer to an array of `descriptorUpdateEntryCount` valid [VkDescriptorUpdateTemplateEntry](VkDescriptorUpdateTemplateEntry.md) structures
*  `templateType` must be a valid `VkDescriptorUpdateTemplateType` value
*  `descriptorUpdateEntryCount` must be greater than `0`
*  Both of `descriptorSetLayout`, and `pipelineLayout` that are valid handles of non-ignored parameters must have been created, allocated, or retrieved from the same `VkDevice`

## See Also

reflink:VK_KHR_descriptor_update_template, reflink:VK_VERSION_1_1, `VkDescriptorSetLayout`, tlink:VkDescriptorUpdateTemplateCreateFlags, [VkDescriptorUpdateTemplateEntry](VkDescriptorUpdateTemplateEntry.md), `VkDescriptorUpdateTemplateType`, `VkPipelineBindPoint`, [VkPipelineLayout](VkPipelineLayout.md), [VkStructureType](VkStructureType.md), [vkCreateDescriptorUpdateTemplate](vkCreateDescriptorUpdateTemplate.md), [vkCreateDescriptorUpdateTemplate](vkCreateDescriptorUpdateTemplate.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDescriptorUpdateTemplateCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDescriptorUpdateTemplateEntry](VkDescriptorUpdateTemplateEntry.md), [VkPipelineLayout](VkPipelineLayout.md), [VkStructureType](VkStructureType.md), [vkCreateDescriptorUpdateTemplate](vkCreateDescriptorUpdateTemplate.md).
