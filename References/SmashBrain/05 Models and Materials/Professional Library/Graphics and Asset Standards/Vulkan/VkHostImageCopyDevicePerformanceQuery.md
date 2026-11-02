---
title: "VkHostImageCopyDevicePerformanceQuery"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/capabilities.adoc"
license: "CC-BY-4.0"
---

# VkHostImageCopyDevicePerformanceQuery

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/capabilities.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2014-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkHostImageCopyDevicePerformanceQuery - Struct containing information about optimality of device access

## C Specification

To query if using `VK_IMAGE_USAGE_HOST_TRANSFER_BIT` has a negative
impact on device performance when accessing an image, add
`VK_IMAGE_USAGE_HOST_TRANSFER_BIT` to
[VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md)::`usage`, and add a
`VkHostImageCopyDevicePerformanceQuery` structure to the `pNext`
chain of a [VkImageFormatProperties2](VkImageFormatProperties2.md) structure passed to
[vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md).
This structure is defined as:

```c
typedef struct VkHostImageCopyDevicePerformanceQuery {
    VkStructureType    sType;
    void*              pNext;
    VkBool32           optimalDeviceAccess;
    VkBool32           identicalMemoryLayout;
} VkHostImageCopyDevicePerformanceQuery;
```

```c
typedef VkHostImageCopyDevicePerformanceQuery VkHostImageCopyDevicePerformanceQueryEXT;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `optimalDeviceAccess` returns `VK_TRUE` if use of host image
    copy has no adverse effect on device access performance, compared to an
    image that is created with exact same creation parameters, and bound to
    the same `VkDeviceMemory`, except that the
    `VK_IMAGE_USAGE_HOST_TRANSFER_BIT` usage flag is replaced with
    `VK_IMAGE_USAGE_TRANSFER_SRC_BIT` and
    `VK_IMAGE_USAGE_TRANSFER_DST_BIT`.
  * `identicalMemoryLayout` returns `VK_TRUE` if use of host image
    copy has no impact on memory layout compared to an image that is created
    with exact same creation parameters, and bound to the same
    `VkDeviceMemory`, except that the
    `VK_IMAGE_USAGE_HOST_TRANSFER_BIT` usage flag is replaced with
    `VK_IMAGE_USAGE_TRANSFER_SRC_BIT` and
    `VK_IMAGE_USAGE_TRANSFER_DST_BIT`.

## Description

The implementation may return `VK_FALSE` in `optimalDeviceAccess`
if `identicalMemoryLayout` is `VK_FALSE`.
If `identicalMemoryLayout` is `VK_TRUE`, `optimalDeviceAccess`
must be `VK_TRUE`.

The implementation may return `VK_TRUE` in `optimalDeviceAccess`
while `identicalMemoryLayout` is `VK_FALSE`.
In this situation, any device performance impact should not be measurable.

If [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md)::`format` is a
block-compressed format and [vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md)
returns `VK_SUCCESS`, the implementation must return `VK_TRUE` in
`optimalDeviceAccess`.

**NOTE**
Applications can make use of `optimalDeviceAccess` to determine their
resource copying strategy.
If a resource is expected to be accessed more on device than on the host,
and the implementation considers the resource sub-optimally accessed, it is
likely better to use device copies instead.

**NOTE**
Layout not being identical yet still considered optimal for device access
could happen if the implementation has different memory layout patterns,
some of which are easier to access on the host.

**NOTE**
The most practical reason for `optimalDeviceAccess` to be `VK_FALSE`
is that host image access may disable framebuffer compression where it would
otherwise have been enabled.
This represents far more efficient host image access since no compression
algorithm is required to read or write to the image, but it would impact
device access performance.
Some implementations may only set `optimalDeviceAccess` to
`VK_FALSE` if certain conditions are met, such as specific image usage
flags or creation flags.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_HOST_IMAGE_COPY_DEVICE_PERFORMANCE_QUERY`

### Structure Chaining
Extends the structure::
  * [VkImageFormatProperties2](VkImageFormatProperties2.md)

## See Also

reflink:VK_EXT_host_image_copy, reflink:VK_VERSION_1_4, `VkBool32`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkHostImageCopyDevicePerformanceQuery).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImageFormatProperties2](VkImageFormatProperties2.md), [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md), [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md).
