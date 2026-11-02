---
title: "VkResolveImageModeInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc"
license: "CC-BY-4.0"
---

# VkResolveImageModeInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2020 Qualcomm Technologies Incorporated Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkResolveImageModeInfoKHR - Structure specifying additional control for VkResolveImageInfo2

## C Specification

The `VkResolveImageModeInfoKHR` structure is defined as:

```c
typedef struct VkResolveImageModeInfoKHR {
    VkStructureType           sType;
    const void*               pNext;
    VkResolveImageFlagsKHR    flags;
    VkResolveModeFlagBits     resolveMode;
    VkResolveModeFlagBits     stencilResolveMode;
} VkResolveImageModeInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of `VkResolveImageFlagBitsKHR`.
  * `resolveMode` is a [VkResolveModeFlagBits](VkResolveModeFlagBits.md) value defining how
    `srcImage` will be resolved into `dstImage` when resolving
    non-stencil values.
  * `stencilResolveMode` is a [VkResolveModeFlagBits](VkResolveModeFlagBits.md) value defining
    how `srcImage` will be resolved into `dstImage` when resolving
    stencil values.

## Description

### Valid Usage
  * 
    If `flags` includes
    `VK_RESOLVE_IMAGE_SKIP_TRANSFER_FUNCTION_BIT_KHR`, `flags` must
    not include `VK_RESOLVE_IMAGE_ENABLE_TRANSFER_FUNCTION_BIT_KHR`
  * 
    If `flags` includes
    `VK_RESOLVE_IMAGE_SKIP_TRANSFER_FUNCTION_BIT_KHR` or
    `VK_RESOLVE_IMAGE_ENABLE_TRANSFER_FUNCTION_BIT_KHR`,
    [`resolveSrgbFormatSupportsTransferFunctionControl`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-resolveSrgbFormatSupportsTransferFunctionControl)
    must be `VK_TRUE`
  * 
    If `flags` includes
    `VK_RESOLVE_IMAGE_SKIP_TRANSFER_FUNCTION_BIT_KHR` or
    `VK_RESOLVE_IMAGE_ENABLE_TRANSFER_FUNCTION_BIT_KHR`,
    `resolveMode` must be equal to `VK_RESOLVE_MODE_AVERAGE_BIT`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_RESOLVE_IMAGE_MODE_INFO_KHR`
*  If `flags` is not `0`, `flags` must be a valid combination of `VkResolveImageFlagBitsKHR` values
*  If `resolveMode` is not `0`, `resolveMode` must be a valid [VkResolveModeFlagBits](VkResolveModeFlagBits.md) value
*  If `stencilResolveMode` is not `0`, `stencilResolveMode` must be a valid [VkResolveModeFlagBits](VkResolveModeFlagBits.md) value

### Structure Chaining
Extends the structure::
  * [VkResolveImageInfo2](VkResolveImageInfo2.md)

## See Also

reflink:VK_KHR_maintenance10, tlink:VkResolveImageFlagsKHR, [VkResolveModeFlagBits](VkResolveModeFlagBits.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkResolveImageModeInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkResolveImageInfo2](VkResolveImageInfo2.md), [VkResolveModeFlagBits](VkResolveModeFlagBits.md), [VkStructureType](VkStructureType.md).
