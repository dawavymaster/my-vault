---
title: "VkMemoryAllocateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# VkMemoryAllocateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkMemoryAllocateInfo - Structure containing parameters of a memory allocation

## C Specification

The `VkMemoryAllocateInfo` structure is defined as:

```c
typedef struct VkMemoryAllocateInfo {
    VkStructureType    sType;
    const void*        pNext;
    VkDeviceSize       allocationSize;
    uint32_t           memoryTypeIndex;
} VkMemoryAllocateInfo;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `allocationSize` is the size of the allocation in bytes.
  * `memoryTypeIndex` is an index identifying a memory type from the
    `memoryTypes` array of the [VkPhysicalDeviceMemoryProperties](VkPhysicalDeviceMemoryProperties.md)
    structure.

## Description

The internal data of an allocated device memory object must include a
reference to implementation-specific resources, referred to as the memory
object's _payload_.
Applications can also import and export that internal data to and from
device memory objects to share data between Vulkan instances and other
compatible APIs.
A `VkMemoryAllocateInfo` structure defines a memory import operation if
its `pNext` chain includes one of the following structures:

  * [VkImportMemoryWin32HandleInfoKHR](VkImportMemoryWin32HandleInfoKHR.md) with a non-zero `handleType`
    value
  * [VkImportMemoryFdInfoKHR](VkImportMemoryFdInfoKHR.md) with a non-zero `handleType` value
  * [VkImportMemoryHostPointerInfoEXT](VkImportMemoryHostPointerInfoEXT.md) with a non-zero `handleType`
    value
  * [VkImportAndroidHardwareBufferInfoANDROID](VkImportAndroidHardwareBufferInfoANDROID.md) with a non-`NULL`
    `buffer` value
  * `VkImportMemoryZirconHandleInfoFUCHSIA` with a non-zero
    `handleType` value
  * `VkImportMemoryBufferCollectionFUCHSIA`
  * [VkImportScreenBufferInfoQNX](VkImportScreenBufferInfoQNX.md) with a non-`NULL` `buffer` value
  * [VkImportMemoryMetalHandleInfoEXT](VkImportMemoryMetalHandleInfoEXT.md) with a non-zero `handleType`
    value

If the parameters define an import operation and the external handle type is
`VK_EXTERNAL_MEMORY_HANDLE_TYPE_D3D11_TEXTURE_BIT`,
`VK_EXTERNAL_MEMORY_HANDLE_TYPE_D3D11_TEXTURE_KMT_BIT`, or
`VK_EXTERNAL_MEMORY_HANDLE_TYPE_D3D12_RESOURCE_BIT`,
`allocationSize` is ignored.
The implementation must query the size of these allocations from the OS.

If the parameters define an import operation and the external handle type is
`VK_EXTERNAL_MEMORY_HANDLE_TYPE_MTLTEXTURE_BIT_EXT`,
`allocationSize` is ignored.
The implementation must query the size of these allocations from the OS.

Whether device memory objects constructed via a memory import operation hold
a reference to their payload depends on the properties of the handle type
used to perform the import, as defined below for each valid handle type.
Importing memory must not modify the content of the memory.
Implementations must ensure that importing memory does not enable the
importing Vulkan instance to access any memory or resources in other Vulkan
instances other than that corresponding to the memory object imported.
Implementations must also ensure accessing imported memory which has not
been initialized does not allow the importing Vulkan instance to obtain data
from the exporting Vulkan instance or vice-versa.

**NOTE**
How exported and imported memory is isolated is left to the implementation,
but applications should be aware that such isolation may prevent
implementations from placing multiple exportable memory objects in the same
physical or virtual page.
Hence, applications should avoid creating many small external memory
objects whenever possible.

Importing memory must not increase overall heap usage within a system.
However, it must affect the following per-process values:

  * [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxMemoryAllocationCount`
  * [VkPhysicalDeviceMemoryBudgetPropertiesEXT](VkPhysicalDeviceMemoryBudgetPropertiesEXT.md)::`heapUsage`

When performing a memory import operation, it is the responsibility of the
application to ensure the external handles and their associated payloads
meet all valid usage requirements.
However, implementations must perform sufficient validation of external
handles and payloads to ensure that the operation results in a valid memory
object which will not cause program termination, device loss, queue stalls,
or corruption of other resources when used as allowed according to its
allocation parameters.
If the external handle provided does not meet these requirements, the
implementation must fail the memory import operation with the error code
`VK_ERROR_INVALID_EXTERNAL_HANDLE`.
If the parameters define an export operation and the external handle type is
`VK_EXTERNAL_MEMORY_HANDLE_TYPE_ANDROID_HARDWARE_BUFFER_BIT_ANDROID`,
implementations should not strictly follow `memoryTypeIndex`.
Instead, they should modify the allocation internally to use the required
memory type for the application's given usage.
This is because for an export operation, there is currently no way for the
application to know the memory type index before allocating.

### Valid Usage
  * 
    If the parameters do not define an [import or
    export operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-import-operation),
    `allocationSize` must be greater than `0`
  * 
    The parameters must not define more than one
    [import operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-import-operation)
  * 
    If the parameters define an export operation
    and the handle type is not
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_ANDROID_HARDWARE_BUFFER_BIT_ANDROID`
    , `allocationSize` must be greater than `0`
  * 
    If the parameters define an import operation from a
    `VkBufferCollectionFUCHSIA`, and
    [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md)::`buffer` is present and
    non-`NULL`,
    `VkImportMemoryBufferCollectionFUCHSIA`::`collection` and
    `VkImportMemoryBufferCollectionFUCHSIA`::`index` must match
    `VkBufferCollectionBufferCreateInfoFUCHSIA`::`collection` and
    `VkBufferCollectionBufferCreateInfoFUCHSIA`::`index`,
    respectively, of the `VkBufferCollectionBufferCreateInfoFUCHSIA`
    structure used to create the
    [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md)::`buffer`
  * 
    If the parameters define an import operation from a
    `VkBufferCollectionFUCHSIA`, and
    [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md)::`image` is present and
    non-`NULL`,
    `VkImportMemoryBufferCollectionFUCHSIA`::`collection` and
    `VkImportMemoryBufferCollectionFUCHSIA`::`index` must match
    `VkBufferCollectionImageCreateInfoFUCHSIA`::`collection` and
    `VkBufferCollectionImageCreateInfoFUCHSIA`::`index`,
    respectively, of the `VkBufferCollectionImageCreateInfoFUCHSIA`
    structure used to create the
    [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md)::`image`
  * 
    If the parameters define an import operation from a
    `VkBufferCollectionFUCHSIA`, `allocationSize` must match
    `VkMemoryRequirements`::`size` value retrieved by
    [vkGetImageMemoryRequirements](vkGetImageMemoryRequirements.md) or
    `vkGetBufferMemoryRequirements` for image-based or buffer-based
    collections respectively
  * 
    If the parameters define an import operation from a
    `VkBufferCollectionFUCHSIA`, the `pNext` chain must include a
    [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md) structure with either its
    `image` or `buffer` field set to a value other than
    dlink:VK_NULL_HANDLE
  * 
    If the parameters define an import operation from a
    `VkBufferCollectionFUCHSIA` and
    [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md)::`image` is not
    dlink:VK_NULL_HANDLE, the `image` must be created with a
    `VkBufferCollectionImageCreateInfoFUCHSIA` structure chained to its
    [VkImageCreateInfo](VkImageCreateInfo.md)::`pNext` pointer
  * 
    If the parameters define an import operation from a
    `VkBufferCollectionFUCHSIA` and
    [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md)::`buffer` is not
    dlink:VK_NULL_HANDLE, the `buffer` must be created with a
    `VkBufferCollectionBufferCreateInfoFUCHSIA` structure chained to its
    [VkBufferCreateInfo](VkBufferCreateInfo.md)::`pNext` pointer
  * 
    If the parameters define an import operation from a
    `VkBufferCollectionFUCHSIA`, `memoryTypeIndex` must be from
    [VkBufferCollectionPropertiesFUCHSIA](VkBufferCollectionPropertiesFUCHSIA.md) as retrieved by
    [vkGetBufferCollectionPropertiesFUCHSIA](vkGetBufferCollectionPropertiesFUCHSIA.md)
  * 
    If the `pNext` chain includes a [VkExportMemoryAllocateInfo](VkExportMemoryAllocateInfo.md)
    structure, and any of the handle types specified in
    [VkExportMemoryAllocateInfo](VkExportMemoryAllocateInfo.md)::`handleTypes` require a dedicated
    allocation, as reported by
    [vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md) in
    `VkExternalImageFormatProperties`::`externalMemoryProperties`.externalMemoryFeatures,
    or by `vkGetPhysicalDeviceExternalBufferProperties` in
    `VkExternalBufferProperties`::`externalMemoryProperties`.externalMemoryFeatures,
    the `pNext` chain must include a
    [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md) or
    [VkDedicatedAllocationMemoryAllocateInfoNV](VkDedicatedAllocationMemoryAllocateInfoNV.md) structure with either
    its `image` or `buffer` member set to a value other than
    dlink:VK_NULL_HANDLE
  * 
    If the `pNext` chain includes a [VkExportMemoryAllocateInfo](VkExportMemoryAllocateInfo.md)
    structure, and any of the handle types specified in
    [VkExportMemoryAllocateInfo](VkExportMemoryAllocateInfo.md)::`handleTypes` require a dedicated
    allocation, as reported by
    `vkGetPhysicalDeviceExternalTensorPropertiesARM` in
    `VkExternalTensorPropertiesARM`::`externalMemoryProperties`.externalMemoryFeatures,
    the `pNext` chain must include a
    [VkMemoryDedicatedAllocateInfoTensorARM](VkMemoryDedicatedAllocateInfoTensorARM.md) structure with its
    `tensor` member set to a value other than dlink:VK_NULL_HANDLE
  * 
    If the `pNext` chain includes a [VkExportMemoryAllocateInfo](VkExportMemoryAllocateInfo.md)
    structure, it must not include a `VkExportMemoryAllocateInfoNV` or
    [VkExportMemoryWin32HandleInfoNV](VkExportMemoryWin32HandleInfoNV.md) structure
  * 
    If the `pNext` chain includes a
    [VkImportMemoryWin32HandleInfoKHR](VkImportMemoryWin32HandleInfoKHR.md) structure, it must not include a
    [VkImportMemoryWin32HandleInfoNV](VkImportMemoryWin32HandleInfoNV.md) structure
  * 
    If the parameters define an import operation, the external handle
    specified was created by the Vulkan API, and the external handle type is
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_OPAQUE_FD_BIT`, then the values of
    `allocationSize` and `memoryTypeIndex` must match those
    specified when the payload being imported was created
  * 
    If the parameters define an import operation and the external handle
    specified was created by the Vulkan API, the device mask specified by
    [VkMemoryAllocateFlagsInfo](VkMemoryAllocateFlagsInfo.md) must match the mask specified when the
    payload being imported was allocated
  * 
    If the parameters define an import operation and the external handle
    specified was created by the Vulkan API, the list of physical devices
    that comprise the logical device passed to [vkAllocateMemory](vkAllocateMemory.md) must
    match the list of physical devices that comprise the logical device on
    which the payload was originally allocated
  * 
    If the parameters define an import operation and the external handle is
    an NT handle or a global share handle created outside of the Vulkan API,
    the value of `memoryTypeIndex` must be one of those returned by
    [vkGetMemoryWin32HandlePropertiesKHR](vkGetMemoryWin32HandlePropertiesKHR.md)
  * 
    If the parameters define an import operation, the external handle was
    created by the Vulkan API, and the external handle type is
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_OPAQUE_WIN32_BIT` or
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_OPAQUE_WIN32_KMT_BIT`, then the
    values of `allocationSize` and `memoryTypeIndex` must match
    those specified when the payload being imported was created
  * 
    If the parameters define an import operation and the external handle
    type is `VK_EXTERNAL_MEMORY_HANDLE_TYPE_D3D12_HEAP_BIT`,
    `allocationSize` must match the size specified when creating the
    Direct3D 12 heap from which the payload was extracted
  * 
    If the parameters define an import operation and the external handle is
    a POSIX file descriptor created outside of the Vulkan API, the value of
    `memoryTypeIndex` must be one of those returned by
    [vkGetMemoryFdPropertiesKHR](vkGetMemoryFdPropertiesKHR.md)
  * 
    If the parameters define an import operation and the external handle
    type is `VK_EXTERNAL_MEMORY_HANDLE_TYPE_DMA_BUF_BIT_EXT`, the number
    of instances allocated must be `1`
  * 
    If the [`protectedMemory`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-protectedMemory) feature is
    not enabled, the `VkMemoryAllocateInfo`::`memoryTypeIndex` must
    not indicate a memory type that reports
    `VK_MEMORY_PROPERTY_PROTECTED_BIT`
  * 
    If the parameters define an import operation and the external handle is
    a host pointer, the value of `memoryTypeIndex` must be one of those
    returned by `vkGetMemoryHostPointerPropertiesEXT`
  * 
    If the parameters define an import operation and the external handle is
    a host pointer, `allocationSize` must be an integer multiple of
    [VkPhysicalDeviceExternalMemoryHostPropertiesEXT](VkPhysicalDeviceExternalMemoryHostPropertiesEXT.md)::`minImportedHostPointerAlignment`
  * 
    If the parameters define an import operation and the external handle is
    a host pointer, the `pNext` chain must not include a
    [VkDedicatedAllocationMemoryAllocateInfoNV](VkDedicatedAllocationMemoryAllocateInfoNV.md) structure with either
    its `image` or `buffer` field set to a value other than
    dlink:VK_NULL_HANDLE
  * 
    If the parameters define an import operation and the external handle is
    a host pointer, the `pNext` chain must not include a
    [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md) structure with either its
    `image` or `buffer` field set to a value other than
    dlink:VK_NULL_HANDLE
  * 
    If the parameters define an import operation and the external handle
    type is
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_ANDROID_HARDWARE_BUFFER_BIT_ANDROID`,
    `allocationSize` must be the size returned by
    `vkGetAndroidHardwareBufferPropertiesANDROID` for the Android
    hardware buffer
  * 
    If the parameters define an import operation and the external handle
    type is
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_ANDROID_HARDWARE_BUFFER_BIT_ANDROID`,
    and the `pNext` chain does not include a
    [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md) structure or
    [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md)::`image` is
    dlink:VK_NULL_HANDLE, the Android hardware buffer must have a
    `AHardwareBuffer_Desc`::`format` of
    `AHARDWAREBUFFER_FORMAT_BLOB` and a
    `AHardwareBuffer_Desc`::`usage` that includes
    `AHARDWAREBUFFER_USAGE_GPU_DATA_BUFFER`
  * 
    If the parameters define an import operation and the external handle
    type is
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_ANDROID_HARDWARE_BUFFER_BIT_ANDROID`,
    `memoryTypeIndex` must be one of those returned by
    `vkGetAndroidHardwareBufferPropertiesANDROID` for the Android
    hardware buffer
  * 
    If the parameters do not define an import operation, and the `pNext`
    chain includes a [VkExportMemoryAllocateInfo](VkExportMemoryAllocateInfo.md) structure with
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_ANDROID_HARDWARE_BUFFER_BIT_ANDROID`
    included in its `handleTypes` member, and the `pNext` chain
    includes a [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md) structure with
    `image` not equal to dlink:VK_NULL_HANDLE, then `allocationSize`
    must be `0`
  * 
    If the parameters define an export operation, the handle type is
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_ANDROID_HARDWARE_BUFFER_BIT_ANDROID`,
    and the `pNext` does not include a
    [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md) structure, `allocationSize`
    must be greater than `0`
  * 
    If the parameters define an export operation, the handle type is
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_ANDROID_HARDWARE_BUFFER_BIT_ANDROID`,
    and the `pNext` chain includes a [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md)
    structure with `buffer` set to a valid `VkBuffer` object,
    `allocationSize` must be greater than `0`
  * 
    If the parameters define an import operation, the external handle is an
    Android hardware buffer, and the `pNext` chain includes a
    [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md) with `image` that is not
    dlink:VK_NULL_HANDLE, the Android hardware buffer's
    `AHardwareBuffer`::`usage` must include at least one of
    `AHARDWAREBUFFER_USAGE_GPU_FRAMEBUFFER`,
    `AHARDWAREBUFFER_USAGE_GPU_SAMPLED_IMAGE` or
    `AHARDWAREBUFFER_USAGE_GPU_DATA_BUFFER`
  * 
    If the parameters define an import operation, the external handle is an
    Android hardware buffer, and the `pNext` chain includes a
    [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md) with `image` that is not
    dlink:VK_NULL_HANDLE, the format of `image` must be
    `VK_FORMAT_UNDEFINED` or the format returned by
    `vkGetAndroidHardwareBufferPropertiesANDROID` in
    [VkAndroidHardwareBufferFormatPropertiesANDROID](VkAndroidHardwareBufferFormatPropertiesANDROID.md)::`format` for
    the Android hardware buffer
  * 
    If the parameters define an import operation, the external handle is an
    Android hardware buffer, and the `pNext` chain includes a
    [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md) structure with `image` that is
    not dlink:VK_NULL_HANDLE, the width, height, and array layer dimensions
    of `image` and the Android hardware buffer's
    `AHardwareBuffer_Desc` must be identical
  * 
    If the parameters define an import operation, the external handle is an
    Android hardware buffer, and the `pNext` chain includes a
    [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md) structure with `image` that is
    not dlink:VK_NULL_HANDLE, and the Android hardware buffer's
    `AHardwareBuffer`::`usage` includes
    `AHARDWAREBUFFER_USAGE_GPU_MIPMAP_COMPLETE`, the `image` must
    have a complete mipmap chain
  * 
    If the parameters define an import operation, the external handle is an
    Android hardware buffer, and the `pNext` chain includes a
    [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md) structure with `image` that is
    not dlink:VK_NULL_HANDLE, and the Android hardware buffer's
    `AHardwareBuffer`::`usage` does not include
    `AHARDWAREBUFFER_USAGE_GPU_MIPMAP_COMPLETE`, the `image` must
    have exactly one mipmap level
  * 
    If the parameters define an import operation, the external handle is an
    Android hardware buffer, and the `pNext` chain includes a
    [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md) structure with `image` that is
    not dlink:VK_NULL_HANDLE, each bit set in the usage of `image` must
    be listed in
    [AHardwareBuffer Usage
    Equivalence](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-external-android-hardware-buffer-usage), and if there is a corresponding
    `AHARDWAREBUFFER_USAGE` bit listed that bit must be included in the
    Android hardware buffer's `AHardwareBuffer_Desc`::`usage`
  * 
    If the parameters define an import operation and the external handle
    type is `VK_EXTERNAL_MEMORY_HANDLE_TYPE_SCREEN_BUFFER_BIT_QNX`,
    [VkPhysicalDeviceExternalMemoryScreenBufferFeaturesQNX](VkPhysicalDeviceExternalMemoryScreenBufferFeaturesQNX.md)::`screenBufferImport`
    must be enabled
  * 
    If the parameters define an import operation and the external handle
    type is `VK_EXTERNAL_MEMORY_HANDLE_TYPE_SCREEN_BUFFER_BIT_QNX`,
    `allocationSize` must be the size returned by
    `vkGetScreenBufferPropertiesQNX` for the QNX Screen buffer
  * 
    If the parameters define an import operation and the external handle
    type is `VK_EXTERNAL_MEMORY_HANDLE_TYPE_SCREEN_BUFFER_BIT_QNX`,
    `memoryTypeIndex` must be one of those returned by
    `vkGetScreenBufferPropertiesQNX` for the QNX Screen buffer
  * 
    If the parameters define an import operation, the external handle is a
    QNX Screen buffer, and the `pNext` chain includes a
    [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md) with `image` that is not
    dlink:VK_NULL_HANDLE, the QNX Screen's buffer must be a
    [valid QNX Screen buffer](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-external-screen-buffer-validity)
  * 
    If the parameters define an import operation, the external handle is a
    QNX Screen buffer, and the `pNext` chain includes a
    [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md) with `image` that is not
    dlink:VK_NULL_HANDLE, the format of `image` must be
    `VK_FORMAT_UNDEFINED` or the format returned by
    `vkGetScreenBufferPropertiesQNX` in
    [VkScreenBufferFormatPropertiesQNX](VkScreenBufferFormatPropertiesQNX.md)::`format` for the QNX Screen
    buffer
  * 
    If the parameters define an import operation, the external handle is a
    QNX Screen buffer, and the `pNext` chain includes a
    [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md) structure with `image` that is
    not dlink:VK_NULL_HANDLE, the width, height, and array layer dimensions
    of `image` and the QNX Screen buffer's `_screen_buffer` must be
    identical
  * 
    If the parameters define an import operation and the external handle is
    a `VK_EXTERNAL_MEMORY_HANDLE_TYPE_MTLTEXTURE_BIT_EXT`, then
    `pNext` must include a [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md) with
    `image` that is not dlink:VK_NULL_HANDLE
  * 
    If the parameters define an import operation, the external handle is a
    Metal MTLTexture, and the `pNext` chain includes a
    [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md) structure with `image` that is
    not dlink:VK_NULL_HANDLE, the width, height, array layer dimensions, and
    mipmap levels of `image` and the Metal MTLTexture must be identical
  * 
    If the parameters define an import operation, the external handle is a
    Metal MTLTexture, and the `pNext` chain includes a
    [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md) structure with `image` that is
    not dlink:VK_NULL_HANDLE, `allocationSize` must be `0`
  * 
    If
    [VkMemoryOpaqueCaptureAddressAllocateInfo](VkMemoryOpaqueCaptureAddressAllocateInfo.md)::`opaqueCaptureAddress`
    is not zero, [VkMemoryAllocateFlagsInfo](VkMemoryAllocateFlagsInfo.md)::`flags` must include
    `VK_MEMORY_ALLOCATE_DEVICE_ADDRESS_CAPTURE_REPLAY_BIT`
  * 
    If [VkMemoryAllocateFlagsInfo](VkMemoryAllocateFlagsInfo.md)::`flags` includes
    `VK_MEMORY_ALLOCATE_DEVICE_ADDRESS_CAPTURE_REPLAY_BIT`, the
    [`bufferDeviceAddressCaptureReplay`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-bufferDeviceAddressCaptureReplay) feature must be enabled
  * 
    If [VkMemoryAllocateFlagsInfo](VkMemoryAllocateFlagsInfo.md)::`flags` includes
    `VK_MEMORY_ALLOCATE_DEVICE_ADDRESS_BIT`, the
    [`bufferDeviceAddress`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-bufferDeviceAddress) feature
    must be enabled
  * 
    If the `pNext` chain includes a
    [VkImportMemoryHostPointerInfoEXT](VkImportMemoryHostPointerInfoEXT.md) structure,
    [VkMemoryOpaqueCaptureAddressAllocateInfo](VkMemoryOpaqueCaptureAddressAllocateInfo.md)::`opaqueCaptureAddress`
    must be zero
  * 
    If the parameters define an import operation,
    [VkMemoryOpaqueCaptureAddressAllocateInfo](VkMemoryOpaqueCaptureAddressAllocateInfo.md)::`opaqueCaptureAddress`
    must be zero
  * 
    If the parameters define an import operation and the external handle
    type is `VK_EXTERNAL_MEMORY_HANDLE_TYPE_ZIRCON_VMO_BIT_FUCHSIA`, the
    value of `memoryTypeIndex` must be an index identifying a memory
    type from the `memoryTypeBits` field of the
    `VkMemoryZirconHandlePropertiesFUCHSIA` structure populated by a
    call to `vkGetMemoryZirconHandlePropertiesFUCHSIA`
  * 
    If the parameters define an import operation and the external handle
    type is `VK_EXTERNAL_MEMORY_HANDLE_TYPE_ZIRCON_VMO_BIT_FUCHSIA`, the
    value of `allocationSize` must be greater than `0`
  * 
    If the parameters define an import operation and the external handle
    type is `VK_EXTERNAL_MEMORY_HANDLE_TYPE_ZIRCON_VMO_BIT_FUCHSIA`, the
    value of `allocationSize` must be less than or equal to the size of
    the VMO as determined by `zx_vmo_get_size`(`handle`) where
    `handle` is the VMO handle to the imported external memory
  * 
    If the `pNext` chain includes a
    [VkExportMetalObjectCreateInfoEXT](VkExportMetalObjectCreateInfoEXT.md) structure, its
    `exportObjectType` member must be
    `VK_EXPORT_METAL_OBJECT_TYPE_METAL_BUFFER_BIT_EXT`
  * 
    If [VkMemoryAllocateFlagsInfo](VkMemoryAllocateFlagsInfo.md)::`flags` does not include
    `VK_MEMORY_ALLOCATE_DEVICE_ADDRESS_BIT`,
    [VkBufferDeviceAddressAlignmentAllocateInfoVALVE](VkBufferDeviceAddressAlignmentAllocateInfoVALVE.md)::`alignment`
    must be 0
  * 
    If
    [VkBufferDeviceAddressAlignmentAllocateInfoVALVE](VkBufferDeviceAddressAlignmentAllocateInfoVALVE.md)::`alignment`
    is not 0,
    [VkMemoryOpaqueCaptureAddressAllocateInfo](VkMemoryOpaqueCaptureAddressAllocateInfo.md)::`opaqueCaptureAddress`
    must be 0

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_MEMORY_ALLOCATE_INFO`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkBufferDeviceAddressAlignmentAllocateInfoVALVE](VkBufferDeviceAddressAlignmentAllocateInfoVALVE.md), [VkDedicatedAllocationMemoryAllocateInfoNV](VkDedicatedAllocationMemoryAllocateInfoNV.md), [VkExportMemoryAllocateInfo](VkExportMemoryAllocateInfo.md), `VkExportMemoryAllocateInfoNV`, [VkExportMemoryWin32HandleInfoKHR](VkExportMemoryWin32HandleInfoKHR.md), [VkExportMemoryWin32HandleInfoNV](VkExportMemoryWin32HandleInfoNV.md), [VkExportMetalObjectCreateInfoEXT](VkExportMetalObjectCreateInfoEXT.md), [VkImportAndroidHardwareBufferInfoANDROID](VkImportAndroidHardwareBufferInfoANDROID.md), `VkImportMemoryBufferCollectionFUCHSIA`, [VkImportMemoryFdInfoKHR](VkImportMemoryFdInfoKHR.md), [VkImportMemoryHostPointerInfoEXT](VkImportMemoryHostPointerInfoEXT.md), [VkImportMemoryMetalHandleInfoEXT](VkImportMemoryMetalHandleInfoEXT.md), [VkImportMemoryWin32HandleInfoKHR](VkImportMemoryWin32HandleInfoKHR.md), [VkImportMemoryWin32HandleInfoNV](VkImportMemoryWin32HandleInfoNV.md), `VkImportMemoryZirconHandleInfoFUCHSIA`, [VkImportMetalBufferInfoEXT](VkImportMetalBufferInfoEXT.md), [VkImportNativeBufferInfoOHOS](VkImportNativeBufferInfoOHOS.md), [VkImportScreenBufferInfoQNX](VkImportScreenBufferInfoQNX.md), [VkMemoryAllocateFlagsInfo](VkMemoryAllocateFlagsInfo.md), [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md), [VkMemoryDedicatedAllocateInfoTensorARM](VkMemoryDedicatedAllocateInfoTensorARM.md), [VkMemoryOpaqueCaptureAddressAllocateInfo](VkMemoryOpaqueCaptureAddressAllocateInfo.md), or [VkMemoryPriorityAllocateInfoEXT](VkMemoryPriorityAllocateInfoEXT.md)
*  The `sType` value of each structure in the `pNext` chain must be unique, with the exception of structures of type [VkExportMetalObjectCreateInfoEXT](VkExportMetalObjectCreateInfoEXT.md)

## See Also

reflink:VK_VERSION_1_0, `VkDeviceSize`, [VkStructureType](VkStructureType.md), [vkAllocateMemory](vkAllocateMemory.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkMemoryAllocateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAndroidHardwareBufferFormatPropertiesANDROID](VkAndroidHardwareBufferFormatPropertiesANDROID.md), [VkBufferCollectionPropertiesFUCHSIA](VkBufferCollectionPropertiesFUCHSIA.md), [VkBufferCreateInfo](VkBufferCreateInfo.md), [VkBufferDeviceAddressAlignmentAllocateInfoVALVE](VkBufferDeviceAddressAlignmentAllocateInfoVALVE.md), [VkDedicatedAllocationMemoryAllocateInfoNV](VkDedicatedAllocationMemoryAllocateInfoNV.md), [VkExportMemoryAllocateInfo](VkExportMemoryAllocateInfo.md), [VkExportMemoryWin32HandleInfoKHR](VkExportMemoryWin32HandleInfoKHR.md), [VkExportMemoryWin32HandleInfoNV](VkExportMemoryWin32HandleInfoNV.md), [VkExportMetalObjectCreateInfoEXT](VkExportMetalObjectCreateInfoEXT.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkImportAndroidHardwareBufferInfoANDROID](VkImportAndroidHardwareBufferInfoANDROID.md), [VkImportMemoryFdInfoKHR](VkImportMemoryFdInfoKHR.md), [VkImportMemoryHostPointerInfoEXT](VkImportMemoryHostPointerInfoEXT.md), [VkImportMemoryMetalHandleInfoEXT](VkImportMemoryMetalHandleInfoEXT.md), [VkImportMemoryWin32HandleInfoKHR](VkImportMemoryWin32HandleInfoKHR.md), [VkImportMemoryWin32HandleInfoNV](VkImportMemoryWin32HandleInfoNV.md), [VkImportMetalBufferInfoEXT](VkImportMetalBufferInfoEXT.md), [VkImportNativeBufferInfoOHOS](VkImportNativeBufferInfoOHOS.md), [VkImportScreenBufferInfoQNX](VkImportScreenBufferInfoQNX.md), [VkMemoryAllocateFlagsInfo](VkMemoryAllocateFlagsInfo.md), [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md), [VkMemoryDedicatedAllocateInfoTensorARM](VkMemoryDedicatedAllocateInfoTensorARM.md), [VkMemoryOpaqueCaptureAddressAllocateInfo](VkMemoryOpaqueCaptureAddressAllocateInfo.md), [VkMemoryPriorityAllocateInfoEXT](VkMemoryPriorityAllocateInfoEXT.md), [VkPhysicalDeviceExternalMemoryHostPropertiesEXT](VkPhysicalDeviceExternalMemoryHostPropertiesEXT.md), [VkPhysicalDeviceExternalMemoryScreenBufferFeaturesQNX](VkPhysicalDeviceExternalMemoryScreenBufferFeaturesQNX.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkPhysicalDeviceMemoryBudgetPropertiesEXT](VkPhysicalDeviceMemoryBudgetPropertiesEXT.md), [VkPhysicalDeviceMemoryProperties](VkPhysicalDeviceMemoryProperties.md), [VkScreenBufferFormatPropertiesQNX](VkScreenBufferFormatPropertiesQNX.md).
