---
title: "vkGetFramebufferTilePropertiesQCOM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/framebuffer.adoc"
license: "CC-BY-4.0"
---

# vkGetFramebufferTilePropertiesQCOM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/framebuffer.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetFramebufferTilePropertiesQCOM - Get tile properties from the attachments in framebuffer

## C Specification

To query the tile properties from the attachments in framebuffer, call:

```c
VkResult vkGetFramebufferTilePropertiesQCOM(
    VkDevice                                    device,
    VkFramebuffer                               framebuffer,
    uint32_t*                                   pPropertiesCount,
    VkTilePropertiesQCOM*                       pProperties);
```

## Parameters

  * `device` is a logical device associated with the framebuffer.
  * `framebuffer` is a handle of the framebuffer to query.
  * `pPropertiesCount` is a pointer to an integer related to the number
    of tile properties available or queried, as described below.
  * `pProperties` is either `NULL` or a pointer to an array of
    [VkTilePropertiesQCOM](VkTilePropertiesQCOM.md) structures.

## Description

If `pProperties` is `NULL`, then the number of tile properties available
is returned in `pPropertiesCount`.
Otherwise, `pPropertiesCount` must point to a variable set by the
application to the number of elements in the `pProperties` array, and on
return the variable is overwritten with the number of properties actually
written to `pProperties`.
If `pPropertiesCount` is less than the number of tile properties
available, at most `pPropertiesCount` structures will be written, and
`VK_INCOMPLETE` will be returned instead of `VK_SUCCESS`, to
indicate that not all the available properties were returned.

The number of tile properties available is determined by the number of
merged subpasses, and each tile property is associated with a merged
subpass.
There will be at most as many properties as there are subpasses within the
render pass.
To obtain the tile properties for a given merged subpass, the `pProperties`
array can be indexed using the `postMergeIndex` value provided in
`VkRenderPassSubpassFeedbackInfoEXT`.

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `framebuffer` must be a valid `VkFramebuffer` handle
*  `pPropertiesCount` must be a valid pointer to a `uint32_t` value
*  If the value referenced by `pPropertiesCount` is not `0`, and `pProperties` is not `NULL`, `pProperties` must be a valid pointer to an array of `pPropertiesCount` [VkTilePropertiesQCOM](VkTilePropertiesQCOM.md) structures
*  `framebuffer` must have been created, allocated, or retrieved from `device`

### Return Codes
Success::
* `VK_INCOMPLETE`
* `VK_SUCCESS`
Failure::
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_QCOM_tile_properties, `VkDevice`, `VkFramebuffer`, [VkTilePropertiesQCOM](VkTilePropertiesQCOM.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetFramebufferTilePropertiesQCOM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkResult](VkResult.md), [VkTilePropertiesQCOM](VkTilePropertiesQCOM.md).
