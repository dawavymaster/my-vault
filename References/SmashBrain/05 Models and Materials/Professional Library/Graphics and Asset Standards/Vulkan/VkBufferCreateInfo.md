---
title: "VkBufferCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkBufferCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkBufferCreateInfo - Structure specifying the parameters of a newly created buffer object

## C Specification

The `VkBufferCreateInfo` structure is defined as:

```c
typedef struct VkBufferCreateInfo {
    VkStructureType        sType;
    const void*            pNext;
    VkBufferCreateFlags    flags;
    VkDeviceSize           size;
    VkBufferUsageFlags     usage;
    VkSharingMode          sharingMode;
    uint32_t               queueFamilyIndexCount;
    const uint32_t*        pQueueFamilyIndices;
} VkBufferCreateInfo;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of [VkBufferCreateFlagBits](VkBufferCreateFlagBits.md) specifying
    additional parameters of the buffer.
  * `size` is the size in bytes of the buffer to be created.
  * `usage` is a bitmask of [VkBufferUsageFlagBits](VkBufferUsageFlagBits.md) specifying
    allowed usages of the buffer.
  * `sharingMode` is a [VkSharingMode](VkSharingMode.md) value specifying the sharing
    mode of the buffer when it will be accessed by multiple queue families.
  * `queueFamilyIndexCount` is the number of entries in the
    `pQueueFamilyIndices` array.
  * `pQueueFamilyIndices` is a pointer to an array of queue families
    that will access this buffer.
    It is ignored if `sharingMode` is not
    `VK_SHARING_MODE_CONCURRENT`.

## Description

`usage` defines the [effective usage
flags](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fundamentals-effective-flags) for the buffer.
If the `pNext` chain includes a [VkBufferUsageFlags2CreateInfo](VkBufferUsageFlags2CreateInfo.md)
structure, `usage` is ignored, and the effective usage flags are defined
by [VkBufferUsageFlags2CreateInfo](VkBufferUsageFlags2CreateInfo.md)::`usage`.

If [VkBufferDeviceAddressAlignmentAllocateInfoVALVE](VkBufferDeviceAddressAlignmentAllocateInfoVALVE.md) is included in the
`pNext` chain, and a sparse buffer is being created, the alignment for
buffer device addresses can be controlled.
For non-sparse buffers, alignment requirements are specified at device
memory allocation time in [vkAllocateMemory](vkAllocateMemory.md) instead.
For implementations which allocate buffer device addresses regardless at
buffer create time, the implementation is expected to allocate buffer device
addresses with alignment equal to
[`maxBufferDeviceAddressAllocationAlignment`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxBufferDeviceAddressAllocationAlignment),
effectively ignoring any application-requested alignment.

### Valid Usage

  * 
    {empty}
    If the `pNext` chain does not include a
    [VkBufferUsageFlags2CreateInfo](VkBufferUsageFlags2CreateInfo.md) structure,
    `usage` must be a valid combination of [VkBufferUsageFlagBits](VkBufferUsageFlagBits.md)
    values
  * 
    {empty}
    If the `pNext` chain does not include a
    [VkBufferUsageFlags2CreateInfo](VkBufferUsageFlags2CreateInfo.md) structure,
    `usage` must not be 0
  * 
    `size` must be greater than `0`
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
    `pQueueFamilyPropertyCount` returned by
    either [vkGetPhysicalDeviceQueueFamilyProperties2](vkGetPhysicalDeviceQueueFamilyProperties2.md) or
    [vkGetPhysicalDeviceQueueFamilyProperties](vkGetPhysicalDeviceQueueFamilyProperties.md) for the
    `physicalDevice` that was used to create `device`
  * 
    If the [`sparseBinding`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-sparseBinding) feature is not
    enabled,
    `flags` must not contain `VK_BUFFER_CREATE_SPARSE_BINDING_BIT`
  * 
    If the [`sparseResidencyBuffer`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-sparseResidencyBuffer)
    feature is not enabled,
    `flags` must not contain
    `VK_BUFFER_CREATE_SPARSE_RESIDENCY_BIT`
  * 
    If the [`sparseResidencyAliased`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-sparseResidencyAliased)
    feature is not enabled,
    `flags` must not contain `VK_BUFFER_CREATE_SPARSE_ALIASED_BIT`
  * 
    If `flags` contains `VK_BUFFER_CREATE_SPARSE_RESIDENCY_BIT` or
    `VK_BUFFER_CREATE_SPARSE_ALIASED_BIT`, it must also contain
    `VK_BUFFER_CREATE_SPARSE_BINDING_BIT`
  * 
    If the `pNext` chain includes a
    [VkExternalMemoryBufferCreateInfo](VkExternalMemoryBufferCreateInfo.md) structure, its `handleTypes`
    member must only contain bits that are also in
    `VkExternalBufferProperties`::`externalMemoryProperties`.compatibleHandleTypes,
    as returned by `vkGetPhysicalDeviceExternalBufferProperties` with
    `pExternalBufferInfo`->handleType equal to any one of the handle
    types specified in
    [VkExternalMemoryBufferCreateInfo](VkExternalMemoryBufferCreateInfo.md)::`handleTypes`
  * 
    If the [`protectedMemory`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-protectedMemory) feature is
    not enabled, `flags` must not contain
    `VK_BUFFER_CREATE_PROTECTED_BIT`
  * 
    If any of the bits `VK_BUFFER_CREATE_SPARSE_BINDING_BIT`,
    `VK_BUFFER_CREATE_SPARSE_RESIDENCY_BIT`, or
    `VK_BUFFER_CREATE_SPARSE_ALIASED_BIT` are set,
    `VK_BUFFER_CREATE_PROTECTED_BIT` must not also be set
  * 
    If the `pNext` chain includes a
    `VkDedicatedAllocationBufferCreateInfoNV` structure, and the
    `dedicatedAllocation` member of the chained structure is
    `VK_TRUE`, then `flags` must not include
    `VK_BUFFER_CREATE_SPARSE_BINDING_BIT`,
    `VK_BUFFER_CREATE_SPARSE_RESIDENCY_BIT`, or
    `VK_BUFFER_CREATE_SPARSE_ALIASED_BIT`
  * 
    If [VkBufferDeviceAddressCreateInfoEXT](VkBufferDeviceAddressCreateInfoEXT.md)::`deviceAddress` is not
    zero, `flags` must include
    `VK_BUFFER_CREATE_DEVICE_ADDRESS_CAPTURE_REPLAY_BIT`
  * 
    If
    [VkBufferOpaqueCaptureAddressCreateInfo](VkBufferOpaqueCaptureAddressCreateInfo.md)::`opaqueCaptureAddress`
    is not zero, `flags` must include
    `VK_BUFFER_CREATE_DEVICE_ADDRESS_CAPTURE_REPLAY_BIT`
  * 
    If `flags` includes
    `VK_BUFFER_CREATE_DEVICE_ADDRESS_CAPTURE_REPLAY_BIT`, the
    [[VkPhysicalDeviceBufferDeviceAddressFeaturesEXT](VkPhysicalDeviceBufferDeviceAddressFeaturesEXT.md)::`bufferDeviceAddressCaptureReplay`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-bufferDeviceAddressCaptureReplayEXT)
    feature
or the
    [`bufferDeviceAddressCaptureReplay`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-bufferDeviceAddressCaptureReplay) feature
    must be enabled
  * 
    If `usage` includes `VK_BUFFER_USAGE_VIDEO_DECODE_SRC_BIT_KHR`
    or `VK_BUFFER_USAGE_VIDEO_DECODE_DST_BIT_KHR`,
    and `flags` does not include
    `VK_BUFFER_CREATE_VIDEO_PROFILE_INDEPENDENT_BIT_KHR`,
    then the `pNext` chain must include a
    [VkVideoProfileListInfoKHR](VkVideoProfileListInfoKHR.md) structure with `profileCount`
    greater than `0` and `pProfiles` including at least one
    [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md) structure with a `videoCodecOperation`
    member specifying a decode operation
  * 
    If `usage` includes `VK_BUFFER_USAGE_VIDEO_ENCODE_SRC_BIT_KHR`
    or `VK_BUFFER_USAGE_VIDEO_ENCODE_DST_BIT_KHR`,
    and `flags` does not include
    `VK_BUFFER_CREATE_VIDEO_PROFILE_INDEPENDENT_BIT_KHR`,
    then the `pNext` chain must include a
    [VkVideoProfileListInfoKHR](VkVideoProfileListInfoKHR.md) structure with `profileCount`
    greater than `0` and `pProfiles` including at least one
    [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md) structure with a `videoCodecOperation`
    member specifying an encode operation
  * 
    If `flags` includes
    `VK_BUFFER_CREATE_VIDEO_PROFILE_INDEPENDENT_BIT_KHR`, then
    [`videoMaintenance1`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-videoMaintenance1) must be enabled
  * 
    If the `pNext` chain includes a [VkVideoProfileListInfoKHR](VkVideoProfileListInfoKHR.md)
    structure and for any element of its `pProfiles` member
    `videoCodecOperation` is
    `VK_VIDEO_CODEC_OPERATION_DECODE_VP9_BIT_KHR`, then the
    [`videoDecodeVP9`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-videoDecodeVP9) feature must be
    enabled
  * 
    If the `pNext` chain includes a [VkVideoProfileListInfoKHR](VkVideoProfileListInfoKHR.md)
    structure and for any element of its `pProfiles` member
    `videoCodecOperation` is
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR`, then the
    [`videoEncodeAV1`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-videoEncodeAV1) feature must be
    enabled
  * 
    If the `pNext` chain includes a
    `VkVideoEncodeProfileRgbConversionInfoVALVE` structure, then the
    [`videoEncodeRgbConversion`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-videoEncodeRgbConversion)
    feature must be enabled
  * 
    `size` must be less than or equal to
    `VkPhysicalDeviceMaintenance4Properties`::`maxBufferSize`
  * 
    If `usage` includes
    `VK_BUFFER_USAGE_SAMPLER_DESCRIPTOR_BUFFER_BIT_EXT`, creating this
    `VkBuffer` must not cause the total required space for all
    currently valid buffers using this flag on the device to exceed
    [VkPhysicalDeviceDescriptorBufferPropertiesEXT](VkPhysicalDeviceDescriptorBufferPropertiesEXT.md)::`samplerDescriptorBufferAddressSpaceSize`
    or
    [VkPhysicalDeviceDescriptorBufferPropertiesEXT](VkPhysicalDeviceDescriptorBufferPropertiesEXT.md)::`descriptorBufferAddressSpaceSize`
  * 
    If `usage` includes
    `VK_BUFFER_USAGE_RESOURCE_DESCRIPTOR_BUFFER_BIT_EXT`, creating this
    `VkBuffer` must not cause the total required space for all
    currently valid buffers using this flag on the device to exceed
    [VkPhysicalDeviceDescriptorBufferPropertiesEXT](VkPhysicalDeviceDescriptorBufferPropertiesEXT.md)::`resourceDescriptorBufferAddressSpaceSize`
    or
    [VkPhysicalDeviceDescriptorBufferPropertiesEXT](VkPhysicalDeviceDescriptorBufferPropertiesEXT.md)::`descriptorBufferAddressSpaceSize`
  * 
    If `flags` includes
    `VK_BUFFER_CREATE_DESCRIPTOR_BUFFER_CAPTURE_REPLAY_BIT_EXT`, the
    [`descriptorBufferCaptureReplay`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorBufferCaptureReplay) feature must be enabled
  * 
    If the `pNext` chain includes a
    [VkOpaqueCaptureDescriptorDataCreateInfoEXT](VkOpaqueCaptureDescriptorDataCreateInfoEXT.md) structure, `flags`
    must contain
    `VK_BUFFER_CREATE_DESCRIPTOR_BUFFER_CAPTURE_REPLAY_BIT_EXT`
  * 
    If `usage` includes
    `VK_BUFFER_USAGE_PUSH_DESCRIPTORS_DESCRIPTOR_BUFFER_BIT_EXT`, the
    [`descriptorBufferPushDescriptors`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorBufferPushDescriptors) feature must be enabled
  * 
    If `usage` includes
    `VK_BUFFER_USAGE_PUSH_DESCRIPTORS_DESCRIPTOR_BUFFER_BIT_EXT`,
    [[VkPhysicalDeviceDescriptorBufferPropertiesEXT](VkPhysicalDeviceDescriptorBufferPropertiesEXT.md)::`bufferlessPushDescriptors`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-bufferlessPushDescriptors)
    must be `VK_FALSE`
  * 
    If `usage` includes
    `VK_BUFFER_USAGE_PUSH_DESCRIPTORS_DESCRIPTOR_BUFFER_BIT_EXT`,
    `usage` must contain at least one of
    `VK_BUFFER_USAGE_RESOURCE_DESCRIPTOR_BUFFER_BIT_EXT` or
    `VK_BUFFER_USAGE_SAMPLER_DESCRIPTOR_BUFFER_BIT_EXT`
  * 
    If the [`tileMemoryHeap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-tileMemoryHeap) feature is not
    enabled, `usage` must not include
    `VK_BUFFER_USAGE_TILE_MEMORY_BIT_QCOM`
  * 
    If `usage` includes `VK_BUFFER_USAGE_TILE_MEMORY_BIT_QCOM`, then
    `flags` must not contain any of the
`VK_BUFFER_CREATE_DEVICE_ADDRESS_CAPTURE_REPLAY_BIT`,
`VK_BUFFER_CREATE_DESCRIPTOR_BUFFER_CAPTURE_REPLAY_BIT_EXT`,
`VK_BUFFER_CREATE_VIDEO_PROFILE_INDEPENDENT_BIT_KHR`,
    `VK_BUFFER_CREATE_SPARSE_BINDING_BIT`,
    `VK_BUFFER_CREATE_SPARSE_RESIDENCY_BIT`,
    `VK_BUFFER_CREATE_SPARSE_ALIASED_BIT`, or
    `VK_BUFFER_CREATE_PROTECTED_BIT` flags
  * 
    If `usage` includes `VK_BUFFER_USAGE_TILE_MEMORY_BIT_QCOM`, then
    only the following `usages` may be set:
    * `VK_BUFFER_USAGE_UNIFORM_TEXEL_BUFFER_BIT`
    * `VK_BUFFER_USAGE_STORAGE_TEXEL_BUFFER_BIT`
    * `VK_BUFFER_USAGE_UNIFORM_BUFFER_BIT`
    * `VK_BUFFER_USAGE_STORAGE_BUFFER_BIT`
  * `VK_BUFFER_USAGE_SHADER_DEVICE_ADDRESS_BIT`
    * and if
     [VkPhysicalDeviceTileMemoryHeapPropertiesQCOM](VkPhysicalDeviceTileMemoryHeapPropertiesQCOM.md)::`tileBufferTransfers`
     is `VK_TRUE` then additionally
     `VK_BUFFER_USAGE_TRANSFER_SRC_BIT` or
     `VK_BUFFER_USAGE_TRANSFER_DST_BIT`
  * 
    If `flags` includes `VK_BUFFER_CREATE_PROTECTED_BIT`, then the
    [effective usage flags](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-effective-buffer-usage) must not
    contain bits other than
    * `VK_BUFFER_USAGE_TRANSFER_SRC_BIT`
    * `VK_BUFFER_USAGE_TRANSFER_DST_BIT`
    * `VK_BUFFER_USAGE_UNIFORM_TEXEL_BUFFER_BIT`
    * `VK_BUFFER_USAGE_STORAGE_TEXEL_BUFFER_BIT`
    * `VK_BUFFER_USAGE_UNIFORM_BUFFER_BIT`
    * `VK_BUFFER_USAGE_STORAGE_BUFFER_BIT`
    * `VK_BUFFER_USAGE_SHADER_DEVICE_ADDRESS_BIT`
    * `VK_BUFFER_USAGE_2_VIDEO_DECODE_SRC_BIT_KHR`
    * `VK_BUFFER_USAGE_2_VIDEO_ENCODE_DST_BIT_KHR`
    * `VK_BUFFER_USAGE_2_DESCRIPTOR_HEAP_BIT_EXT`
  * 
    If the
    [`protectedDescriptorHeaps`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-protectedDescriptorHeaps)
    property is not supported and the [effective usage flags](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-effective-buffer-usage) include the
    `VK_BUFFER_USAGE_2_DESCRIPTOR_HEAP_BIT_EXT` flag, `flags` must
    not include the `VK_BUFFER_CREATE_PROTECTED_BIT` flag
  * 
    If the [`sparseDescriptorHeaps`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-sparseDescriptorHeaps)
    property is not supported and the [effective usage flags](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-effective-buffer-usage) include the
    `VK_BUFFER_USAGE_2_DESCRIPTOR_HEAP_BIT_EXT` flag, `flags` must
    not include any of the `VK_BUFFER_CREATE_SPARSE_BINDING_BIT`,
    `VK_BUFFER_CREATE_SPARSE_RESIDENCY_BIT`, or
    `VK_BUFFER_CREATE_SPARSE_ALIASED_BIT` flags
  * 
    If `flags` does not include
    `VK_BUFFER_CREATE_SPARSE_BINDING_BIT`,
    [VkBufferDeviceAddressAlignmentAllocateInfoVALVE](VkBufferDeviceAddressAlignmentAllocateInfoVALVE.md)::`alignment`
    must be 0
  * 
    If
    [VkBufferDeviceAddressAlignmentAllocateInfoVALVE](VkBufferDeviceAddressAlignmentAllocateInfoVALVE.md)::`alignment`
    is not 0, the [effective usage
    flags](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-effective-buffer-usage) must include `VK_BUFFER_USAGE_2_SHADER_DEVICE_ADDRESS_BIT`
  * 
    If
    [VkBufferDeviceAddressAlignmentAllocateInfoVALVE](VkBufferDeviceAddressAlignmentAllocateInfoVALVE.md)::`alignment`
    is not 0,
    [VkBufferOpaqueCaptureAddressCreateInfo](VkBufferOpaqueCaptureAddressCreateInfo.md)::`opaqueCaptureAddress`
    must be 0

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_BUFFER_CREATE_INFO`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of `VkBufferCollectionBufferCreateInfoFUCHSIA`, [VkBufferDeviceAddressAlignmentAllocateInfoVALVE](VkBufferDeviceAddressAlignmentAllocateInfoVALVE.md), [VkBufferDeviceAddressCreateInfoEXT](VkBufferDeviceAddressCreateInfoEXT.md), [VkBufferOpaqueCaptureAddressCreateInfo](VkBufferOpaqueCaptureAddressCreateInfo.md), [VkBufferUsageFlags2CreateInfo](VkBufferUsageFlags2CreateInfo.md), `VkDedicatedAllocationBufferCreateInfoNV`, [VkExternalMemoryBufferCreateInfo](VkExternalMemoryBufferCreateInfo.md), [VkOpaqueCaptureDescriptorDataCreateInfoEXT](VkOpaqueCaptureDescriptorDataCreateInfoEXT.md), or [VkVideoProfileListInfoKHR](VkVideoProfileListInfoKHR.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `flags` is not `0`, `flags` must be a valid combination of [VkBufferCreateFlagBits](VkBufferCreateFlagBits.md) values
*  `sharingMode` must be a valid [VkSharingMode](VkSharingMode.md) value

## See Also

reflink:VK_VERSION_1_0, [VkBufferConstraintsInfoFUCHSIA](VkBufferConstraintsInfoFUCHSIA.md), tlink:VkBufferCreateFlags, tlink:VkBufferUsageFlags, `VkDeviceBufferMemoryRequirements`, `VkDeviceSize`, [VkSharingMode](VkSharingMode.md), [VkStructureType](VkStructureType.md), [vkCreateBuffer](vkCreateBuffer.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkBufferCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBufferConstraintsInfoFUCHSIA](VkBufferConstraintsInfoFUCHSIA.md), [VkBufferCreateFlagBits](VkBufferCreateFlagBits.md), [VkBufferDeviceAddressAlignmentAllocateInfoVALVE](VkBufferDeviceAddressAlignmentAllocateInfoVALVE.md), [VkBufferDeviceAddressCreateInfoEXT](VkBufferDeviceAddressCreateInfoEXT.md), [VkBufferOpaqueCaptureAddressCreateInfo](VkBufferOpaqueCaptureAddressCreateInfo.md), [VkBufferUsageFlagBits](VkBufferUsageFlagBits.md), [VkBufferUsageFlags2CreateInfo](VkBufferUsageFlags2CreateInfo.md), [VkExternalMemoryBufferCreateInfo](VkExternalMemoryBufferCreateInfo.md), [VkOpaqueCaptureDescriptorDataCreateInfoEXT](VkOpaqueCaptureDescriptorDataCreateInfoEXT.md), [VkPhysicalDeviceBufferDeviceAddressFeaturesEXT](VkPhysicalDeviceBufferDeviceAddressFeaturesEXT.md), [VkPhysicalDeviceDescriptorBufferPropertiesEXT](VkPhysicalDeviceDescriptorBufferPropertiesEXT.md), [VkPhysicalDeviceTileMemoryHeapPropertiesQCOM](VkPhysicalDeviceTileMemoryHeapPropertiesQCOM.md), [VkSharingMode](VkSharingMode.md), [VkStructureType](VkStructureType.md), [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md), [VkVideoProfileListInfoKHR](VkVideoProfileListInfoKHR.md), [vkAllocateMemory](vkAllocateMemory.md), [vkCreateBuffer](vkCreateBuffer.md), [vkGetPhysicalDeviceQueueFamilyProperties](vkGetPhysicalDeviceQueueFamilyProperties.md), [vkGetPhysicalDeviceQueueFamilyProperties2](vkGetPhysicalDeviceQueueFamilyProperties2.md).
