---
title: "VkImageTilingControlCreateInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkImageTilingControlCreateInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkImageTilingControlCreateInfoEXT - Specifies additional creation parameters for image tiling

## C Specification

If the `pNext` chain of [VkImageCreateInfo](VkImageCreateInfo.md) includes a
`VkImageTilingControlCreateInfoEXT` structure, then that structure
specifies the optimal tiling arrangement for this image.

The `VkImageTilingControlCreateInfoEXT` structure is defined as:

```c
typedef struct VkImageTilingControlCreateInfoEXT {
    VkStructureType            sType;
    const void*                pNext;
    VkImageTilingControlEXT    tilingControl;
} VkImageTilingControlCreateInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `tilingControl` is a [VkImageTilingControlEXT](VkImageTilingControlEXT.md) value specifying
    the optimal tiling arrangement for the image.

## Description

### Valid Usage
  * 
    If `VkImageTilingControlCreateInfoEXT`::`tilingControl` is not
    `VK_IMAGE_TILING_CONTROL_DEFAULT_EXT`, the
    [`imageTilingControl`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-imageTilingControl) feature must
    be enabled
  * 
    If `VkImageTilingControlCreateInfoEXT`::`tilingControl` is not
    `VK_IMAGE_TILING_CONTROL_DEFAULT_EXT`,
    [VkImageCreateInfo](VkImageCreateInfo.md)::`tiling` must not be
    `VK_IMAGE_TILING_LINEAR`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_IMAGE_TILING_CONTROL_CREATE_INFO_EXT`
*  `tilingControl` must be a valid [VkImageTilingControlEXT](VkImageTilingControlEXT.md) value

### Structure Chaining
Extends the structure::
  * [VkImageCreateInfo](VkImageCreateInfo.md)

## See Also

reflink:VK_EXT_image_tiling_control, [VkImageTilingControlEXT](VkImageTilingControlEXT.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImageTilingControlCreateInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkImageTilingControlEXT](VkImageTilingControlEXT.md), [VkStructureType](VkStructureType.md).
