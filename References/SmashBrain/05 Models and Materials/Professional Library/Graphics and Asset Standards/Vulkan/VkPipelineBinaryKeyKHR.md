---
title: "VkPipelineBinaryKeyKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# VkPipelineBinaryKeyKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPipelineBinaryKeyKHR - Structure specifying a key to a pipeline binary

## C Specification

The `VkPipelineBinaryKeyKHR` structure is defined as:

```c
typedef struct VkPipelineBinaryKeyKHR {
    VkStructureType    sType;
    void*              pNext;
    uint32_t           keySize;
    uint8_t            key[VK_MAX_PIPELINE_BINARY_KEY_SIZE_KHR];
} VkPipelineBinaryKeyKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `keySize` is the size, in bytes, of valid data returned in
    `key`.
  * `key` is a buffer of opaque data specifying a pipeline binary key.

## Description

Any returned values beyond the first `keySize` bytes are undefined:.
Implementations must return a `keySize` greater than 0, and
less-or-equal to `VK_MAX_PIPELINE_BINARY_KEY_SIZE_KHR`.

Two keys are considered equal if `keySize` is equal and the first
`keySize` bytes of `key` compare equal.

Implementations may return a different `keySize` for different
binaries.

Implementations should ensure that `keySize` is large enough to
uniquely identify a pipeline binary.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PIPELINE_BINARY_KEY_KHR`
*  `pNext` must be `NULL`
*  Each element of `key` must be a valid pointer to an array of `keySize` `uint8_t` values
*  `keySize` must be greater than `0`

## See Also

reflink:VK_KHR_pipeline_binary, `VkPipelineBinaryKeysAndDataKHR`, [VkStructureType](VkStructureType.md), [vkGetPipelineBinaryDataKHR](vkGetPipelineBinaryDataKHR.md), [vkGetPipelineKeyKHR](vkGetPipelineKeyKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineBinaryKeyKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [vkGetPipelineBinaryDataKHR](vkGetPipelineBinaryDataKHR.md), [vkGetPipelineKeyKHR](vkGetPipelineKeyKHR.md).
