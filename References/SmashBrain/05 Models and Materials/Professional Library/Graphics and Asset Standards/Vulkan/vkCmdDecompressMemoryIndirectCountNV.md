---
title: "vkCmdDecompressMemoryIndirectCountNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory_decompression.adoc"
license: "CC-BY-4.0"
---

# vkCmdDecompressMemoryIndirectCountNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory_decompression.adoc). Copyright (c) 2022-2025 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdDecompressMemoryIndirectCountNV - Indirect decompress data between memory regions

## C Specification

To decompress data between one or more memory regions by specifying
decompression parameters indirectly in a buffer, call:

```c
void vkCmdDecompressMemoryIndirectCountNV(
    VkCommandBuffer                             commandBuffer,
    VkDeviceAddress                             indirectCommandsAddress,
    VkDeviceAddress                             indirectCommandsCountAddress,
    uint32_t                                    stride);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `indirectCommandsAddress` is the device address containing
    decompression parameters laid out as an array of
    [VkDecompressMemoryRegionNV](VkDecompressMemoryRegionNV.md) structures.
  * `indirectCommandsCountAddress` is the device address containing a
    32-bit integer value specifying the decompression count.
  * `stride` is the byte stride between successive sets of decompression
    parameters located starting from `indirectCommandsAddress`.

## Description

Each region specified in `indirectCommandsAddress` is decompressed from
the source to destination region based on the specified
`decompressionMethod`.

### Valid Usage

  * 
    The `memoryDecompression` feature
    must be enabled
  * 
    `indirectCommandsAddress` must be a device address allocated to the
    application from a buffer created with the
    `VK_BUFFER_USAGE_INDIRECT_BUFFER_BIT` usage flag set
  * 
    `indirectCommandsAddress` must be a multiple of `4`
  * 
    `indirectCommandsCountAddress` must be a device address allocated
    to the application from a buffer created with the
    `VK_BUFFER_USAGE_INDIRECT_BUFFER_BIT` usage flag set
  * 
    `indirectCommandsCountAddress` must be a multiple of `4`
  * 
    The count stored in `indirectCommandsCountAddress` must be less
    than or equal to
    [VkPhysicalDeviceMemoryDecompressionPropertiesEXT](VkPhysicalDeviceMemoryDecompressionPropertiesEXT.md)::`maxDecompressionIndirectCount`
  * 
    All device addresses between `indirectCommandsAddress` and
    $`indirectCommandsAddress` {plus} (`stride` {times} (count
    stored in `indirectCommandsCountAddress`)) - 1$ must be in the
    buffer device address range of the same buffer
  * 
    `stride` must be a multiple of `4` and must be greater than or
    equal to sizeof([VkDecompressMemoryRegionNV](VkDecompressMemoryRegionNV.md))

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `indirectCommandsAddress` must be a valid `VkDeviceAddress` value
*  `indirectCommandsCountAddress` must be a valid `VkDeviceAddress` value
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT`, or `VK_QUEUE_GRAPHICS_BIT` operations
*  This command must only be called outside of a render pass instance
*  This command must not be called between suspended render pass instances
*  This command must only be called outside of a video coding scope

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
vkCmdDecompressMemoryIndirectCountNV is not affected by conditional rendering

## See Also

reflink:VK_NV_memory_decompression, [VkCommandBuffer](VkCommandBuffer.md), `VkDeviceAddress`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdDecompressMemoryIndirectCountNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkDecompressMemoryRegionNV](VkDecompressMemoryRegionNV.md), [VkPhysicalDeviceMemoryDecompressionPropertiesEXT](VkPhysicalDeviceMemoryDecompressionPropertiesEXT.md).
