---
title: "VkSampleLocationsInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/primsrast.adoc"
license: "CC-BY-4.0"
---

# VkSampleLocationsInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/primsrast.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkSampleLocationsInfoEXT - Structure specifying a set of sample locations

## C Specification

The `VkSampleLocationsInfoEXT` structure is defined as:

```c
typedef struct VkSampleLocationsInfoEXT {
    VkStructureType               sType;
    const void*                   pNext;
    VkSampleCountFlagBits         sampleLocationsPerPixel;
    VkExtent2D                    sampleLocationGridSize;
    uint32_t                      sampleLocationsCount;
    const VkSampleLocationEXT*    pSampleLocations;
} VkSampleLocationsInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `sampleLocationsPerPixel` is a [VkSampleCountFlagBits](VkSampleCountFlagBits.md) value
    specifying the number of sample locations per pixel.
  * `sampleLocationGridSize` is the size of the sample location grid to
    select custom sample locations for.
  * `sampleLocationsCount` is the number of sample locations in
    `pSampleLocations`.
  * `pSampleLocations` is a pointer to an array of
    `sampleLocationsCount` `VkSampleLocationEXT` structures.

## Description

This structure can be used either to specify the sample locations to be
used for rendering or to specify the set of sample locations an image
subresource has been last rendered with for the purposes of layout
transitions of depth/stencil images created with
`VK_IMAGE_CREATE_SAMPLE_LOCATIONS_COMPATIBLE_DEPTH_BIT_EXT`.

The sample locations in `pSampleLocations` specify
`sampleLocationsPerPixel` number of sample locations for each pixel in
the grid of the size specified in `sampleLocationGridSize`.
The sample location for sample $i$ at the pixel grid location
$(x,y)$ is taken from $`pSampleLocations`[(x {plus} y {times}
`sampleLocationGridSize`.width) {times} `sampleLocationsPerPixel`
{plus} i]$.

If the render pass has a fragment density map, the implementation will
choose the sample locations for the fragment and the contents of
`pSampleLocations` may be ignored.

### Valid Usage
  * 
    `sampleLocationsPerPixel` must be a valid
    [VkSampleCountFlagBits](VkSampleCountFlagBits.md) value that is set in
    [VkPhysicalDeviceSampleLocationsPropertiesEXT](VkPhysicalDeviceSampleLocationsPropertiesEXT.md)::`sampleLocationSampleCounts`
  * 
    `sampleLocationsCount` must equal
    $`sampleLocationsPerPixel` {times}
    `sampleLocationGridSize`.width {times}
    `sampleLocationGridSize`.height$

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_SAMPLE_LOCATIONS_INFO_EXT`
*  If `sampleLocationsCount` is not `0`, `pSampleLocations` must be a valid pointer to an array of `sampleLocationsCount` `VkSampleLocationEXT` structures

### Structure Chaining
Extends the structures::
  * [VkImageMemoryBarrier](VkImageMemoryBarrier.md)
  * [VkImageMemoryBarrier2](VkImageMemoryBarrier2.md)

## See Also

reflink:VK_EXT_sample_locations, [VkAttachmentSampleLocationsEXT](VkAttachmentSampleLocationsEXT.md), `VkExtent2D`, [VkPipelineSampleLocationsStateCreateInfoEXT](VkPipelineSampleLocationsStateCreateInfoEXT.md), [VkSampleCountFlagBits](VkSampleCountFlagBits.md), `VkSampleLocationEXT`, [VkStructureType](VkStructureType.md), [VkSubpassSampleLocationsEXT](VkSubpassSampleLocationsEXT.md), [vkCmdSetSampleLocationsEXT](vkCmdSetSampleLocationsEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSampleLocationsInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAttachmentSampleLocationsEXT](VkAttachmentSampleLocationsEXT.md), [VkImageMemoryBarrier](VkImageMemoryBarrier.md), [VkImageMemoryBarrier2](VkImageMemoryBarrier2.md), [VkPhysicalDeviceSampleLocationsPropertiesEXT](VkPhysicalDeviceSampleLocationsPropertiesEXT.md), [VkPipelineSampleLocationsStateCreateInfoEXT](VkPipelineSampleLocationsStateCreateInfoEXT.md), [VkSampleCountFlagBits](VkSampleCountFlagBits.md), [VkStructureType](VkStructureType.md), [VkSubpassSampleLocationsEXT](VkSubpassSampleLocationsEXT.md), [vkCmdSetSampleLocationsEXT](vkCmdSetSampleLocationsEXT.md).
