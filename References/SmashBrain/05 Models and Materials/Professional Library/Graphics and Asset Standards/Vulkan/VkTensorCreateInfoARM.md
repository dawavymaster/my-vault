---
title: "VkTensorCreateInfoARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkTensorCreateInfoARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkTensorCreateInfoARM - Structure specifying the parameters of a newly created tensor object

## C Specification

The `VkTensorCreateInfoARM` structure is defined as:

```c
typedef struct VkTensorCreateInfoARM {
    VkStructureType                  sType;
    const void*                      pNext;
    VkTensorCreateFlagsARM           flags;
    const VkTensorDescriptionARM*    pDescription;
    VkSharingMode                    sharingMode;
    uint32_t                         queueFamilyIndexCount;
    const uint32_t*                  pQueueFamilyIndices;
} VkTensorCreateInfoARM;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of `VkTensorCreateFlagBitsARM` describing
    additional parameters of the tensor.
  * `pDescription` is a pointer to an instance of
    [VkTensorDescriptionARM](VkTensorDescriptionARM.md) describing the tensor.
  * `sharingMode` is a [VkSharingMode](VkSharingMode.md) value specifying the sharing
    mode of the tensor when it will be accessed by multiple queue families.
  * `queueFamilyIndexCount` is the number of entries in the
    `pQueueFamilyIndices` array.
  * `pQueueFamilyIndices` is a list of queue families that will access
    this tensor (ignored if `sharingMode` is not
    `VK_SHARING_MODE_CONCURRENT`).

## Description

To determine the set of valid `usage` bits for a given tensor format,
call [vkGetPhysicalDeviceFormatProperties2](vkGetPhysicalDeviceFormatProperties2.md) with
[VkTensorFormatPropertiesARM](VkTensorFormatPropertiesARM.md) in the `pNext` chain.

### Tensor Creation Limits
Valid values for some tensor creation parameters are limited by a numerical
upper bound or by inclusion in a bitset.

Several limiting values are defined below.
The limiting values are referenced by the relevant valid usage statements of
`VkTensorCreateInfoARM`.

  * Let the $uint64_t tensorElements$ define the number of data elements
    in the tensor computed as the product of all
    `VkTensorCreateInfoARM`::`pDescription`->pDimensions[i] for i
    between 0 and
    `VkTensorCreateInfoARM`::`pDescription`->dimensionCount - 1.

### Valid Usage
  * 
    If `pDescription`->tiling is `VK_TENSOR_TILING_OPTIMAL_ARM`,
    `pDescription`->pStrides must be `NULL`
  * 
    `tensorElements` (as defined in
    [https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-tensor-creation-limits](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-tensor-creation-limits)) must not be greater than
    [VkPhysicalDeviceTensorPropertiesARM](VkPhysicalDeviceTensorPropertiesARM.md)::`maxTensorElements`
  * 
    If `sharingMode` is `VK_SHARING_MODE_CONCURRENT`,
    `pQueueFamilyIndices` must be a valid pointer to an array of
    `queueFamilyIndexCount` `uint32_t` values
  * 
    If the [`maintenance11`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance11) feature is enabled
    and `sharingMode` is `VK_SHARING_MODE_CONCURRENT`, then
    `queueFamilyIndexCount` must be greater than `0`
  * 
    If
    the [`maintenance11`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance11) feature is not
    enabled and
    `sharingMode` is `VK_SHARING_MODE_CONCURRENT`, then
    `queueFamilyIndexCount` must be greater than `1`
  * 
    If `sharingMode` is `VK_SHARING_MODE_CONCURRENT`, each element
    of `pQueueFamilyIndices` must be unique and must be less than
    `pQueueFamilyPropertyCount` returned by either
    [vkGetPhysicalDeviceQueueFamilyProperties](vkGetPhysicalDeviceQueueFamilyProperties.md) or
    [vkGetPhysicalDeviceQueueFamilyProperties2](vkGetPhysicalDeviceQueueFamilyProperties2.md) for the
    `physicalDevice` that was used to create `device`
  * 
    If the `pNext` chain includes a
    [VkExternalMemoryTensorCreateInfoARM](VkExternalMemoryTensorCreateInfoARM.md) structure, its
    `handleTypes` member must only contain bits that are also in
    `VkExternalTensorPropertiesARM`::`externalMemoryProperties`.compatibleHandleTypes,
    as returned by `vkGetPhysicalDeviceExternalTensorPropertiesARM` with
    `pExternalTensorInfo`->handleType equal to any one of the handle
    types specified in
    [VkExternalMemoryTensorCreateInfoARM](VkExternalMemoryTensorCreateInfoARM.md)::`handleTypes`
  * 
    If `flags` includes
    `VK_TENSOR_CREATE_DESCRIPTOR_BUFFER_CAPTURE_REPLAY_BIT_ARM`, the
    [`descriptorBufferCaptureReplay`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorBufferCaptureReplay)
    feature must be enabled
  * 
    If the `pNext` chain includes a
    [VkOpaqueCaptureDescriptorDataCreateInfoEXT](VkOpaqueCaptureDescriptorDataCreateInfoEXT.md) structure, `flags`
    must contain
    `VK_TENSOR_CREATE_DESCRIPTOR_BUFFER_CAPTURE_REPLAY_BIT_ARM`
  * 
    If `pDescription`->usage does not have any of the following bits set
    (i.e. if it is not possible to create a tensor view for this tensor),
    then the [format features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-tensor-view-format-features) must
    contain the format feature flags required by the `usage` flags for
    `pDescription`->format as indicated in the
    [https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#format-feature-dependent-usage-flags](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#format-feature-dependent-usage-flags) section
    * `VK_TENSOR_USAGE_SHADER_BIT_ARM`
    * `VK_TENSOR_USAGE_DATA_GRAPH_BIT_ARM`
  * 
    If the [`protectedMemory`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-protectedMemory) feature is not
    enabled, `flags` must not contain
    `VK_TENSOR_CREATE_PROTECTED_BIT_ARM`
  * 
    If [VkOpaqueCaptureDataCreateInfoEXT](VkOpaqueCaptureDataCreateInfoEXT.md)::`pData` is not `NULL`,
    `flags` must contain
    `VK_TENSOR_CREATE_DESCRIPTOR_HEAP_CAPTURE_REPLAY_BIT_ARM`
  * 
    If `flags` contains
    `VK_TENSOR_CREATE_DESCRIPTOR_HEAP_CAPTURE_REPLAY_BIT_ARM`,
    [VkOpaqueCaptureDataCreateInfoEXT](VkOpaqueCaptureDataCreateInfoEXT.md)::`pData`->size must be equal
    to [`tensorCaptureReplayOpaqueDataSize`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-tensorCaptureReplayOpaqueDataSize)
  * 
    If a [VkTensorRollingBackingCreateInfoARM](VkTensorRollingBackingCreateInfoARM.md) structure is included in
    the `pNext` chain of `VkTensorCreateInfoARM`, then
    `pDescription`->tiling must be `VK_TENSOR_TILING_LINEAR_ARM`,
    `VK_TENSOR_TILING_BRICK_16_WIDE_ARM`,
    `VK_TENSOR_TILING_BRICK_8_WIDE_ARM`, or
    `VK_TENSOR_TILING_BRICK_4_WIDE_ARM`
  * 
    If a [VkTensorRollingBackingCreateInfoARM](VkTensorRollingBackingCreateInfoARM.md) structure is included in
    the `pNext` chain of `VkTensorCreateInfoARM`, then
    `pDescription`->dimensionCount must be less than or equal to `4`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_TENSOR_CREATE_INFO_ARM`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkExternalMemoryTensorCreateInfoARM](VkExternalMemoryTensorCreateInfoARM.md), [VkOpaqueCaptureDataCreateInfoEXT](VkOpaqueCaptureDataCreateInfoEXT.md), [VkOpaqueCaptureDescriptorDataCreateInfoEXT](VkOpaqueCaptureDescriptorDataCreateInfoEXT.md), or [VkTensorRollingBackingCreateInfoARM](VkTensorRollingBackingCreateInfoARM.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `flags` is not `0`, `flags` must be a valid combination of `VkTensorCreateFlagBitsARM` values
*  `pDescription` must be a valid pointer to a valid [VkTensorDescriptionARM](VkTensorDescriptionARM.md) structure
*  `sharingMode` must be a valid [VkSharingMode](VkSharingMode.md) value

## See Also

reflink:VK_ARM_tensors, `VkDeviceTensorMemoryRequirementsARM`, [VkSharingMode](VkSharingMode.md), [VkStructureType](VkStructureType.md), tlink:VkTensorCreateFlagsARM, [VkTensorDescriptionARM](VkTensorDescriptionARM.md), `vkCreateTensorARM`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkTensorCreateInfoARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkExternalMemoryTensorCreateInfoARM](VkExternalMemoryTensorCreateInfoARM.md), [VkOpaqueCaptureDataCreateInfoEXT](VkOpaqueCaptureDataCreateInfoEXT.md), [VkOpaqueCaptureDescriptorDataCreateInfoEXT](VkOpaqueCaptureDescriptorDataCreateInfoEXT.md), [VkPhysicalDeviceTensorPropertiesARM](VkPhysicalDeviceTensorPropertiesARM.md), [VkSharingMode](VkSharingMode.md), [VkStructureType](VkStructureType.md), [VkTensorDescriptionARM](VkTensorDescriptionARM.md), [VkTensorFormatPropertiesARM](VkTensorFormatPropertiesARM.md), [VkTensorRollingBackingCreateInfoARM](VkTensorRollingBackingCreateInfoARM.md), [vkGetPhysicalDeviceFormatProperties2](vkGetPhysicalDeviceFormatProperties2.md), [vkGetPhysicalDeviceQueueFamilyProperties](vkGetPhysicalDeviceQueueFamilyProperties.md), [vkGetPhysicalDeviceQueueFamilyProperties2](vkGetPhysicalDeviceQueueFamilyProperties2.md).
