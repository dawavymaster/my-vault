---
title: "VkDecompressMemoryRegionNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory_decompression.adoc"
license: "CC-BY-4.0"
---

# VkDecompressMemoryRegionNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory_decompression.adoc). Copyright (c) 2022-2025 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDecompressMemoryRegionNV - Structure specifying decompression region parameters

## C Specification

The `VkDecompressMemoryRegionNV` structure is defined as:

```c
typedef struct VkDecompressMemoryRegionNV {
    VkDeviceAddress                        srcAddress;
    VkDeviceAddress                        dstAddress;
    VkDeviceSize                           compressedSize;
    VkDeviceSize                           decompressedSize;
    VkMemoryDecompressionMethodFlagsEXT    decompressionMethod;
} VkDecompressMemoryRegionNV;
```

## Members

  * `srcAddress` is the address where compressed data is stored.
  * `dstAddress` is the destination address where decompressed data will
    be written.
  * `compressedSize` is the size of compressed data in bytes.
  * `decompressedSize` is the size of decompressed data in bytes.
  * `decompressionMethod` is a bitmask of
    `VkMemoryDecompressionMethodFlagBitsNV` with a single bit set
    specifying the method used to decompress data.

## Description

### Valid Usage

  * 
    The `decompressionMethod` must have a single bit set

  * 
    `srcAddress` must be 4 byte aligned
  * 
    The memory range defined by `srcAddress` and `compressedSize`
    must be contained within the size of the buffer bound to
    `srcAddress`, minus the offset of `srcAddress` from the base
    address of that buffer
  * 
    `dstAddress` must be 4 byte aligned
  * 
    The memory range defined by `dstAddress` and `decompressedSize`
    must be contained within the size of the buffer bound to
    `dstAddress`, minus the offset of `dstAddress` from the base
    address of that buffer
  * 
    `decompressedSize` must be large enough to hold the decompressed
    data based on the `decompressionMethod`
  * 
    `compressedSize` must not be zero
  * 
    `decompressedSize` must not be zero
  * 
    The memory range defined by `srcAddress` and `compressedSize`
    must not overlap the memory range defined by `dstAddress` and
    `decompressedSize`

  * 
    If `decompressionMethod` is
    `VK_MEMORY_DECOMPRESSION_METHOD_GDEFLATE_1_0_BIT_EXT`, then
    `decompressedSize` must be less than or equal to 65536 bytes
  * 
    The [`memoryDecompression`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-memoryDecompression) feature
    must be enabled

## See Also

reflink:VK_NV_memory_decompression, `VkDeviceAddress`, `VkDeviceSize`, tlink:VkMemoryDecompressionMethodFlagsEXT, [vkCmdDecompressMemoryNV](vkCmdDecompressMemoryNV.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDecompressMemoryRegionNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [vkCmdDecompressMemoryNV](vkCmdDecompressMemoryNV.md).
