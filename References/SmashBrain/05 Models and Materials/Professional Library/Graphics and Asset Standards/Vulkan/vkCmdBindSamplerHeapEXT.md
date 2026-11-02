---
title: "vkCmdBindSamplerHeapEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorheaps.adoc"
license: "CC-BY-4.0"
---

# vkCmdBindSamplerHeapEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorheaps.adoc). Copyright 2024-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdBindSamplerHeapEXT - Binds a sampler heap to a command buffer

## C Specification

To bind a sampler heap to a command buffer, call:

```c
void vkCmdBindSamplerHeapEXT(
    VkCommandBuffer                             commandBuffer,
    const VkBindHeapInfoEXT*                    pBindInfo);
```

## Parameters

  * `commandBuffer` is the command buffer that the sampler heap will be
    bound to.
  * `pBindInfo` is a `VkBindHeapInfoEXT` specifying the device
    address range used for the heap and any implementation reservations.

## Description

Addresses in the range defined by `pBindInfo`->heapRange are bound as
the sampler heap.
The application can access samplers and data through this heap anywhere
except for the reserved range specified by
`pBindInfo`->reservedRangeOffset.
Addresses in the range $[`pBindInfo`->reservedRangeOffset,
`pBindInfo`->reservedRangeOffset {plus}
`pBindInfo`->reservedRangeSize)$ are reserved for the implementation and
must not be accessed by the application at any time from when this command
is recorded until there are no command buffers with that range bound.

The reserved range is bound to the command buffer until it has been reset.

**NOTE**
Implementations may require a larger sampler heap reservation to store
embedded sampler descriptors when used in a mapping, as advertised by
[`minSamplerHeapReservedRangeWithEmbedded`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-minSamplerHeapReservedRangeWithEmbedded).

Shaders executed by commands recorded after this command can use the
specified sampler heap to access resources.
`pBindInfo`->heapRange.address will be available to shaders to access
samplers and data through the `SamplerHeapEXT` `BuiltIn` or via
[shader bindings](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptorheaps-bindings).

When `vkCmdBindSamplerHeapEXT` is recorded, it
[immediately invalidates all non-heap
descriptor state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptorheaps-invalidate-sets).
Similarly, recording any non-heap descriptor state commands immediately
invalidates state set by this command.

### Valid Usage
  * 
    The sum of `pBindInfo`->reservedRangeOffset and
    `pBindInfo`->reservedRangeSize must be less than or equal to
    `pBindInfo`->heapRange.size
  * 
    `pBindInfo`->reservedRangeSize must be greater than or equal to
    [`minSamplerHeapReservedRange`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-minSamplerHeapReservedRange)
  * 
    `pBindInfo`->heapRange.size must be less than or equal to
    [`maxSamplerHeapSize`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxSamplerHeapSize)
  * 
    `pBindInfo`->heapRange.address must be a multiple of
    [`samplerHeapAlignment`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-samplerHeapAlignment)
  * 
    `pBindInfo`->reservedRangeOffset must be a multiple of
    [`samplerDescriptorAlignment`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-samplerDescriptorAlignment)
  * 
    Memory bound to addresses in the range
    $[`pBindInfo`->heapRange.address {plus}
    `pBindInfo`->reservedRangeOffset, `pBindInfo`->heapRange.address
    {plus} `pBindInfo`->reservedRangeOffset {plus}
    `pBindInfo`->reservedRangeSize)$ must not be
    [bound to any other command buffer as a
    reserved range](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptorheaps-reservedranges) for any heap unless the reserved range matches exactly
    and it is the same heap type
  * 
    `heapRange` must be a device address range allocated to the
    application from a buffer created with the
    `VK_BUFFER_USAGE_DESCRIPTOR_HEAP_BIT_EXT` usage flag set
  * 
    If `commandBuffer` is a secondary command buffer, it must have
    begun with
    [VkCommandBufferInheritanceDescriptorHeapInfoEXT](VkCommandBufferInheritanceDescriptorHeapInfoEXT.md)::`pSamplerHeapBindInfo`
    equal to `NULL`

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pBindInfo` must be a valid pointer to a valid `VkBindHeapInfoEXT` structure
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT`, or `VK_QUEUE_GRAPHICS_BIT` operations
*  This command must only be called outside of a video coding scope

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Both|Outside|VK_QUEUE_COMPUTE_BIT + 
VK_QUEUE_GRAPHICS_BIT|State
```

### Conditional Rendering
vkCmdBindSamplerHeapEXT is not affected by conditional rendering

## See Also

reflink:VK_EXT_descriptor_heap, `VkBindHeapInfoEXT`, [VkCommandBuffer](VkCommandBuffer.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdBindSamplerHeapEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkCommandBufferInheritanceDescriptorHeapInfoEXT](VkCommandBufferInheritanceDescriptorHeapInfoEXT.md).
