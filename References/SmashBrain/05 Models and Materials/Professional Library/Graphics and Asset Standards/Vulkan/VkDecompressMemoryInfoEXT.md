---
title: "VkDecompressMemoryInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory_decompression.adoc"
license: "CC-BY-4.0"
---

# VkDecompressMemoryInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory_decompression.adoc). Copyright (c) 2022-2025 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDecompressMemoryInfoEXT - Structure specifying decompression memory info

## C Specification

The `VkDecompressMemoryInfoEXT` structure is defined as:

```c
typedef struct VkDecompressMemoryInfoEXT {
    VkStructureType                        sType;
    const void*                            pNext;
    VkMemoryDecompressionMethodFlagsEXT    decompressionMethod;
    uint32_t                               regionCount;
    const VkDecompressMemoryRegionEXT*     pRegions;
} VkDecompressMemoryInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `decompressionMethod` is a bitmask of
    `VkMemoryDecompressionMethodFlagBitsEXT` with a single bit set
    specifying the method used to decompress data.
  * `regionCount` is the number of regions to decompress.
  * `pRegions` is a pointer to an array of
    [VkDecompressMemoryRegionEXT](VkDecompressMemoryRegionEXT.md) structures specifying the regions to
    decompress.

## Description

Each memory region specified in `pRegions` is decompressed from the
source to the destination address based on the decompression method
specified in `decompressionMethod`.
If any of the specified source and destination regions overlap in memory,
then the results of decompression are undefined:.

### Valid Usage

  * 
    The `decompressionMethod` must have a single bit set
  * 
    If `decompressionMethod` is
    `VK_MEMORY_DECOMPRESSION_METHOD_GDEFLATE_1_0_BIT_EXT`, then for each
    element of `pRegions`, `decompressedSize` must be less than or
    equal to 65536 bytes
  * 
    `decompressionMethod` must be a valid bit specified in
    [VkPhysicalDeviceMemoryDecompressionPropertiesEXT](VkPhysicalDeviceMemoryDecompressionPropertiesEXT.md)::`decompressionMethods`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DECOMPRESS_MEMORY_INFO_EXT`
*  `pNext` must be `NULL`
*  `decompressionMethod` must be a valid combination of `VkMemoryDecompressionMethodFlagBitsEXT` values
*  `pRegions` must be a valid pointer to an array of `regionCount` [VkDecompressMemoryRegionEXT](VkDecompressMemoryRegionEXT.md) structures
*  `regionCount` must be greater than `0`

## See Also

reflink:VK_EXT_memory_decompression, [VkDecompressMemoryRegionEXT](VkDecompressMemoryRegionEXT.md), tlink:VkMemoryDecompressionMethodFlagsEXT, [VkStructureType](VkStructureType.md), `vkCmdDecompressMemoryEXT`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDecompressMemoryInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDecompressMemoryRegionEXT](VkDecompressMemoryRegionEXT.md), [VkPhysicalDeviceMemoryDecompressionPropertiesEXT](VkPhysicalDeviceMemoryDecompressionPropertiesEXT.md), [VkStructureType](VkStructureType.md).
