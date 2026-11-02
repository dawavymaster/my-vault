---
title: "VkDescriptorBufferInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc"
license: "CC-BY-4.0"
---

# VkDescriptorBufferInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDescriptorBufferInfo - Structure specifying descriptor buffer information

## C Specification

The `VkDescriptorBufferInfo` structure is defined as:

```c
typedef struct VkDescriptorBufferInfo {
    VkBuffer        buffer;
    VkDeviceSize    offset;
    VkDeviceSize    range;
} VkDescriptorBufferInfo;
```

## Members

  * `buffer` is
dlink:VK_NULL_HANDLE or
the buffer resource.
  * `offset` is the offset in bytes from the start of `buffer`.
    Access to buffer memory via this descriptor uses addressing that is
    relative to this starting offset.
  * `range` is the size in bytes that is used for this descriptor
    update, or `VK_WHOLE_SIZE` to use the range from `offset` to the
    end of the buffer.
**NOTE**
When setting `range` to `VK_WHOLE_SIZE`, the
[effective range](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#buffer-info-effective-range) must not be larger than
the maximum range for the descriptor type ([`maxUniformBufferRange`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxUniformBufferRange) or [`maxStorageBufferRange`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxStorageBufferRange)).
This means that `VK_WHOLE_SIZE` is not typically useful in the common
case where uniform buffer descriptors are suballocated from a buffer that is
much larger than `maxUniformBufferRange`.

## Description

For `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER_DYNAMIC` and
`VK_DESCRIPTOR_TYPE_STORAGE_BUFFER_DYNAMIC` descriptor types,
`offset` is the base offset from which the dynamic offset is applied and
`range` is the static size used for all dynamic offsets.

When `range` is `VK_WHOLE_SIZE` the effective range is calculated at
[vkUpdateDescriptorSets](vkUpdateDescriptorSets.md) by taking the size of `buffer` minus the
`offset`.

### Valid Usage
  * 
    `offset` must be less than the size of `buffer`
  * 
    If `range` is not equal to `VK_WHOLE_SIZE`, `range` must be
    greater than `0`
  * 
    If `range` is not equal to `VK_WHOLE_SIZE`, `range` must be
    less than or equal to the size of `buffer` minus `offset`
  * 
    If the [`nullDescriptor`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-nullDescriptor) feature is not
    enabled, `buffer` must not be dlink:VK_NULL_HANDLE
  * 
    If `buffer` is dlink:VK_NULL_HANDLE, `offset` must be zero and
    `range` must be `VK_WHOLE_SIZE`

### Valid Usage (Implicit)
*  If `buffer` is not dlink:VK_NULL_HANDLE, `buffer` must be a valid `VkBuffer` handle

## See Also

reflink:VK_VERSION_1_0, `VkBuffer`, `VkDeviceSize`, [VkWriteDescriptorSet](VkWriteDescriptorSet.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDescriptorBufferInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkWriteDescriptorSet](VkWriteDescriptorSet.md), [vkUpdateDescriptorSets](vkUpdateDescriptorSets.md).
