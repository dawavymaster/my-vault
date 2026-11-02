---
title: "vkCmdDecompressMemoryNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory_decompression.adoc"
license: "CC-BY-4.0"
---

# vkCmdDecompressMemoryNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory_decompression.adoc). Copyright (c) 2022-2025 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdDecompressMemoryNV - Decompress memory containing compressed data

## C Specification

To decompress memory containing compressed data, call:

```c
void vkCmdDecompressMemoryNV(
    VkCommandBuffer                             commandBuffer,
    uint32_t                                    decompressRegionCount,
    const VkDecompressMemoryRegionNV*           pDecompressMemoryRegions);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `decompressRegionCount` is the number of memory regions to
    decompress.
  * `pDecompressMemoryRegions` is a pointer to an array of
    `decompressRegionCount` [VkDecompressMemoryRegionNV](VkDecompressMemoryRegionNV.md) structures
    specifying decompression parameters.

## Description

Each region specified in `pDecompressMemoryRegions` is decompressed from
the compressed to decompressed region based on the decompression method
specified in [VkDecompressMemoryRegionNV](VkDecompressMemoryRegionNV.md)::`decompressionMethod`.
If the regions containing compressed and decompressed data overlap, the
decompression behavior is undefined:.

### Valid Usage
  * 
    The [`memoryDecompression`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-memoryDecompression) feature
    must be enabled

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pDecompressMemoryRegions` must be a valid pointer to an array of `decompressRegionCount` valid [VkDecompressMemoryRegionNV](VkDecompressMemoryRegionNV.md) structures
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT`, or `VK_QUEUE_GRAPHICS_BIT` operations
*  This command must only be called outside of a render pass instance
*  This command must not be called between suspended render pass instances
*  This command must only be called outside of a video coding scope
*  `decompressRegionCount` must be greater than `0`

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Outside|Outside|VK_QUEUE_COMPUTE_BIT + 
VK_QUEUE_GRAPHICS_BIT|Action
```

### Conditional Rendering
vkCmdDecompressMemoryNV is not affected by conditional rendering

## See Also

reflink:VK_NV_memory_decompression, [VkCommandBuffer](VkCommandBuffer.md), [VkDecompressMemoryRegionNV](VkDecompressMemoryRegionNV.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdDecompressMemoryNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkDecompressMemoryRegionNV](VkDecompressMemoryRegionNV.md).
