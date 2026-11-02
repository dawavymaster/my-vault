---
title: "VkMicromapVersionInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_opacity_micromap/micromaps.adoc"
license: "CC-BY-4.0"
---

# VkMicromapVersionInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_opacity_micromap/micromaps.adoc). Copyright 2020-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkMicromapVersionInfoEXT - Micromap version information

## C Specification

The `VkMicromapVersionInfoEXT` structure is defined as:

```c
typedef struct VkMicromapVersionInfoEXT {
    VkStructureType    sType;
    const void*        pNext;
    const uint8_t*     pVersionData;
} VkMicromapVersionInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `pVersionData` is a pointer to the version header of a micromap as
    defined in [vkCmdCopyMicromapToMemoryEXT](vkCmdCopyMicromapToMemoryEXT.md).

## Description

**NOTE**
`pVersionData` is a _pointer_ to an array of 2{times}`VK_UUID_SIZE`
`uint8_t` values instead of two `VK_UUID_SIZE` arrays as the expected
use case for this member is to be pointed at the header of a previously
serialized micromap that is loaded in memory.
Using arrays would necessitate extra memory copies of the UUIDs.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_MICROMAP_VERSION_INFO_EXT`
*  `pNext` must be `NULL`
*  `pVersionData` must be a valid pointer to an array of $2 \times \mathtt{VK\_UUID\_SIZE}$ `uint8_t` values

## See Also

reflink:VK_EXT_opacity_micromap, [VkStructureType](VkStructureType.md), `vkGetDeviceMicromapCompatibilityEXT`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkMicromapVersionInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [vkCmdCopyMicromapToMemoryEXT](vkCmdCopyMicromapToMemoryEXT.md).
