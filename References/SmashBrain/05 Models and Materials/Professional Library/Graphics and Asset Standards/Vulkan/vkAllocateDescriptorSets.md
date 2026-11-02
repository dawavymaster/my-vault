---
title: "vkAllocateDescriptorSets"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc"
license: "CC-BY-4.0"
---

# vkAllocateDescriptorSets

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkAllocateDescriptorSets - Allocate one or more descriptor sets

## C Specification

To allocate descriptor sets from a descriptor pool, call:

```c
VkResult vkAllocateDescriptorSets(
    VkDevice                                    device,
    const VkDescriptorSetAllocateInfo*          pAllocateInfo,
    VkDescriptorSet*                            pDescriptorSets);
```

## Parameters

  * `device` is the logical device that owns the descriptor pool.
  * `pAllocateInfo` is a pointer to a [VkDescriptorSetAllocateInfo](VkDescriptorSetAllocateInfo.md)
    structure describing parameters of the allocation.
  * `pDescriptorSets` is a pointer to an array of `VkDescriptorSet`
    handles in which the resulting descriptor set objects are returned.

## Description

The allocated descriptor sets are returned in `pDescriptorSets`.

When a descriptor set is allocated, the initial state is largely
uninitialized and all descriptors are undefined:, with the exception that
samplers with a non-null `pImmutableSamplers` are initialized on
allocation.
Descriptors also become undefined: if the underlying resource or view object
is destroyed.
Descriptor sets containing undefined: descriptors can still be bound and
used, subject to the following conditions:

  * For descriptor set bindings created with the
    `VK_DESCRIPTOR_BINDING_PARTIALLY_BOUND_BIT` bit set, all descriptors
    in that binding that are dynamically used must have been populated
    before the descriptor set is [consumed](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-binding).
  * For descriptor set bindings created without the
    `VK_DESCRIPTOR_BINDING_PARTIALLY_BOUND_BIT` bit set, all descriptors
    in that binding that are statically used must have been populated
    before the descriptor set is [consumed](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-binding).
  * Descriptor bindings with descriptor type of
    `VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK` can be undefined: when
    the descriptor set is [consumed](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-binding); though values in
    that block will be undefined:.
  * Entries that are not used by a pipeline can have undefined:
    descriptors.

If a call to `vkAllocateDescriptorSets` would cause the total number of
descriptor sets allocated from the pool to exceed the value of
[VkDescriptorPoolCreateInfo](VkDescriptorPoolCreateInfo.md)::`maxSets` used to create
`pAllocateInfo`->descriptorPool, then the allocation may fail due to
lack of space in the descriptor pool.
Similarly, the allocation may fail due to lack of space if the call to
`vkAllocateDescriptorSets` would cause the number of any given
descriptor type to exceed the sum of all the `descriptorCount` members
of each element of [VkDescriptorPoolCreateInfo](VkDescriptorPoolCreateInfo.md)::`pPoolSizes` with a
`type` equal to that type.

Additionally, the allocation may also fail if a call to
`vkAllocateDescriptorSets` would cause the total number of inline
uniform block bindings allocated from the pool to exceed the value of
[VkDescriptorPoolInlineUniformBlockCreateInfo](VkDescriptorPoolInlineUniformBlockCreateInfo.md)::`maxInlineUniformBlockBindings`
used to create the descriptor pool.

If the allocation fails due to no more space in the descriptor pool, and not
because of system or device memory exhaustion, then
`VK_ERROR_OUT_OF_POOL_MEMORY` must be returned.

`vkAllocateDescriptorSets` can be used to create multiple descriptor
sets.
If the creation of any of those descriptor sets fails, then the
implementation must destroy all successfully created descriptor set objects
from this command, set all entries of the `pDescriptorSets` array to
dlink:VK_NULL_HANDLE and return the error.

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pAllocateInfo` must be a valid pointer to a valid [VkDescriptorSetAllocateInfo](VkDescriptorSetAllocateInfo.md) structure
*  `pDescriptorSets` must be a valid pointer to an array of `pAllocateInfo`->descriptorSetCount `VkDescriptorSet` handles
*  The device must have been created with at least `1` queue
*  `pAllocateInfo`->descriptorSetCount must be greater than `0`

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_FRAGMENTED_POOL`
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_OUT_OF_POOL_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_VERSION_1_0, `VkDescriptorSet`, [VkDescriptorSetAllocateInfo](VkDescriptorSetAllocateInfo.md), `VkDevice`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkAllocateDescriptorSets).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDescriptorPoolCreateInfo](VkDescriptorPoolCreateInfo.md), [VkDescriptorPoolInlineUniformBlockCreateInfo](VkDescriptorPoolInlineUniformBlockCreateInfo.md), [VkDescriptorSetAllocateInfo](VkDescriptorSetAllocateInfo.md), [VkResult](VkResult.md).
