---
title: "VkOpticalFlowSessionCreateInfoNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_NV_optical_flow/optical_flow.adoc"
license: "CC-BY-4.0"
---

# VkOpticalFlowSessionCreateInfoNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_NV_optical_flow/optical_flow.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkOpticalFlowSessionCreateInfoNV - Structure specifying parameters of a newly created optical flow session

## C Specification

The `VkOpticalFlowSessionCreateInfoNV` structure is defined as:

```c
typedef struct VkOpticalFlowSessionCreateInfoNV {
    VkStructureType                      sType;
    void*                                pNext;
    uint32_t                             width;
    uint32_t                             height;
    VkFormat                             imageFormat;
    VkFormat                             flowVectorFormat;
    VkFormat                             costFormat;
    VkOpticalFlowGridSizeFlagsNV         outputGridSize;
    VkOpticalFlowGridSizeFlagsNV         hintGridSize;
    VkOpticalFlowPerformanceLevelNV      performanceLevel;
    VkOpticalFlowSessionCreateFlagsNV    flags;
} VkOpticalFlowSessionCreateInfoNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `width` is the width in pixels of the input or reference frame to be
    bound to this optical flow session.
  * `height` is the height in pixels of the input or reference frame to
    be bound to this optical flow session.
  * `imageFormat` is the [VkFormat](VkFormat.md) of the input and reference frame
    to be bound to this optical flow session.
  * `flowVectorFormat` is the [VkFormat](VkFormat.md) of the flow vector maps
    (output or hint) to be bound to this optical flow session.
  * `costFormat` is the [VkFormat](VkFormat.md) of the cost maps to be bound to
    this optical flow session.
  * `outputGridSize` is exactly one bit of
    tlink:VkOpticalFlowGridSizeFlagsNV specifying the grid size of the
    output flow and cost maps to be bound to this optical flow session.
    The size of the output flow and cost maps is determined by
    `VkOpticalFlowSessionCreateInfoNV`::`width` and
    `VkOpticalFlowSessionCreateInfoNV`::`height` divided by
    `VkOpticalFlowSessionCreateInfoNV`::`outputGridSize`.
  * `hintGridSize` is exactly one bit of
    tlink:VkOpticalFlowGridSizeFlagsNV specifying the grid size of the hint
    flow vector maps to be bound to this optical flow session.
    The size of the hint maps is determined by
    `VkOpticalFlowSessionCreateInfoNV`::`width` and
    `VkOpticalFlowSessionCreateInfoNV`::`height` divided by
    `VkOpticalFlowSessionCreateInfoNV`::`hintGridSize`.
  * `performanceLevel` is the `VkOpticalFlowPerformanceLevelNV` used
    for this optical flow session.
  * `flags` are the tlink:VkOpticalFlowSessionCreateFlagsNV used for
    this optical flow session.

## Description

### Valid Usage
  * 
    `width` must be greater than or equal to
    [VkPhysicalDeviceOpticalFlowPropertiesNV](VkPhysicalDeviceOpticalFlowPropertiesNV.md)::`minWidth` and less
    than or equal to
    [VkPhysicalDeviceOpticalFlowPropertiesNV](VkPhysicalDeviceOpticalFlowPropertiesNV.md)::`maxWidth`
  * 
    `height` must be greater than or equal to
    [VkPhysicalDeviceOpticalFlowPropertiesNV](VkPhysicalDeviceOpticalFlowPropertiesNV.md)::`minHeight` and less
    than or equal to
    [VkPhysicalDeviceOpticalFlowPropertiesNV](VkPhysicalDeviceOpticalFlowPropertiesNV.md)::`maxHeight`
  * 
    `imageFormat` must be one of the formats returned by
    [vkGetPhysicalDeviceOpticalFlowImageFormatsNV](vkGetPhysicalDeviceOpticalFlowImageFormatsNV.md) for
    `VK_OPTICAL_FLOW_USAGE_INPUT_BIT_NV`
  * 
    `flowVectorFormat` must be one of the formats returned by
    [vkGetPhysicalDeviceOpticalFlowImageFormatsNV](vkGetPhysicalDeviceOpticalFlowImageFormatsNV.md) for
    `VK_OPTICAL_FLOW_USAGE_OUTPUT_BIT_NV`
  * 
    `costFormat` must be one of the formats returned by
    [vkGetPhysicalDeviceOpticalFlowImageFormatsNV](vkGetPhysicalDeviceOpticalFlowImageFormatsNV.md) for
    `VK_OPTICAL_FLOW_USAGE_COST_BIT_NV` if
    `VK_OPTICAL_FLOW_SESSION_CREATE_ENABLE_COST_BIT_NV` is set in
    `flags`
  * 
    `outputGridSize` must be exactly one of the bits reported in
    [VkPhysicalDeviceOpticalFlowPropertiesNV](VkPhysicalDeviceOpticalFlowPropertiesNV.md)::`supportedOutputGridSizes`
  * 
    `hintGridSize` must be exactly one of the bits reported in
    [VkPhysicalDeviceOpticalFlowPropertiesNV](VkPhysicalDeviceOpticalFlowPropertiesNV.md)::`supportedHintGridSizes`
    if `VK_OPTICAL_FLOW_SESSION_CREATE_ENABLE_HINT_BIT_NV` is set in
    `flags`
  * 
    `VK_OPTICAL_FLOW_SESSION_CREATE_ENABLE_HINT_BIT_NV` must not be set
    in `flags` if
    [VkPhysicalDeviceOpticalFlowPropertiesNV](VkPhysicalDeviceOpticalFlowPropertiesNV.md)::`hintSupported` is
    `VK_FALSE`
  * 
    `VK_OPTICAL_FLOW_SESSION_CREATE_ENABLE_COST_BIT_NV` must not be set
    in `flags` if
    [VkPhysicalDeviceOpticalFlowPropertiesNV](VkPhysicalDeviceOpticalFlowPropertiesNV.md)::`costSupported` is
    `VK_FALSE`
  * 
    `VK_OPTICAL_FLOW_SESSION_CREATE_ENABLE_GLOBAL_FLOW_BIT_NV` must not
    be set in `flags` if
    [VkPhysicalDeviceOpticalFlowPropertiesNV](VkPhysicalDeviceOpticalFlowPropertiesNV.md)::`globalFlowSupported`
    is `VK_FALSE`
  * 
    `VK_OPTICAL_FLOW_SESSION_CREATE_ALLOW_REGIONS_BIT_NV` must not be
    set in `flags` if
    [VkPhysicalDeviceOpticalFlowPropertiesNV](VkPhysicalDeviceOpticalFlowPropertiesNV.md)::`maxNumRegionsOfInterest`
    is 0
  * 
    `VK_OPTICAL_FLOW_SESSION_CREATE_BOTH_DIRECTIONS_BIT_NV` must not be
    set in `flags` if
    [VkPhysicalDeviceOpticalFlowPropertiesNV](VkPhysicalDeviceOpticalFlowPropertiesNV.md)::`bidirectionalFlowSupported`
    is `VK_FALSE`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_OPTICAL_FLOW_SESSION_CREATE_INFO_NV`
*  `pNext` must be `NULL` or a pointer to a valid instance of `VkOpticalFlowSessionCreatePrivateDataInfoNV`
*  The `sType` value of each structure in the `pNext` chain must be unique
*  `imageFormat` must be a valid [VkFormat](VkFormat.md) value
*  `flowVectorFormat` must be a valid [VkFormat](VkFormat.md) value
*  If `costFormat` is not `0`, `costFormat` must be a valid [VkFormat](VkFormat.md) value
*  `outputGridSize` must be a valid combination of `VkOpticalFlowGridSizeFlagBitsNV` values
*  If `hintGridSize` is not `0`, `hintGridSize` must be a valid combination of `VkOpticalFlowGridSizeFlagBitsNV` values
*  If `performanceLevel` is not `0`, `performanceLevel` must be a valid `VkOpticalFlowPerformanceLevelNV` value
*  If `flags` is not `0`, `flags` must be a valid combination of [VkOpticalFlowSessionCreateFlagBitsNV](VkOpticalFlowSessionCreateFlagBitsNV.md) values

## See Also

reflink:VK_NV_optical_flow, [VkFormat](VkFormat.md), tlink:VkOpticalFlowGridSizeFlagsNV, `VkOpticalFlowPerformanceLevelNV`, tlink:VkOpticalFlowSessionCreateFlagsNV, [VkStructureType](VkStructureType.md), [vkCreateOpticalFlowSessionNV](vkCreateOpticalFlowSessionNV.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkOpticalFlowSessionCreateInfoNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkFormat](VkFormat.md), [VkOpticalFlowSessionCreateFlagBitsNV](VkOpticalFlowSessionCreateFlagBitsNV.md), [VkPhysicalDeviceOpticalFlowPropertiesNV](VkPhysicalDeviceOpticalFlowPropertiesNV.md), [VkStructureType](VkStructureType.md), [vkCreateOpticalFlowSessionNV](vkCreateOpticalFlowSessionNV.md), [vkGetPhysicalDeviceOpticalFlowImageFormatsNV](vkGetPhysicalDeviceOpticalFlowImageFormatsNV.md).
