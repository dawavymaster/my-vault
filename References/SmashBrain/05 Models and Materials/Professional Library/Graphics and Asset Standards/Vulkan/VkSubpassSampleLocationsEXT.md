---
title: "VkSubpassSampleLocationsEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# VkSubpassSampleLocationsEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkSubpassSampleLocationsEXT - Structure specifying the sample locations state to use for layout transitions of attachments performed after a given subpass

## C Specification

The `VkSubpassSampleLocationsEXT` structure is defined as:

WARNING: This functionality is superseded by Vulkan Version 1.4 and `VK_KHR_dynamic_rendering_local_read`. See Legacy Functionality for more information.

```c
typedef struct VkSubpassSampleLocationsEXT {
    uint32_t                    subpassIndex;
    VkSampleLocationsInfoEXT    sampleLocationsInfo;
} VkSubpassSampleLocationsEXT;
```

## Members

  * `subpassIndex` is the index of the subpass for which the sample
    locations state is provided.
  * `sampleLocationsInfo` is the sample locations state to use for the
    layout transition of the depth/stencil attachment away from the image
    layout the attachment is used with in the subpass specified in
    `subpassIndex`.

## Description

If the image referenced by the depth/stencil attachment used in the subpass
identified by `subpassIndex` was not created with
`VK_IMAGE_CREATE_SAMPLE_LOCATIONS_COMPATIBLE_DEPTH_BIT_EXT` or if the
subpass does not use a depth/stencil attachment, and
[VkPhysicalDeviceSampleLocationsPropertiesEXT](VkPhysicalDeviceSampleLocationsPropertiesEXT.md)::`variableSampleLocations`
is `VK_TRUE` then the values specified in `sampleLocationsInfo` are
ignored.

### Valid Usage
  * 
    `subpassIndex` must be less than the `subpassCount` specified
    in [VkRenderPassCreateInfo](VkRenderPassCreateInfo.md) the render pass specified by
    [VkRenderPassBeginInfo](VkRenderPassBeginInfo.md)::`renderPass` was created with

### Valid Usage (Implicit)
*  `sampleLocationsInfo` must be a valid [VkSampleLocationsInfoEXT](VkSampleLocationsInfoEXT.md) structure

## See Also

reflink:VK_EXT_sample_locations, [VkRenderPassSampleLocationsBeginInfoEXT](VkRenderPassSampleLocationsBeginInfoEXT.md), [VkSampleLocationsInfoEXT](VkSampleLocationsInfoEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSubpassSampleLocationsEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceSampleLocationsPropertiesEXT](VkPhysicalDeviceSampleLocationsPropertiesEXT.md), [VkRenderPassBeginInfo](VkRenderPassBeginInfo.md), [VkRenderPassCreateInfo](VkRenderPassCreateInfo.md), [VkRenderPassSampleLocationsBeginInfoEXT](VkRenderPassSampleLocationsBeginInfoEXT.md), [VkSampleLocationsInfoEXT](VkSampleLocationsInfoEXT.md).
