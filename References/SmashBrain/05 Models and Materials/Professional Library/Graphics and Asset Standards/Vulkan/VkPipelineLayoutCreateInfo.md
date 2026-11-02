---
title: "VkPipelineLayoutCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc"
license: "CC-BY-4.0"
---

# VkPipelineLayoutCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPipelineLayoutCreateInfo - Structure specifying the parameters of a newly created pipeline layout object

## C Specification

The `VkPipelineLayoutCreateInfo` structure is defined as:

```c
typedef struct VkPipelineLayoutCreateInfo {
    VkStructureType                 sType;
    const void*                     pNext;
    VkPipelineLayoutCreateFlags     flags;
    uint32_t                        setLayoutCount;
    const VkDescriptorSetLayout*    pSetLayouts;
    uint32_t                        pushConstantRangeCount;
    const VkPushConstantRange*      pPushConstantRanges;
} VkPipelineLayoutCreateInfo;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of `VkPipelineLayoutCreateFlagBits`
    specifying options for pipeline layout creation.
  * `setLayoutCount` is the number of descriptor sets included in the
    pipeline layout.
  * `pSetLayouts` is a pointer to an array of
    `VkDescriptorSetLayout` objects.
    The implementation must not access these objects outside of the
    duration of the command this structure is passed to.
  * `pushConstantRangeCount` is the number of push constant ranges
    included in the pipeline layout.
  * `pPushConstantRanges` is a pointer to an array of
    [VkPushConstantRange](VkPushConstantRange.md) structures defining a set of push constant
    ranges for use in a single pipeline layout.
    In addition to descriptor set layouts, a pipeline layout also describes
    how many push constants can be accessed by each stage of the pipeline.
**NOTE**
Push constants represent a high speed path to modify constant data in
pipelines that is expected to outperform memory-backed resource updates.

## Description

### Valid Usage
  * 
    `setLayoutCount` must be less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxBoundDescriptorSets`
  * 
    The total number of descriptors in descriptor set layouts
    created without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit set
    with a `descriptorType` of `VK_DESCRIPTOR_TYPE_SAMPLER` and
    `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER` accessible to any given
    shader stage across all elements of `pSetLayouts` must be less than
    or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxPerStageDescriptorSamplers`
  * 
    The total number of descriptors in descriptor set layouts
    created without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit set
    with a `descriptorType` of `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER`
    and `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER_DYNAMIC` accessible to any
    given shader stage across all elements of `pSetLayouts` must be
    less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxPerStageDescriptorUniformBuffers`
  * 
    The total number of descriptors in descriptor set layouts
    created without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit set
    with a `descriptorType` of `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER`
    and `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER_DYNAMIC` accessible to any
    given shader stage across all elements of `pSetLayouts` must be
    less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxPerStageDescriptorStorageBuffers`
  * 
    The total number of descriptors in descriptor set layouts
    created without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit set
    with a `descriptorType` of
    `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER`,
    `VK_DESCRIPTOR_TYPE_SAMPLED_IMAGE`,
    `VK_DESCRIPTOR_TYPE_SAMPLE_WEIGHT_IMAGE_QCOM`,
    `VK_DESCRIPTOR_TYPE_BLOCK_MATCH_IMAGE_QCOM`,
    and `VK_DESCRIPTOR_TYPE_UNIFORM_TEXEL_BUFFER`, accessible to any
    given shader stage across all elements of `pSetLayouts` must be
    less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxPerStageDescriptorSampledImages`
  * 
    The total number of descriptors in descriptor set layouts
    created without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit set
    with a `descriptorType` of `VK_DESCRIPTOR_TYPE_STORAGE_IMAGE`,
    and `VK_DESCRIPTOR_TYPE_STORAGE_TEXEL_BUFFER` accessible to any
    given shader stage across all elements of `pSetLayouts` must be
    less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxPerStageDescriptorStorageImages`
  * 
    The total number of descriptors in descriptor set layouts
    created without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit set
    with a `descriptorType` of `VK_DESCRIPTOR_TYPE_INPUT_ATTACHMENT`
    accessible to any given shader stage across all elements of
    `pSetLayouts` must be less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxPerStageDescriptorInputAttachments`
  * 
    The total number of bindings in descriptor set layouts
    created without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit set
    and
    with a `descriptorType` of
    `VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK` accessible to any given
    shader stage across all elements of `pSetLayouts` must be less than
    or equal to
    [VkPhysicalDeviceInlineUniformBlockProperties](VkPhysicalDeviceInlineUniformBlockProperties.md)::`maxPerStageDescriptorInlineUniformBlocks`
  * 
    The total number of descriptors with a `descriptorType` of
    `VK_DESCRIPTOR_TYPE_SAMPLER` and
    `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER` accessible to any given
    shader stage across all elements of `pSetLayouts` must be less than
    or equal to the maximum of [[VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxPerStageDescriptorSamplers`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxPerStageDescriptorSamplers) and
    [[VkPhysicalDeviceDescriptorIndexingProperties](VkPhysicalDeviceDescriptorIndexingProperties.md)::`maxPerStageDescriptorUpdateAfterBindSamplers`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxPerStageDescriptorUpdateAfterBindSamplers)
  * 
    The total number of descriptors with a `descriptorType` of
    `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER` and
    `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER_DYNAMIC` accessible to any given
    shader stage across all elements of `pSetLayouts` must be less than
    or equal to the maximum of [[VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxPerStageDescriptorUniformBuffers`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxPerStageDescriptorUniformBuffers)
    and [[VkPhysicalDeviceDescriptorIndexingProperties](VkPhysicalDeviceDescriptorIndexingProperties.md)::`maxPerStageDescriptorUpdateAfterBindUniformBuffers`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxPerStageDescriptorUpdateAfterBindUniformBuffers)
  * 
    The total number of descriptors with a `descriptorType` of
    `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER` and
    `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER_DYNAMIC` accessible to any given
    shader stage across all elements of `pSetLayouts` must be less than
    or equal to the maximum of [[VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxPerStageDescriptorStorageBuffers`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxPerStageDescriptorStorageBuffers)
    and [[VkPhysicalDeviceDescriptorIndexingProperties](VkPhysicalDeviceDescriptorIndexingProperties.md)::`maxPerStageDescriptorUpdateAfterBindStorageBuffers`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxPerStageDescriptorUpdateAfterBindStorageBuffers)
  * 
    The total number of descriptors with a `descriptorType` of
    `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER`,
    `VK_DESCRIPTOR_TYPE_SAMPLED_IMAGE`, and
    `VK_DESCRIPTOR_TYPE_UNIFORM_TEXEL_BUFFER` accessible to any given
    shader stage across all elements of `pSetLayouts` must be less than
    or equal to the maximum of [[VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxPerStageDescriptorSampledImages`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxPerStageDescriptorSampledImages)
    and [[VkPhysicalDeviceDescriptorIndexingProperties](VkPhysicalDeviceDescriptorIndexingProperties.md)::`maxPerStageDescriptorUpdateAfterBindSampledImages`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxPerStageDescriptorUpdateAfterBindSampledImages)
  * 
    The total number of descriptors with a `descriptorType` of
    `VK_DESCRIPTOR_TYPE_STORAGE_IMAGE`, and
    `VK_DESCRIPTOR_TYPE_STORAGE_TEXEL_BUFFER` accessible to any given
    shader stage across all elements of `pSetLayouts` must be less than
    or equal to the maximum of [[VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxPerStageDescriptorStorageImages`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxPerStageDescriptorStorageImages)
    and [[VkPhysicalDeviceDescriptorIndexingProperties](VkPhysicalDeviceDescriptorIndexingProperties.md)::`maxPerStageDescriptorUpdateAfterBindStorageImages`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxPerStageDescriptorUpdateAfterBindStorageImages)
  * 
    The total number of descriptors with a `descriptorType` of
    `VK_DESCRIPTOR_TYPE_INPUT_ATTACHMENT` accessible to any given shader
    stage across all elements of `pSetLayouts` must be less than or
    equal to the maximum of [[VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxPerStageDescriptorInputAttachments`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxPerStageDescriptorInputAttachments)
    and [[VkPhysicalDeviceDescriptorIndexingProperties](VkPhysicalDeviceDescriptorIndexingProperties.md)::`maxPerStageDescriptorUpdateAfterBindInputAttachments`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxPerStageDescriptorUpdateAfterBindInputAttachments)
  * 
    The total number of bindings with a `descriptorType` of
    `VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK` accessible to any given
    shader stage across all elements of `pSetLayouts` must be less than
    or equal to the maximum of
    [[VkPhysicalDeviceInlineUniformBlockProperties](VkPhysicalDeviceInlineUniformBlockProperties.md)::`maxPerStageDescriptorInlineUniformBlocks`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxPerStageDescriptorInlineUniformBlocks)
    and [[VkPhysicalDeviceInlineUniformBlockProperties](VkPhysicalDeviceInlineUniformBlockProperties.md)::`maxPerStageDescriptorUpdateAfterBindInlineUniformBlocks`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxPerStageDescriptorUpdateAfterBindInlineUniformBlocks)
  * 
    The total number of descriptors in descriptor set layouts
    created without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit set
    with a `descriptorType` of `VK_DESCRIPTOR_TYPE_SAMPLER` and
    `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER` accessible across all
    shader stages and across all elements of `pSetLayouts` must be less
    than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxDescriptorSetSamplers`
  * 
    The total number of descriptors in descriptor set layouts
    created without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit set
    with a `descriptorType` of `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER`
    accessible across all shader stages and across all elements of
    `pSetLayouts` must be less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxDescriptorSetUniformBuffers`
  * 
    If the [`maintenance7`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance7) feature is not
    enabled, the
    total number of descriptors in descriptor set layouts
    created without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit set
    with a `descriptorType` of
    `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER_DYNAMIC` accessible across all
    shader stages and across all elements of `pSetLayouts` must be less
    than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxDescriptorSetUniformBuffersDynamic`
  * 
    If the [`maintenance7`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance7) feature is enabled,
    the total number of descriptors in descriptor set layouts
    created without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit set
    with a `descriptorType` of
    `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER_DYNAMIC` accessible across all
    shader stages and across all elements of `pSetLayouts` must be less
    than or equal to [[VkPhysicalDeviceMaintenance7PropertiesKHR](VkPhysicalDeviceMaintenance7PropertiesKHR.md)::`maxDescriptorSetTotalUniformBuffersDynamic`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxDescriptorSetTotalUniformBuffersDynamic)
  * 
    The total number of descriptors in descriptor set layouts
    created without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit set
    with a `descriptorType` of `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER`
    accessible across all shader stages and across all elements of
    `pSetLayouts` must be less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxDescriptorSetStorageBuffers`
  * 
    If the [`maintenance7`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance7) feature is not
    enabled, the
    total number of descriptors in descriptor set layouts
    created without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit set
    with a `descriptorType` of
    `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER_DYNAMIC` accessible across all
    shader stages and across all elements of `pSetLayouts` must be less
    than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxDescriptorSetStorageBuffersDynamic`
  * 
    If the [`maintenance7`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance7) feature is enabled,
    the total number of descriptors in descriptor set layouts
    created without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit set
    with a `descriptorType` of
    `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER_DYNAMIC` accessible across all
    shader stages and across all elements of `pSetLayouts` must be less
    than or equal to [[VkPhysicalDeviceMaintenance7PropertiesKHR](VkPhysicalDeviceMaintenance7PropertiesKHR.md)::`maxDescriptorSetTotalStorageBuffersDynamic`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxDescriptorSetTotalStorageBuffersDynamic)
  * 
    The total number of descriptors in descriptor set layouts
    created without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit set
    with a `descriptorType` of
    `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER_DYNAMIC` or
    `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER_DYNAMIC` accessible across all
    shader stages and across all elements of `pSetLayouts` must be less
    than or equal to [[VkPhysicalDeviceMaintenance7PropertiesKHR](VkPhysicalDeviceMaintenance7PropertiesKHR.md)::`maxDescriptorSetTotalBuffersDynamic`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxDescriptorSetTotalBuffersDynamic)
  * 
    The total number of descriptors of the type
    `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER_DYNAMIC` or
    `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER_DYNAMIC` accessible across all
    shader stages and across all elements of `pSetLayouts` must be less
    than or equal to the maximum of
    [[VkPhysicalDeviceMaintenance7PropertiesKHR](VkPhysicalDeviceMaintenance7PropertiesKHR.md)::`maxDescriptorSetTotalBuffersDynamic`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxDescriptorSetTotalBuffersDynamic)
    and [[VkPhysicalDeviceMaintenance7PropertiesKHR](VkPhysicalDeviceMaintenance7PropertiesKHR.md)::`maxDescriptorSetUpdateAfterBindTotalBuffersDynamic`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxDescriptorSetUpdateAfterBindTotalBuffersDynamic)
  * 
    The total number of descriptors in descriptor set layouts
    created without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit set
    with a `descriptorType` of
    `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER`,
    `VK_DESCRIPTOR_TYPE_SAMPLED_IMAGE`, and
    `VK_DESCRIPTOR_TYPE_UNIFORM_TEXEL_BUFFER` accessible across all
    shader stages and across all elements of `pSetLayouts` must be less
    than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxDescriptorSetSampledImages`
  * 
    The total number of descriptors in descriptor set layouts
    created without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit set
    with a `descriptorType` of `VK_DESCRIPTOR_TYPE_STORAGE_IMAGE`,
    and `VK_DESCRIPTOR_TYPE_STORAGE_TEXEL_BUFFER` accessible across all
    shader stages and across all elements of `pSetLayouts` must be less
    than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxDescriptorSetStorageImages`
  * 
    The total number of descriptors in descriptor set layouts
    created without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit set
    with a `descriptorType` of `VK_DESCRIPTOR_TYPE_INPUT_ATTACHMENT`
    accessible across all shader stages and across all elements of
    `pSetLayouts` must be less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxDescriptorSetInputAttachments`
  * 
    The total number of bindings in descriptor set layouts
    created without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit set
    with a `descriptorType` of
    `VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK` accessible across all
    shader stages and across all elements of `pSetLayouts` must be less
    than or equal to
    [VkPhysicalDeviceInlineUniformBlockProperties](VkPhysicalDeviceInlineUniformBlockProperties.md)::`maxDescriptorSetInlineUniformBlocks`
  * 
    The total number of descriptors of the type
    `VK_DESCRIPTOR_TYPE_SAMPLER` and
    `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER` accessible across all
    shader stages and across all elements of `pSetLayouts` must be less
    than or equal to the maximum of [[VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxDescriptorSetSamplers`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxDescriptorSetSamplers) and
    [[VkPhysicalDeviceDescriptorIndexingProperties](VkPhysicalDeviceDescriptorIndexingProperties.md)::`maxDescriptorSetUpdateAfterBindSamplers`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxDescriptorSetUpdateAfterBindSamplers)
  * 
    The total number of descriptors of the type
    `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER` accessible across all shader
    stages and across all elements of `pSetLayouts` must be less than
    or equal to the maximum of [[VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxDescriptorSetUniformBuffers`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxDescriptorSetUniformBuffers) and
    [[VkPhysicalDeviceDescriptorIndexingProperties](VkPhysicalDeviceDescriptorIndexingProperties.md)::`maxDescriptorSetUpdateAfterBindUniformBuffers`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxDescriptorSetUpdateAfterBindUniformBuffers)
  * 
    If the [`maintenance7`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance7) feature is not
    enabled, the
    total number of descriptors of the type
    `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER_DYNAMIC` accessible across all
    shader stages and across all elements of `pSetLayouts` must be less
    than or equal to the maximum of
    [[VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxDescriptorSetUniformBuffersDynamic`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxDescriptorSetUniformBuffersDynamic)
    and [[VkPhysicalDeviceDescriptorIndexingProperties](VkPhysicalDeviceDescriptorIndexingProperties.md)::`maxDescriptorSetUpdateAfterBindUniformBuffersDynamic`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxDescriptorSetUpdateAfterBindUniformBuffersDynamic)
  * 
    If the [`maintenance7`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance7) feature is enabled,
    the total number of descriptors of the type
    `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER_DYNAMIC` accessible across all
    shader stages and across all elements of `pSetLayouts` must be less
    than or equal to the maximum of
    [[VkPhysicalDeviceMaintenance7PropertiesKHR](VkPhysicalDeviceMaintenance7PropertiesKHR.md)::`maxDescriptorSetTotalUniformBuffersDynamic`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxDescriptorSetTotalUniformBuffersDynamic)
    and [[VkPhysicalDeviceMaintenance7PropertiesKHR](VkPhysicalDeviceMaintenance7PropertiesKHR.md)::`maxDescriptorSetUpdateAfterBindTotalUniformBuffersDynamic`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxDescriptorSetUpdateAfterBindTotalUniformBuffersDynamic)
  * 
    The total number of descriptors of the type
    `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER` accessible across all shader
    stages and across all elements of `pSetLayouts` must be less than
    or equal to the maximum of [[VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxDescriptorSetStorageBuffers`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxDescriptorSetStorageBuffers) and
    [[VkPhysicalDeviceDescriptorIndexingProperties](VkPhysicalDeviceDescriptorIndexingProperties.md)::`maxDescriptorSetUpdateAfterBindStorageBuffers`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxDescriptorSetUpdateAfterBindStorageBuffers)
  * 
    If the [`maintenance7`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance7) feature is not
    enabled, the
    total number of descriptors of the type
    `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER_DYNAMIC` accessible across all
    shader stages and across all elements of `pSetLayouts` must be less
    than or equal to the maximum of
    [[VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxDescriptorSetStorageBuffersDynamic`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxDescriptorSetStorageBuffersDynamic)
    and [[VkPhysicalDeviceDescriptorIndexingProperties](VkPhysicalDeviceDescriptorIndexingProperties.md)::`maxDescriptorSetUpdateAfterBindStorageBuffersDynamic`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxDescriptorSetUpdateAfterBindStorageBuffersDynamic)
  * 
    If the [`maintenance7`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance7) feature is enabled,
    the total number of descriptors of the type
    `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER_DYNAMIC` accessible across all
    shader stages and across all elements of `pSetLayouts` must be less
    than or equal to the maximum of
    [[VkPhysicalDeviceMaintenance7PropertiesKHR](VkPhysicalDeviceMaintenance7PropertiesKHR.md)::`maxDescriptorSetTotalStorageBuffersDynamic`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxDescriptorSetTotalStorageBuffersDynamic)
    and [[VkPhysicalDeviceMaintenance7PropertiesKHR](VkPhysicalDeviceMaintenance7PropertiesKHR.md)::`maxDescriptorSetUpdateAfterBindTotalStorageBuffersDynamic`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxDescriptorSetUpdateAfterBindTotalStorageBuffersDynamic)
  * 
    The total number of descriptors of the type
    `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER`,
    `VK_DESCRIPTOR_TYPE_SAMPLED_IMAGE`, and
    `VK_DESCRIPTOR_TYPE_UNIFORM_TEXEL_BUFFER` accessible across all
    shader stages and across all elements of `pSetLayouts` must be less
    than or equal to the maximum of [[VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxDescriptorSetSampledImages`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxDescriptorSetSampledImages) and
    [[VkPhysicalDeviceDescriptorIndexingProperties](VkPhysicalDeviceDescriptorIndexingProperties.md)::`maxDescriptorSetUpdateAfterBindSampledImages`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxDescriptorSetUpdateAfterBindSampledImages)
  * 
    The total number of descriptors of the type
    `VK_DESCRIPTOR_TYPE_STORAGE_IMAGE`, and
    `VK_DESCRIPTOR_TYPE_STORAGE_TEXEL_BUFFER` accessible across all
    shader stages and across all elements of `pSetLayouts` must be less
    than or equal to the maximum of [[VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxDescriptorSetStorageImages`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxDescriptorSetStorageImages) and
    [[VkPhysicalDeviceDescriptorIndexingProperties](VkPhysicalDeviceDescriptorIndexingProperties.md)::`maxDescriptorSetUpdateAfterBindStorageImages`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxDescriptorSetUpdateAfterBindStorageImages)
  * 
    The total number of descriptors of the type
    `VK_DESCRIPTOR_TYPE_INPUT_ATTACHMENT` accessible across all shader
    stages and across all elements of `pSetLayouts` must be less than
    or equal to the maximum of [[VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxDescriptorSetInputAttachments`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxDescriptorSetInputAttachments)
    and [[VkPhysicalDeviceDescriptorIndexingProperties](VkPhysicalDeviceDescriptorIndexingProperties.md)::`maxDescriptorSetUpdateAfterBindInputAttachments`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxDescriptorSetUpdateAfterBindInputAttachments)
  * 
    The total number of bindings with a `descriptorType` of
    `VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK` accessible across all
    shader stages and across all elements of `pSetLayouts` must be less
    than or equal to the maximum of
    [[VkPhysicalDeviceInlineUniformBlockProperties](VkPhysicalDeviceInlineUniformBlockProperties.md)::`maxDescriptorSetInlineUniformBlocks`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxDescriptorSetInlineUniformBlocks)
    and [[VkPhysicalDeviceInlineUniformBlockProperties](VkPhysicalDeviceInlineUniformBlockProperties.md)::`maxDescriptorSetUpdateAfterBindInlineUniformBlocks`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxDescriptorSetUpdateAfterBindInlineUniformBlocks)
  * 
    The total number of descriptors with a `descriptorType` of
    `VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK` accessible across all
    shader stages and across all elements of `pSetLayouts` must be less
    than or equal to
    [VkPhysicalDeviceVulkan13Properties](VkPhysicalDeviceVulkan13Properties.md)::`maxInlineUniformTotalSize`
  * 
    Any two elements of `pPushConstantRanges` must not include the same
    stage in `stageFlags`
  * 
    `pSetLayouts` must not contain more than one descriptor set layout
    that was created with
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_PUSH_DESCRIPTOR_BIT` set
  * 
    The total number of bindings in descriptor set layouts created without
    the `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit
    set with a `descriptorType` of
    `VK_DESCRIPTOR_TYPE_ACCELERATION_STRUCTURE_KHR` accessible to any
    given shader stage across all elements of `pSetLayouts` must be
    less than or equal to
    [[VkPhysicalDeviceAccelerationStructurePropertiesKHR](VkPhysicalDeviceAccelerationStructurePropertiesKHR.md)::`maxPerStageDescriptorAccelerationStructures`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxPerStageDescriptorAccelerationStructures)
  * 
    The total number of bindings with a `descriptorType` of
    `VK_DESCRIPTOR_TYPE_ACCELERATION_STRUCTURE_KHR` accessible to any
    given shader stage across all elements of `pSetLayouts` must be
    less than or equal to the maximum of
    [[VkPhysicalDeviceAccelerationStructurePropertiesKHR](VkPhysicalDeviceAccelerationStructurePropertiesKHR.md)::`maxPerStageDescriptorAccelerationStructures`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxPerStageDescriptorAccelerationStructures)
    and [[VkPhysicalDeviceAccelerationStructurePropertiesKHR](VkPhysicalDeviceAccelerationStructurePropertiesKHR.md)::`maxPerStageDescriptorUpdateAfterBindAccelerationStructures`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxPerStageDescriptorUpdateAfterBindAccelerationStructures)
  * 
    The total number of bindings in descriptor set layouts created without
    the `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit
    set with a `descriptorType` of
    `VK_DESCRIPTOR_TYPE_ACCELERATION_STRUCTURE_KHR` accessible across
    all shader stages and across all elements of `pSetLayouts` must be
    less than or equal to [[VkPhysicalDeviceAccelerationStructurePropertiesKHR](VkPhysicalDeviceAccelerationStructurePropertiesKHR.md)::`maxDescriptorSetAccelerationStructures`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxDescriptorSetAccelerationStructures)
  * 
    The total number of bindings with a `descriptorType` of
    `VK_DESCRIPTOR_TYPE_ACCELERATION_STRUCTURE_KHR` accessible across
    all shader stages and across all elements of `pSetLayouts` must be
    less than or equal to the maximum of
    [[VkPhysicalDeviceAccelerationStructurePropertiesKHR](VkPhysicalDeviceAccelerationStructurePropertiesKHR.md)::`maxDescriptorSetAccelerationStructures`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxDescriptorSetAccelerationStructures)
    and [[VkPhysicalDeviceAccelerationStructurePropertiesKHR](VkPhysicalDeviceAccelerationStructurePropertiesKHR.md)::`maxDescriptorSetUpdateAfterBindAccelerationStructures`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxDescriptorSetUpdateAfterBindAccelerationStructures)
  * 
    The total number of bindings with a `descriptorType` of
    `VK_DESCRIPTOR_TYPE_ACCELERATION_STRUCTURE_NV` accessible across all
    shader stages and across all elements of `pSetLayouts` must be less
    than or equal to
    [VkPhysicalDeviceRayTracingPropertiesNV](VkPhysicalDeviceRayTracingPropertiesNV.md)::`maxDescriptorSetAccelerationStructures`
  * 
    The total number of `pImmutableSamplers` created with `flags`
    containing `VK_SAMPLER_CREATE_SUBSAMPLED_BIT_EXT` or
    `VK_SAMPLER_CREATE_SUBSAMPLED_COARSE_RECONSTRUCTION_BIT_EXT` across
    all shader stages and across all elements of `pSetLayouts` must be
    less than or equal to [[VkPhysicalDeviceFragmentDensityMap2PropertiesEXT](VkPhysicalDeviceFragmentDensityMap2PropertiesEXT.md)::`maxDescriptorSetSubsampledSamplers`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxDescriptorSetSubsampledSamplers)
  * 
    Any element of `pSetLayouts` must not have been created with the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_HOST_ONLY_POOL_BIT_EXT` bit set
  * 
    If the [`graphicsPipelineLibrary`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-graphicsPipelineLibrary) feature is not enabled, elements
    of `pSetLayouts` must be valid `VkDescriptorSetLayout` objects
  * 
    If any element of `pSetLayouts` was created with the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_DESCRIPTOR_BUFFER_BIT_EXT` bit set,
    all elements of `pSetLayouts` must have been created with the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_DESCRIPTOR_BUFFER_BIT_EXT` bit set
  * 
    The total number of descriptors in descriptor set layouts
    created without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit set
    with a `descriptorType` of `VK_DESCRIPTOR_TYPE_TENSOR_ARM`
    accessible to any given shader stage across all elements of
    `pSetLayouts` must be less than or equal to
    [VkPhysicalDeviceTensorPropertiesARM](VkPhysicalDeviceTensorPropertiesARM.md)::`maxPerStageDescriptorSetStorageTensors`
  * 
    The total number of descriptors in descriptor set layouts
    created without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit set
    with a `descriptorType` of `VK_DESCRIPTOR_TYPE_TENSOR_ARM`
    accessible across all shader stages and across all elements of
    `pSetLayouts` must be less than or equal to
    [[VkPhysicalDeviceTensorPropertiesARM](VkPhysicalDeviceTensorPropertiesARM.md)::`maxDescriptorSetStorageTensors`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxDescriptorSetStorageTensors)
  * 
    The total number of descriptors of the type
    `VK_DESCRIPTOR_TYPE_TENSOR_ARM` accessible across all shader stages
    and across all elements of `pSetLayouts` must be less than or equal
    to the maximum of [[VkPhysicalDeviceTensorPropertiesARM](VkPhysicalDeviceTensorPropertiesARM.md)::`maxDescriptorSetStorageTensors`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxDescriptorSetStorageTensors)
    and [[VkPhysicalDeviceTensorPropertiesARM](VkPhysicalDeviceTensorPropertiesARM.md)::`maxDescriptorSetUpdateAfterBindStorageTensors`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxDescriptorSetUpdateAfterBindStorageTensors)
  * 
    The total number of descriptors with a `descriptorType` of
    `VK_DESCRIPTOR_TYPE_TENSOR_ARM` accessible to any given shader stage
    across all elements of `pSetLayouts` must be less than or equal to
    the maximum of [[VkPhysicalDeviceTensorPropertiesARM](VkPhysicalDeviceTensorPropertiesARM.md)::`maxPerStageDescriptorSetStorageTensors`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxPerStageDescriptorSetStorageTensors)
    and [[VkPhysicalDeviceTensorPropertiesARM](VkPhysicalDeviceTensorPropertiesARM.md)::`maxPerStageDescriptorUpdateAfterBindStorageTensors`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxPerStageDescriptorUpdateAfterBindStorageTensors)
  * 
    If `flags` has
    `VK_PIPELINE_LAYOUT_CREATE_NO_TASK_SHADER_BIT_KHR` set, then
    `VK_PIPELINE_LAYOUT_CREATE_INDEPENDENT_SETS_BIT_EXT` must also be
    set

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PIPELINE_LAYOUT_CREATE_INFO`
*  If `flags` is not `0`, `flags` must be a valid combination of `VkPipelineLayoutCreateFlagBits` values
*  If `setLayoutCount` is not `0`, `pSetLayouts` must be a valid pointer to an array of `setLayoutCount` valid or dlink:VK_NULL_HANDLE `VkDescriptorSetLayout` handles
*  If `pushConstantRangeCount` is not `0`, `pPushConstantRanges` must be a valid pointer to an array of `pushConstantRangeCount` valid [VkPushConstantRange](VkPushConstantRange.md) structures

### Structure Chaining
Extends the structures::
  * [VkBindDescriptorBufferEmbeddedSamplersInfoEXT](VkBindDescriptorBufferEmbeddedSamplersInfoEXT.md)
  * [VkBindDescriptorSetsInfo](VkBindDescriptorSetsInfo.md)
  * [VkIndirectCommandsLayoutCreateInfoEXT](VkIndirectCommandsLayoutCreateInfoEXT.md)
  * [VkPushConstantsInfo](VkPushConstantsInfo.md)
  * [VkPushDescriptorSetInfo](VkPushDescriptorSetInfo.md)
  * [VkPushDescriptorSetWithTemplateInfo](VkPushDescriptorSetWithTemplateInfo.md)
  * [VkSetDescriptorBufferOffsetsInfoEXT](VkSetDescriptorBufferOffsetsInfoEXT.md)

## See Also

reflink:VK_VERSION_1_0, `VkDescriptorSetLayout`, tlink:VkPipelineLayoutCreateFlags, [VkPushConstantRange](VkPushConstantRange.md), [VkStructureType](VkStructureType.md), [vkCreatePipelineLayout](vkCreatePipelineLayout.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineLayoutCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBindDescriptorBufferEmbeddedSamplersInfoEXT](VkBindDescriptorBufferEmbeddedSamplersInfoEXT.md), [VkBindDescriptorSetsInfo](VkBindDescriptorSetsInfo.md), [VkIndirectCommandsLayoutCreateInfoEXT](VkIndirectCommandsLayoutCreateInfoEXT.md), [VkPhysicalDeviceAccelerationStructurePropertiesKHR](VkPhysicalDeviceAccelerationStructurePropertiesKHR.md), [VkPhysicalDeviceDescriptorIndexingProperties](VkPhysicalDeviceDescriptorIndexingProperties.md), [VkPhysicalDeviceFragmentDensityMap2PropertiesEXT](VkPhysicalDeviceFragmentDensityMap2PropertiesEXT.md), [VkPhysicalDeviceInlineUniformBlockProperties](VkPhysicalDeviceInlineUniformBlockProperties.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkPhysicalDeviceMaintenance7PropertiesKHR](VkPhysicalDeviceMaintenance7PropertiesKHR.md), [VkPhysicalDeviceRayTracingPropertiesNV](VkPhysicalDeviceRayTracingPropertiesNV.md), [VkPhysicalDeviceTensorPropertiesARM](VkPhysicalDeviceTensorPropertiesARM.md), [VkPhysicalDeviceVulkan13Properties](VkPhysicalDeviceVulkan13Properties.md), [VkPushConstantRange](VkPushConstantRange.md), [VkPushConstantsInfo](VkPushConstantsInfo.md), [VkPushDescriptorSetInfo](VkPushDescriptorSetInfo.md), [VkPushDescriptorSetWithTemplateInfo](VkPushDescriptorSetWithTemplateInfo.md), [VkSetDescriptorBufferOffsetsInfoEXT](VkSetDescriptorBufferOffsetsInfoEXT.md), [VkStructureType](VkStructureType.md), [vkCreatePipelineLayout](vkCreatePipelineLayout.md).
