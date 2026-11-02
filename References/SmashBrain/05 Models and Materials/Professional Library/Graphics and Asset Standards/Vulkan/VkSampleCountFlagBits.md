---
title: "VkSampleCountFlagBits"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc"
license: "CC-BY-4.0"
---

# VkSampleCountFlagBits

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkSampleCountFlagBits - Bitmask specifying sample counts supported for an image used for storage operations

## C Specification

Bits which may be set in the sample count limits returned by
[VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), as well as in other queries and structures
representing image sample counts, are:

```c
typedef enum VkSampleCountFlagBits {
    VK_SAMPLE_COUNT_1_BIT = 0x00000001,
    VK_SAMPLE_COUNT_2_BIT = 0x00000002,
    VK_SAMPLE_COUNT_4_BIT = 0x00000004,
    VK_SAMPLE_COUNT_8_BIT = 0x00000008,
    VK_SAMPLE_COUNT_16_BIT = 0x00000010,
    VK_SAMPLE_COUNT_32_BIT = 0x00000020,
    VK_SAMPLE_COUNT_64_BIT = 0x00000040,
} VkSampleCountFlagBits;
```

## Description

  * `VK_SAMPLE_COUNT_1_BIT` specifies an image with one sample per
    pixel.
  * `VK_SAMPLE_COUNT_2_BIT` specifies an image with 2 samples per pixel.
  * `VK_SAMPLE_COUNT_4_BIT` specifies an image with 4 samples per pixel.
  * `VK_SAMPLE_COUNT_8_BIT` specifies an image with 8 samples per pixel.
  * `VK_SAMPLE_COUNT_16_BIT` specifies an image with 16 samples per
    pixel.
  * `VK_SAMPLE_COUNT_32_BIT` specifies an image with 32 samples per
    pixel.
  * `VK_SAMPLE_COUNT_64_BIT` specifies an image with 64 samples per
    pixel.

## See Also

reflink:VK_VERSION_1_0, [VkAttachmentDescription](VkAttachmentDescription.md), [VkAttachmentDescription2](VkAttachmentDescription2.md), [VkAttachmentSampleCountInfoAMD](VkAttachmentSampleCountInfoAMD.md), [VkCommandBufferInheritanceRenderingInfo](VkCommandBufferInheritanceRenderingInfo.md), [VkFramebufferMixedSamplesCombinationNV](VkFramebufferMixedSamplesCombinationNV.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkMultisampledRenderToSingleSampledInfoEXT](VkMultisampledRenderToSingleSampledInfoEXT.md), `VkPhysicalDeviceFragmentShadingRateEnumsPropertiesNV`, [VkPhysicalDeviceFragmentShadingRatePropertiesKHR](VkPhysicalDeviceFragmentShadingRatePropertiesKHR.md), [VkPhysicalDeviceSparseImageFormatInfo2](VkPhysicalDeviceSparseImageFormatInfo2.md), [VkPipelineMultisampleStateCreateInfo](VkPipelineMultisampleStateCreateInfo.md), tlink:VkSampleCountFlags, [VkSampleLocationsInfoEXT](VkSampleLocationsInfoEXT.md), `vkCmdSetRasterizationSamplesEXT`, [vkCmdSetSampleMaskEXT](vkCmdSetSampleMaskEXT.md), `vkGetPhysicalDeviceMultisamplePropertiesEXT`, [vkGetPhysicalDeviceSparseImageFormatProperties](vkGetPhysicalDeviceSparseImageFormatProperties.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSampleCountFlagBits).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAttachmentDescription](VkAttachmentDescription.md), [VkAttachmentDescription2](VkAttachmentDescription2.md), [VkAttachmentSampleCountInfoAMD](VkAttachmentSampleCountInfoAMD.md), [VkCommandBufferInheritanceRenderingInfo](VkCommandBufferInheritanceRenderingInfo.md), [VkFramebufferMixedSamplesCombinationNV](VkFramebufferMixedSamplesCombinationNV.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkMultisampledRenderToSingleSampledInfoEXT](VkMultisampledRenderToSingleSampledInfoEXT.md), [VkPhysicalDeviceFragmentShadingRatePropertiesKHR](VkPhysicalDeviceFragmentShadingRatePropertiesKHR.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkPhysicalDeviceSparseImageFormatInfo2](VkPhysicalDeviceSparseImageFormatInfo2.md), [VkPipelineMultisampleStateCreateInfo](VkPipelineMultisampleStateCreateInfo.md), [VkSampleLocationsInfoEXT](VkSampleLocationsInfoEXT.md), [vkCmdSetSampleMaskEXT](vkCmdSetSampleMaskEXT.md), [vkGetPhysicalDeviceSparseImageFormatProperties](vkGetPhysicalDeviceSparseImageFormatProperties.md).
