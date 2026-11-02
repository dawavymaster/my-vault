---
title: "VkTensorViewCreateInfoARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkTensorViewCreateInfoARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkTensorViewCreateInfoARM - Structure specifying parameters of a newly created tensor view

## C Specification

The `VkTensorViewCreateInfoARM` structure is defined as:

```c
typedef struct VkTensorViewCreateInfoARM {
    VkStructureType               sType;
    const void*                   pNext;
    VkTensorViewCreateFlagsARM    flags;
    VkTensorARM                   tensor;
    VkFormat                      format;
} VkTensorViewCreateInfoARM;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is reserved for future use.
  * `tensor` is a `VkTensorARM` on which the view will be created.
  * `format` is a [VkFormat](VkFormat.md) describing the format and type used to
    interpret elements in the tensor.

## Description

If `tensor` was created with the
`VK_TENSOR_CREATE_MUTABLE_FORMAT_BIT_ARM` flag, `format` can be
different from the tensor's format, but if they are not equal they must be
_compatible_.
Tensor format compatibility is defined in the
[Format Compatibility Classes](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-compatibility-classes) section.
Views of compatible formats will have the same mapping between element
locations irrespective of the `format`, with only the interpretation of
the bit pattern changing.

**NOTE**
Values intended to be used with one view format may not be exactly
preserved when written or read through a different format.
For example, an integer value that happens to have the bit pattern of a
floating-point denorm or NaN may be flushed or canonicalized when written
or read through a view with a floating-point format.
Similarly, a value written through a signed normalized format that has a bit
pattern exactly equal to $-2^b^$ may be changed to $-2^b^ {plus} 1$
as described in [Conversion from Normalized
Fixed-Point to Floating-Point](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fundamentals-fixedfpconv).

### Valid Usage
  * 
    If `tensor` was not created with
    `VK_TENSOR_CREATE_MUTABLE_FORMAT_BIT_ARM` flag, `format` must
    be identical to the `format` used to create `tensor`
  * 
    If `tensor` was created with
    `VK_TENSOR_CREATE_MUTABLE_FORMAT_BIT_ARM` flag, `format` must
    be compatible with the `format` used to create `tensor`, as
    defined in [Format Compatibility
    Classes](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-compatibility-classes)
  * 
    If `flags` includes
    `VK_TENSOR_VIEW_CREATE_DESCRIPTOR_BUFFER_CAPTURE_REPLAY_BIT_ARM`,
    the
    [`descriptorBufferCaptureReplay`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorBufferCaptureReplay)
    feature must be enabled
  * 
    If the `pNext` chain includes a
    [VkOpaqueCaptureDescriptorDataCreateInfoEXT](VkOpaqueCaptureDescriptorDataCreateInfoEXT.md) structure, `flags`
    must contain
    `VK_TENSOR_VIEW_CREATE_DESCRIPTOR_BUFFER_CAPTURE_REPLAY_BIT_ARM`
  * 
    The `usage` flags of `tensor` must have at least one of the
    following bits set:
    * `VK_TENSOR_USAGE_SHADER_BIT_ARM`
    * `VK_TENSOR_USAGE_DATA_GRAPH_BIT_ARM`
  * 
    The tensor view's [format
    features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-tensor-view-format-features) must contain the format feature flags required by the
    `usage` flags of `tensor` for `format` as indicated in the
    [https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#format-feature-dependent-usage-flags](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#format-feature-dependent-usage-flags) section
  * 
    If `tensor` is non-sparse then it must be bound completely and
    contiguously to a single `VkDeviceMemory` object

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_TENSOR_VIEW_CREATE_INFO_ARM`
*  `pNext` must be `NULL` or a pointer to a valid instance of [VkOpaqueCaptureDescriptorDataCreateInfoEXT](VkOpaqueCaptureDescriptorDataCreateInfoEXT.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `flags` is not `0`, `flags` must be a valid combination of `VkTensorViewCreateFlagBitsARM` values
*  `tensor` must be a valid `VkTensorARM` handle
*  `format` must be a valid [VkFormat](VkFormat.md) value

## See Also

reflink:VK_ARM_tensors, reflink:VK_EXT_descriptor_heap, [VkFormat](VkFormat.md), `VkResourceDescriptorDataEXT`, [VkStructureType](VkStructureType.md), `VkTensorARM`, tlink:VkTensorViewCreateFlagsARM, [vkCreateTensorViewARM](vkCreateTensorViewARM.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkTensorViewCreateInfoARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkFormat](VkFormat.md), [VkOpaqueCaptureDescriptorDataCreateInfoEXT](VkOpaqueCaptureDescriptorDataCreateInfoEXT.md), [VkStructureType](VkStructureType.md), [vkCreateTensorViewARM](vkCreateTensorViewARM.md).
