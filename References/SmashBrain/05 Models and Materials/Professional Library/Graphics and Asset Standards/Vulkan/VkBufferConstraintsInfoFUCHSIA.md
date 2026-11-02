---
title: "VkBufferConstraintsInfoFUCHSIA"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkBufferConstraintsInfoFUCHSIA

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkBufferConstraintsInfoFUCHSIA - Structure buffer-based buffer collection constraints

## C Specification

The `VkBufferConstraintsInfoFUCHSIA` structure is defined as:

```c
typedef struct VkBufferConstraintsInfoFUCHSIA {
    VkStructureType                             sType;
    const void*                                 pNext;
    VkBufferCreateInfo                          createInfo;
    VkFormatFeatureFlags                        requiredFormatFeatures;
    VkBufferCollectionConstraintsInfoFUCHSIA    bufferCollectionConstraints;
} VkBufferConstraintsInfoFUCHSIA;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure
  * `createInfo` is a pointer to a [VkBufferCreateInfo](VkBufferCreateInfo.md) struct
    describing the buffer attributes for the buffer collection
  * `requiredFormatFeatures` is a bitmask of
    [VkFormatFeatureFlagBits](VkFormatFeatureFlagBits.md) required features of the buffers in the
    buffer collection
  * `bufferCollectionConstraints` is used to supply parameters for the
    negotiation and allocation of the buffer collection

## Description

### Valid Usage
  * 
    The `requiredFormatFeatures` bitmask of
    [VkFormatFeatureFlagBits](VkFormatFeatureFlagBits.md) must be chosen from among the buffer
    compatible format features listed in
    [buffer compatible format features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#buffer-compatible-format-features)

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_BUFFER_CONSTRAINTS_INFO_FUCHSIA`
*  `pNext` must be `NULL`
*  `createInfo` must be a valid [VkBufferCreateInfo](VkBufferCreateInfo.md) structure
*  If `requiredFormatFeatures` is not `0`, `requiredFormatFeatures` must be a valid combination of [VkFormatFeatureFlagBits](VkFormatFeatureFlagBits.md) values
*  `bufferCollectionConstraints` must be a valid [VkBufferCollectionConstraintsInfoFUCHSIA](VkBufferCollectionConstraintsInfoFUCHSIA.md) structure

## See Also

reflink:VK_FUCHSIA_buffer_collection, [VkBufferCollectionConstraintsInfoFUCHSIA](VkBufferCollectionConstraintsInfoFUCHSIA.md), [VkBufferCreateInfo](VkBufferCreateInfo.md), tlink:VkFormatFeatureFlags, [VkStructureType](VkStructureType.md), `vkSetBufferCollectionBufferConstraintsFUCHSIA`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkBufferConstraintsInfoFUCHSIA).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBufferCollectionConstraintsInfoFUCHSIA](VkBufferCollectionConstraintsInfoFUCHSIA.md), [VkBufferCreateInfo](VkBufferCreateInfo.md), [VkFormatFeatureFlagBits](VkFormatFeatureFlagBits.md), [VkStructureType](VkStructureType.md).
