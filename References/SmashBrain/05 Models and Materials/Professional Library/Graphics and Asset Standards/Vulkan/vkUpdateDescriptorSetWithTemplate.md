---
title: "vkUpdateDescriptorSetWithTemplate"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc"
license: "CC-BY-4.0"
---

# vkUpdateDescriptorSetWithTemplate

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkUpdateDescriptorSetWithTemplate - Update the contents of a descriptor set object using an update template

## C Specification

Once a `VkDescriptorUpdateTemplate` has been created, descriptor sets
can be updated by calling:

```c
void vkUpdateDescriptorSetWithTemplate(
    VkDevice                                    device,
    VkDescriptorSet                             descriptorSet,
    VkDescriptorUpdateTemplate                  descriptorUpdateTemplate,
    const void*                                 pData);
```

```c
void vkUpdateDescriptorSetWithTemplateKHR(
    VkDevice                                    device,
    VkDescriptorSet                             descriptorSet,
    VkDescriptorUpdateTemplate                  descriptorUpdateTemplate,
    const void*                                 pData);
```

## Parameters

  * `device` is the logical device that updates the descriptor set.
  * `descriptorSet` is the descriptor set to update.
  * `descriptorUpdateTemplate` is a `VkDescriptorUpdateTemplate`
    object specifying the update mapping between `pData` and the
    descriptor set to update.
  * `pData` is a pointer to memory containing one or more
    [VkDescriptorImageInfo](VkDescriptorImageInfo.md), [VkDescriptorBufferInfo](VkDescriptorBufferInfo.md), or
    `VkBufferView` structures
or `VkAccelerationStructureKHR`
or `VkAccelerationStructureNV`
handles
    used to write the descriptors.

## Description

### Valid Usage
  * 
    `pData` must be a valid pointer to a memory containing one or more
    valid instances of
`VkAccelerationStructureKHR` handles,
`VkAccelerationStructureNV` handles,
    [VkDescriptorImageInfo](VkDescriptorImageInfo.md), [VkDescriptorBufferInfo](VkDescriptorBufferInfo.md), or
    `VkBufferView` in a layout defined by `descriptorUpdateTemplate`
    when it was created with [vkCreateDescriptorUpdateTemplate](vkCreateDescriptorUpdateTemplate.md)
  * 
    Host access to `descriptorSet` must be
    [externally synchronized](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fundamentals-threadingbehavior)
    unless explicitly denoted otherwise for specific flags

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `descriptorSet` must be a valid `VkDescriptorSet` handle
*  `descriptorUpdateTemplate` must be a valid `VkDescriptorUpdateTemplate` handle
*  `descriptorSet` must have been created, allocated, or retrieved from `device`
*  `descriptorUpdateTemplate` must have been created, allocated, or retrieved from `device`

### API Example
```c++
struct AppBufferView {
    VkBufferView bufferView;
    uint32_t     applicationRelatedInformation;
};

struct AppDataStructure
{
    VkDescriptorImageInfo  imageInfo;          // a single image info
    VkDescriptorBufferInfo bufferInfoArray[3]; // 3 buffer infos in an array
    AppBufferView          bufferView[2];      // An application-defined structure containing a bufferView
    // ... some more application-related data
};

const VkDescriptorUpdateTemplateEntry descriptorUpdateTemplateEntries[] =
{
    // binding to a single image descriptor
    {
        .dstBinding = 0,
        .dstArrayElement = 0,
        .descriptorCount = 1,
        .descriptorType = VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER,
        .offset = offsetof(AppDataStructure, imageInfo),
        .stride = 0         // stride not required if descriptorCount is 1
    },

    // binding to an array of buffer descriptors
    {
        .dstBinding = 1,
        .dstArrayElement = 0,
        .descriptorCount = 3,
        .descriptorType = VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER,
        .offset = offsetof(AppDataStructure, bufferInfoArray),
        .stride = sizeof(VkDescriptorBufferInfo)    // descriptor buffer infos are compact
    },

    // binding to an array of buffer views
    {
        .dstBinding = 2,
        .dstArrayElement = 0,
        .descriptorCount = 2,
        .descriptorType = VK_DESCRIPTOR_TYPE_STORAGE_TEXEL_BUFFER,
        .offset = offsetof(AppDataStructure, bufferView) +
                  offsetof(AppBufferView, bufferView),
        .stride = sizeof(AppBufferView)             // bufferViews do not have to be compact
    },
};

const VkDescriptorUpdateTemplateCreateInfo createInfo =
{
    .sType = VK_STRUCTURE_TYPE_DESCRIPTOR_UPDATE_TEMPLATE_CREATE_INFO,
    .pNext = NULL,
    .flags = 0,
    .descriptorUpdateEntryCount = 3,
    .pDescriptorUpdateEntries = descriptorUpdateTemplateEntries,
    .templateType = VK_DESCRIPTOR_UPDATE_TEMPLATE_TYPE_DESCRIPTOR_SET,
    .descriptorSetLayout = myLayout,
    .pipelineBindPoint = 0,     // ignored by given templateType
    .pipelineLayout = 0,        // ignored by given templateType
    .set = 0,                   // ignored by given templateType
};

VkDescriptorUpdateTemplate myDescriptorUpdateTemplate;
myResult = vkCreateDescriptorUpdateTemplate(
    myDevice,
    &createInfo,
    NULL,
    &myDescriptorUpdateTemplate);

AppDataStructure appData;

vkUpdateDescriptorSetWithTemplate(myDevice, myDescriptorSet, myDescriptorUpdateTemplate, &appData);
```

## See Also

reflink:VK_KHR_descriptor_update_template, reflink:VK_VERSION_1_1, `VkDescriptorSet`, `VkDescriptorUpdateTemplate`, `VkDevice`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkUpdateDescriptorSetWithTemplate).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDescriptorBufferInfo](VkDescriptorBufferInfo.md), [VkDescriptorImageInfo](VkDescriptorImageInfo.md), [VkDescriptorUpdateTemplateCreateInfo](VkDescriptorUpdateTemplateCreateInfo.md), [VkDescriptorUpdateTemplateEntry](VkDescriptorUpdateTemplateEntry.md), [vkCreateDescriptorUpdateTemplate](vkCreateDescriptorUpdateTemplate.md).
