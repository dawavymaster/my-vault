---
title: "VkPhysicalDeviceTexelBufferAlignmentProperties"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceTexelBufferAlignmentProperties

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkPhysicalDeviceTexelBufferAlignmentProperties - Structure describing the texel buffer alignment requirements supported by an implementation

## C Specification

The `VkPhysicalDeviceTexelBufferAlignmentProperties` structure is
defined as:

```c
typedef struct VkPhysicalDeviceTexelBufferAlignmentProperties {
    VkStructureType    sType;
    void*              pNext;
    VkDeviceSize       storageTexelBufferOffsetAlignmentBytes;
    VkBool32           storageTexelBufferOffsetSingleTexelAlignment;
    VkDeviceSize       uniformTexelBufferOffsetAlignmentBytes;
    VkBool32           uniformTexelBufferOffsetSingleTexelAlignment;
} VkPhysicalDeviceTexelBufferAlignmentProperties;
```

```c
typedef VkPhysicalDeviceTexelBufferAlignmentProperties VkPhysicalDeviceTexelBufferAlignmentPropertiesEXT;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.

## Description

:anchor-prefix: extension-
  * [[{anchor-prefix}limits-storageTexelBufferOffsetAlignmentBytes]]
    `storageTexelBufferOffsetAlignmentBytes` is a byte alignment that is
    sufficient for a storage texel buffer of any format.
    The value must be a power of two.
  * [[{anchor-prefix}limits-storageTexelBufferOffsetSingleTexelAlignment]]
    `storageTexelBufferOffsetSingleTexelAlignment` indicates whether
    single texel alignment is sufficient for a storage texel buffer of any
    format.
  * [[{anchor-prefix}limits-uniformTexelBufferOffsetAlignmentBytes]]
    `uniformTexelBufferOffsetAlignmentBytes` is a byte alignment that is
    sufficient for a uniform texel buffer of any format.
    The value must be a power of two.
  * [[{anchor-prefix}limits-uniformTexelBufferOffsetSingleTexelAlignment]]
    `uniformTexelBufferOffsetSingleTexelAlignment` indicates whether
    single texel alignment is sufficient for a uniform texel buffer of any
    format.

If the `VkPhysicalDeviceTexelBufferAlignmentProperties` structure is included in the `pNext` chain of the
[VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md) structure passed to
`vkGetPhysicalDeviceProperties2`, it is filled in with each
corresponding implementation-dependent property.

If the single texel alignment property is `VK_FALSE`, then the buffer
view's offset must be aligned to the corresponding byte alignment value.
If the single texel alignment property is `VK_TRUE`, then the buffer
view's offset must be aligned to the lesser of the corresponding byte
alignment value or the size of a single texel, based on
[VkBufferViewCreateInfo](VkBufferViewCreateInfo.md)::`format`.
If the size of a single texel is a multiple of three bytes, then the size of
a single component of the format is used instead.

These limits must not advertise a larger alignment than the
[required](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-required) maximum minimum value of
[VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`minTexelBufferOffsetAlignment`, for any
format that supports use as a texel buffer.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_TEXEL_BUFFER_ALIGNMENT_PROPERTIES`

### Structure Chaining
Extends the structure::
  * [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md)

## See Also

reflink:VK_EXT_texel_buffer_alignment, reflink:VK_VERSION_1_3, `VkBool32`, `VkDeviceSize`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceTexelBufferAlignmentProperties).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBufferViewCreateInfo](VkBufferViewCreateInfo.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md), [VkStructureType](VkStructureType.md).
