---
title: "VkPhysicalDeviceOpticalFlowPropertiesNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceOpticalFlowPropertiesNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPhysicalDeviceOpticalFlowPropertiesNV - Structure describing properties supported by VK_NV_optical_flow

## C Specification

The `VkPhysicalDeviceOpticalFlowPropertiesNV` structure is defined as:

```c
typedef struct VkPhysicalDeviceOpticalFlowPropertiesNV {
    VkStructureType                 sType;
    void*                           pNext;
    VkOpticalFlowGridSizeFlagsNV    supportedOutputGridSizes;
    VkOpticalFlowGridSizeFlagsNV    supportedHintGridSizes;
    VkBool32                        hintSupported;
    VkBool32                        costSupported;
    VkBool32                        bidirectionalFlowSupported;
    VkBool32                        globalFlowSupported;
    uint32_t                        minWidth;
    uint32_t                        minHeight;
    uint32_t                        maxWidth;
    uint32_t                        maxHeight;
    uint32_t                        maxNumRegionsOfInterest;
} VkPhysicalDeviceOpticalFlowPropertiesNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  *  `supportedOutputGridSizes` are
    the supported tlink:VkOpticalFlowGridSizeFlagsNV which can be specified
    in [VkOpticalFlowSessionCreateInfoNV](VkOpticalFlowSessionCreateInfoNV.md)::`outputGridSize`.
  *  `supportedHintGridSizes` are the
    supported tlink:VkOpticalFlowGridSizeFlagsNV which can be specified in
    [VkOpticalFlowSessionCreateInfoNV](VkOpticalFlowSessionCreateInfoNV.md)::`hintGridSize`.
  *  `hintSupported` is a boolean describing
    whether using hint flow vector map is supported in an optical flow
    session.
  *  `costSupported` is a boolean describing
    whether cost map generation is supported in an optical flow session.
  *  `bidirectionalFlowSupported`
    is a boolean describing whether bi-directional flow generation is
    supported in an optical flow session.
  *  `globalFlowSupported` is a boolean
    describing whether global flow vector map generation is supported in an
    optical flow session.
  *  `minWidth` is the minimum width in pixels for
    images used in an optical flow session.
  *  `minHeight` is the minimum height in pixels for
    images used in an optical flow session.
  *  `maxWidth` is the maximum width in pixels for
    images used in an optical flow session.
  *  `maxHeight` is the maximum height in pixels for
    images used in an optical flow session.
  *  `maxNumRegionsOfInterest` is the
    maximum number of regions of interest which can be used in an optical
    flow session.
    If `maxNumRegionsOfInterest` is 0, regions of interest are not
    supported in an optical flow session.

## Description

If the `VkPhysicalDeviceOpticalFlowPropertiesNV` structure is included in the `pNext` chain of the
[VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md) structure passed to
`vkGetPhysicalDeviceProperties2`, it is filled in with each
corresponding implementation-dependent property.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_OPTICAL_FLOW_PROPERTIES_NV`

### Structure Chaining
Extends the structure::
  * [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md)

## See Also

reflink:VK_NV_optical_flow, `VkBool32`, tlink:VkOpticalFlowGridSizeFlagsNV, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceOpticalFlowPropertiesNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkOpticalFlowSessionCreateInfoNV](VkOpticalFlowSessionCreateInfoNV.md), [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md), [VkStructureType](VkStructureType.md).
