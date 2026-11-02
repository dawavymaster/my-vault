---
title: "VkTileMemorySizeInfoQCOM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# VkTileMemorySizeInfoQCOM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkTileMemorySizeInfoQCOM - Structure describing tile memory size in use in a render pass instance

## C Specification

The tile properties queried using `VK_QCOM_tile_properties` depend on
the size of the reserved tile memory by the application.
This size can be specified by the following structure to
[VkRenderPassCreateInfo](VkRenderPassCreateInfo.md), [VkRenderPassCreateInfo2](VkRenderPassCreateInfo2.md)
, or [VkRenderingInfo](VkRenderingInfo.md)
to specify the reserved tile memory size for the render pass object.

For dynamic render passes, this structure can be attached to the
`pNext` member of [VkRenderingInfo](VkRenderingInfo.md) passed to
`vkGetDynamicRenderingTilePropertiesQCOM`.

The `VkTileMemorySizeInfoQCOM` structure is defined as:

```c
typedef struct VkTileMemorySizeInfoQCOM {
    VkStructureType    sType;
    const void*        pNext;
    VkDeviceSize       size;
} VkTileMemorySizeInfoQCOM;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `size` is the size in bytes of tile memory used by the render pass
    or preserved for later use.

## Description

The returned tile properties are invalid if the `size` is not equal to
the [bound tile memory's](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-bind-tile-memory) allocation size when
the render pass is executed.

If this structure is not provided, the `size` of the reserved region
defaults to `0`.

**NOTE**
Tile memory is reserved for application use by binding tile memory objects
to the command buffer.

The size provided by this command is informational only for use when
evaluating tile properties.
If the application does not need to query the tile properties, then this
size can be safely omitted.

### Valid Usage
  * 
    `size` must be less than or equal to the largest size memory heap
    with the `VK_MEMORY_HEAP_TILE_MEMORY_BIT_QCOM` property

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_TILE_MEMORY_SIZE_INFO_QCOM`

### Structure Chaining
Extends the structures::
  * [VkRenderPassCreateInfo](VkRenderPassCreateInfo.md)
  * [VkRenderPassCreateInfo2](VkRenderPassCreateInfo2.md)
  * [VkRenderingInfo](VkRenderingInfo.md)

## See Also

reflink:VK_QCOM_tile_memory_heap, reflink:VK_QCOM_tile_properties, `VkDeviceSize`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkTileMemorySizeInfoQCOM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkRenderPassCreateInfo](VkRenderPassCreateInfo.md), [VkRenderPassCreateInfo2](VkRenderPassCreateInfo2.md), [VkRenderingInfo](VkRenderingInfo.md), [VkStructureType](VkStructureType.md).
