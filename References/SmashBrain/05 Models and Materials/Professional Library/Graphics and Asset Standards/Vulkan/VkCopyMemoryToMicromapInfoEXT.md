---
title: "VkCopyMemoryToMicromapInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_opacity_micromap/micromaps.adoc"
license: "CC-BY-4.0"
---

# VkCopyMemoryToMicromapInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_opacity_micromap/micromaps.adoc). Copyright 2020-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkCopyMemoryToMicromapInfoEXT - Parameters for deserializing a micromap

## C Specification

The `VkCopyMemoryToMicromapInfoEXT` structure is defined as:

```c
typedef struct VkCopyMemoryToMicromapInfoEXT {
    VkStructureType                  sType;
    const void*                      pNext;
    VkDeviceOrHostAddressConstKHR    src;
    VkMicromapEXT                    dst;
    VkCopyMicromapModeEXT            mode;
} VkCopyMemoryToMicromapInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `src` is the device or host address of memory containing the source
    data for the copy.
  * `dst` is the target micromap for the copy.
  * `mode` is a [VkCopyMicromapModeEXT](VkCopyMicromapModeEXT.md) value specifying additional
    operations to perform during the copy.

## Description

### Valid Usage
  * 
    The source memory pointed to by `src` must contain data previously
    serialized using [vkCmdCopyMicromapToMemoryEXT](vkCmdCopyMicromapToMemoryEXT.md)
  * 
    `mode` must be `VK_COPY_MICROMAP_MODE_DESERIALIZE_EXT`
  * 
    The data in `src` must have a format compatible with the
    destination physical device as returned by
    `vkGetDeviceMicromapCompatibilityEXT`
  * 
    `dst` must have been created with a `size` greater than or
    equal to that used to serialize the data in `src`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_COPY_MEMORY_TO_MICROMAP_INFO_EXT`
*  `pNext` must be `NULL`
*  `dst` must be a valid `VkMicromapEXT` handle
*  `mode` must be a valid [VkCopyMicromapModeEXT](VkCopyMicromapModeEXT.md) value

## See Also

reflink:VK_EXT_opacity_micromap, [VkCopyMicromapModeEXT](VkCopyMicromapModeEXT.md), `VkDeviceOrHostAddressConstKHR`, `VkMicromapEXT`, [VkStructureType](VkStructureType.md), [vkCmdCopyMemoryToMicromapEXT](vkCmdCopyMemoryToMicromapEXT.md), [vkCopyMemoryToMicromapEXT](vkCopyMemoryToMicromapEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkCopyMemoryToMicromapInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCopyMicromapModeEXT](VkCopyMicromapModeEXT.md), [VkStructureType](VkStructureType.md), [vkCmdCopyMemoryToMicromapEXT](vkCmdCopyMemoryToMicromapEXT.md), [vkCmdCopyMicromapToMemoryEXT](vkCmdCopyMicromapToMemoryEXT.md), [vkCopyMemoryToMicromapEXT](vkCopyMemoryToMicromapEXT.md).
