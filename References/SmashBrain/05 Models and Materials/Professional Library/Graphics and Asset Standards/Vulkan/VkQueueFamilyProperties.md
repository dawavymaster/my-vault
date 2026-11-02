---
title: "VkQueueFamilyProperties"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc"
license: "CC-BY-4.0"
---

# VkQueueFamilyProperties

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkQueueFamilyProperties - Structure providing information about a queue family

## C Specification

The `VkQueueFamilyProperties` structure is defined as:

```c
typedef struct VkQueueFamilyProperties {
    VkQueueFlags    queueFlags;
    uint32_t        queueCount;
    uint32_t        timestampValidBits;
    VkExtent3D      minImageTransferGranularity;
} VkQueueFamilyProperties;
```

## Members

  * `queueFlags` is a bitmask of [VkQueueFlagBits](VkQueueFlagBits.md) indicating
    capabilities of the queues in this queue family.
  * `queueCount` is the unsigned integer count of queues in this queue
    family.
    Each queue family must support at least one queue.
  * `timestampValidBits` is the unsigned integer count of meaningful
    bits in the timestamps written via
    [vkCmdWriteTimestamp2](vkCmdWriteTimestamp2.md) or
    [vkCmdWriteTimestamp](vkCmdWriteTimestamp.md).
    The valid range for the count is 36 to 64 bits, or a value of 0,
    indicating no support for timestamps.
    Bits outside the valid range are guaranteed to be zeros.
  * `minImageTransferGranularity` is the minimum granularity supported
    for image transfer operations on the queues in this queue family.

## Description

The value returned in `minImageTransferGranularity` has a unit of
compressed texel blocks for images having a block-compressed format, and a
unit of texels otherwise.

Possible values of `minImageTransferGranularity` are:

  * $(0,0,0)$ specifies that only whole mip levels must be transferred
    using the image transfer operations on the corresponding queues.
    In this case, the following restrictions apply to all offset and extent
    parameters of image transfer operations:
    * The `x`, `y`, and `z` members of a `VkOffset3D`
     parameter must always be zero.
    * The `width`, `height`, and `depth` members of a
     `VkExtent3D` parameter must always match the width, height, and
     depth of the image subresource corresponding to the parameter,
     respectively.
  * $(A~x~, A~y~, A~z~)$ where $A~x~$, $A~y~$, and $A~z~$
    are all integer powers of two.
    In this case the following restrictions apply to all image transfer
    operations:
    * `x`, `y`, and `z` of a `VkOffset3D` parameter must be
     integer multiples of $A~x~$, $A~y~$, and $A~z~$,
     respectively.
    * `width` of a `VkExtent3D` parameter must be an integer
     multiple of $A~x~$, or else $`x` {plus} `width`$ must
     equal the width of the image subresource corresponding to the
     parameter.
    * `height` of a `VkExtent3D` parameter must be an integer
     multiple of $A~y~$, or else $`y` {plus} `height`$ must
     equal the height of the image subresource corresponding to the
     parameter.
    * `depth` of a `VkExtent3D` parameter must be an integer
     multiple of $A~z~$, or else $`z` {plus} `depth`$ must
     equal the depth of the image subresource corresponding to the
     parameter.
    * If the format of the image corresponding to the parameters is one of
     the block-compressed formats then for the purposes of the above
     calculations the granularity must be scaled up by the compressed texel
     block dimensions.

Queues supporting graphics and/or compute
and/or, if the [`maintenance11`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance11) feature is
supported, transfer
operations, must report $(1,1,1)$ in `minImageTransferGranularity`,
meaning that there are no additional restrictions on the granularity of
image transfer operations for these queues.
Other queues supporting image transfer operations are only required: to
support whole mip level transfers, thus `minImageTransferGranularity`
for queues belonging to such queue families may be $(0,0,0)$.

If the [`maintenance11`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance11) feature is supported,
[VkQueueFamilyOptimalImageTransferGranularityPropertiesKHR](VkQueueFamilyOptimalImageTransferGranularityPropertiesKHR.md)::`optimalImageTransferGranularity`
can be used to determine the optimal image transfer granularity for a
particular queue family.

The [Device Memory](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-device) section describes memory properties
queried from the physical device.

For physical device feature queries see the [Features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features) chapter.

## See Also

reflink:VK_VERSION_1_0, `VkExtent3D`, `VkQueueFamilyProperties2`, tlink:VkQueueFlags, [vkGetPhysicalDeviceQueueFamilyProperties](vkGetPhysicalDeviceQueueFamilyProperties.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkQueueFamilyProperties).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkQueueFamilyOptimalImageTransferGranularityPropertiesKHR](VkQueueFamilyOptimalImageTransferGranularityPropertiesKHR.md), [VkQueueFlagBits](VkQueueFlagBits.md), [vkCmdWriteTimestamp](vkCmdWriteTimestamp.md), [vkCmdWriteTimestamp2](vkCmdWriteTimestamp2.md), [vkGetPhysicalDeviceQueueFamilyProperties](vkGetPhysicalDeviceQueueFamilyProperties.md).
