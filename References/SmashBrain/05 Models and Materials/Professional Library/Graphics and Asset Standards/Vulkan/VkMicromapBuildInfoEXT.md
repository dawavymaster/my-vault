---
title: "VkMicromapBuildInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_opacity_micromap/micromaps.adoc"
license: "CC-BY-4.0"
---

# VkMicromapBuildInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_opacity_micromap/micromaps.adoc). Copyright 2020-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkMicromapBuildInfoEXT - Structure specifying the data used to build a micromap

## C Specification

The `VkMicromapBuildInfoEXT` structure is defined as:

```c
typedef struct VkMicromapBuildInfoEXT {
    VkStructureType                     sType;
    const void*                         pNext;
    VkMicromapTypeEXT                   type;
    VkBuildMicromapFlagsEXT             flags;
    VkBuildMicromapModeEXT              mode;
    VkMicromapEXT                       dstMicromap;
    uint32_t                            usageCountsCount;
    const VkMicromapUsageEXT*           pUsageCounts;
    const VkMicromapUsageEXT* const*    ppUsageCounts;
    VkDeviceOrHostAddressConstKHR       data;
    VkDeviceOrHostAddressKHR            scratchData;
    VkDeviceOrHostAddressConstKHR       triangleArray;
    VkDeviceSize                        triangleArrayStride;
} VkMicromapBuildInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `type` is a `VkMicromapTypeEXT` value specifying the type of
    micromap being built.
  * `flags` is a bitmask of `VkBuildMicromapFlagBitsEXT` specifying
    additional parameters of the micromap.
  * `mode` is a `VkBuildMicromapModeEXT` value specifying the type
    of operation to perform.
  * `dstMicromap` is a pointer to the target micromap for the build.
  * `usageCountsCount` specifies the number of usage counts structures
    that will be used to determine the size of this micromap.
  * `pUsageCounts` is a pointer to an array of `VkMicromapUsageEXT`
    structures.
  * `ppUsageCounts` is a pointer to an array of pointers to
    `VkMicromapUsageEXT` structures.
  * `data` is the device or host address of memory which contains the
    data for the micromap.
  * `scratchData` is the device or host address of memory that will be
    used as scratch memory for the build.
  * `triangleArray` is the device or host address of memory containing
    the `VkMicromapTriangleEXT` data.
  * `triangleArrayStride` is the stride in bytes between each element of
    `triangleArray`.

## Description

Only one of `pUsageCounts` or `ppUsageCounts` can be a valid
pointer, the other must be `NULL`.
The elements of the non-`NULL` array describe the total counts used to build
each micromap.
Each element contains a `count` which is the number of micromap
triangles of that `format` and `subdivisionLevel` contained in the
micromap.
Multiple elements with the same `format` and `subdivisionLevel` are
allowed and the total count for that `format` and `subdivisionLevel`
is the sum of the `count` for each element.

Each micromap triangle refers to one element in `triangleArray` which
contains the `format` and `subdivisionLevel` for that particular
triangle as well as a `dataOffset` in bytes which is the location
relative to `data` where that triangle's micromap data begins.
The data at `triangleArray` is laid out as a 4 byte unsigned integer for
the `dataOffset` followed by a 2 byte unsigned integer for the
subdivision level then a 2 byte unsigned integer for the format.
In practice, compilers compile `VkMicromapTriangleEXT` to match this
pattern.

For opacity micromaps, the data at `data` is packed as either one bit
per element for `VK_OPACITY_MICROMAP_FORMAT_2_STATE_EXT` or two bits per
element for `VK_OPACITY_MICROMAP_FORMAT_4_STATE_EXT` and is packed from
LSB to MSB in each byte.
The data at each index in those bytes is interpreted as discussed in
[Ray Opacity Micromap](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#ray-opacity-micromap).

For displacement micromaps, the data at `data` is interpreted as
discussed in [Displacement Micromap
Encoding](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#displacement-micromap-encoding).

### Valid Usage
  * 
    Only one of `pUsageCounts` or `ppUsageCounts` can be a valid
    pointer, the other must be `NULL`
  * 
    If `type` is `VK_MICROMAP_TYPE_OPACITY_MICROMAP_EXT`, for each
    member of `pUsageCounts` or `ppUsageCounts`, `format` must
    be a valid value from `VkOpacityMicromapFormatEXT`
  * 
    If `type` is `VK_MICROMAP_TYPE_DISPLACEMENT_MICROMAP_NV`, for
    each member of `pUsageCounts` or `ppUsageCounts`, `format`
    must be a valid value from `VkDisplacementMicromapFormatNV`
  * 
    If `type` is `VK_MICROMAP_TYPE_OPACITY_MICROMAP_EXT`, for each
    member of `pUsageCounts` or `ppUsageCounts`, if `format` is
    `VK_OPACITY_MICROMAP_FORMAT_2_STATE_EXT`, `subdivisionLevel`
    must be less than or equal to
    [`VkPhysicalDeviceOpacityMicromapPropertiesEXT`::`maxOpacity2StateSubdivisionLevel`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxOpacity2StateSubdivisionLevelEXT)
  * 
    If `type` is `VK_MICROMAP_TYPE_OPACITY_MICROMAP_EXT`, for each
    member of `pUsageCounts` or `ppUsageCounts`, if `format` is
    `VK_OPACITY_MICROMAP_FORMAT_4_STATE_EXT`, `subdivisionLevel`
    must be less than or equal to
    [`VkPhysicalDeviceOpacityMicromapPropertiesEXT`::`maxOpacity4StateSubdivisionLevel`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxOpacity4StateSubdivisionLevelEXT)
  * 
    If `type` is `VK_MICROMAP_TYPE_DISPLACEMENT_MICROMAP_NV`, for
    each member of `pUsageCounts` or `ppUsageCounts`,
    `subdivisionLevel` must be less than or equal to
    `VkPhysicalDeviceDisplacementMicromapPropertiesNV`::`maxDisplacementMicromapSubdivisionLevel`
  * 
    If `type` is `VK_MICROMAP_TYPE_OPACITY_MICROMAP_EXT`, for each
    member of `triangleArray`, `format` must be a valid value from
    `VkOpacityMicromapFormatEXT`
  * 
    If `type` is `VK_MICROMAP_TYPE_DISPLACEMENT_MICROMAP_NV`, for
    each member of `triangleArray`, `format` must be a valid value
    from `VkDisplacementMicromapFormatNV`
  * 
    If `type` is `VK_MICROMAP_TYPE_OPACITY_MICROMAP_EXT`, for each
    member of `triangleArray`, if `format` is
    `VK_OPACITY_MICROMAP_FORMAT_2_STATE_EXT`, `subdivisionLevel`
    must be less than or equal to
    [`VkPhysicalDeviceOpacityMicromapPropertiesEXT`::`maxOpacity2StateSubdivisionLevel`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxOpacity2StateSubdivisionLevelEXT)
  * 
    If `type` is `VK_MICROMAP_TYPE_OPACITY_MICROMAP_EXT`, for each
    member of `triangleArray`, if `format` is
    `VK_OPACITY_MICROMAP_FORMAT_4_STATE_EXT`, `subdivisionLevel`
    must be less than or equal to
    [`VkPhysicalDeviceOpacityMicromapPropertiesEXT`::`maxOpacity4StateSubdivisionLevel`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxOpacity4StateSubdivisionLevelEXT)
  * 
    If `type` is `VK_MICROMAP_TYPE_DISPLACEMENT_MICROMAP_NV`, for
    each member of `triangleArray`, `subdivisionLevel` must be less
    than or equal to
    `VkPhysicalDeviceDisplacementMicromapPropertiesNV`::`maxDisplacementMicromapSubdivisionLevel`
### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_MICROMAP_BUILD_INFO_EXT`
*  `pNext` must be `NULL`
*  `type` must be a valid `VkMicromapTypeEXT` value
*  If `flags` is not `0`, `flags` must be a valid combination of `VkBuildMicromapFlagBitsEXT` values
*  If `usageCountsCount` is not `0`, and `pUsageCounts` is not `NULL`, `pUsageCounts` must be a valid pointer to an array of `usageCountsCount` `VkMicromapUsageEXT` structures
*  If `usageCountsCount` is not `0`, and `ppUsageCounts` is not `NULL`, `ppUsageCounts` must be a valid pointer to an array of `usageCountsCount` valid pointers to `VkMicromapUsageEXT` structures

## See Also

reflink:VK_EXT_opacity_micromap, tlink:VkBuildMicromapFlagsEXT, `VkBuildMicromapModeEXT`, `VkDeviceOrHostAddressConstKHR`, `VkDeviceOrHostAddressKHR`, `VkDeviceSize`, `VkMicromapEXT`, `VkMicromapTypeEXT`, `VkMicromapUsageEXT`, [VkStructureType](VkStructureType.md), [vkBuildMicromapsEXT](vkBuildMicromapsEXT.md), [vkCmdBuildMicromapsEXT](vkCmdBuildMicromapsEXT.md), [vkGetMicromapBuildSizesEXT](vkGetMicromapBuildSizesEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkMicromapBuildInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [vkBuildMicromapsEXT](vkBuildMicromapsEXT.md), [vkCmdBuildMicromapsEXT](vkCmdBuildMicromapsEXT.md), [vkGetMicromapBuildSizesEXT](vkGetMicromapBuildSizesEXT.md).
