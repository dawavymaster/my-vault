---
title: "vkGetPrivateData"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/private_data.adoc"
license: "CC-BY-4.0"
---

# vkGetPrivateData

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/private_data.adoc). Copyright 2020-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkGetPrivateData - Retrieve data associated with a Vulkan object

## C Specification

To retrieve application-defined data from a slot associated with a Vulkan
object, call:

```c
void vkGetPrivateData(
    VkDevice                                    device,
    VkObjectType                                objectType,
    uint64_t                                    objectHandle,
    VkPrivateDataSlot                           privateDataSlot,
    uint64_t*                                   pData);
```

```c
void vkGetPrivateDataEXT(
    VkDevice                                    device,
    VkObjectType                                objectType,
    uint64_t                                    objectHandle,
    VkPrivateDataSlot                           privateDataSlot,
    uint64_t*                                   pData);
```

## Parameters

  * `device` is the device that created the object.
  * `objectType` is a `VkObjectType` specifying the type of object
    data is associated with.
  * `objectHandle` is a handle to the object data is associated with.
  * `privateDataSlot` is a handle to a `VkPrivateDataSlot`
    specifying location of private data pointer storage.
  * `pData` is a pointer to specify where application-defined data is
    returned.
    If `privateDataSlot` was not created with
    `VK_PRIVATE_DATA_SLOT_CREATE_BASE_OBJECT_HANDLE_BIT_NV`, `0` will be
    written in the absence of a previous call to [vkSetPrivateData](vkSetPrivateData.md)
    using the object specified by `objectHandle`.
    If `privateDataSlot` was created with
    `VK_PRIVATE_DATA_SLOT_CREATE_BASE_OBJECT_HANDLE_BIT_NV`, the
    implementation's base handle for the object is written to `pData`.
    The base handle is the value of `objectHandle` as received by the
    implementation after traversal of the dispatch chain.

## Description

**NOTE**
Due to platform details on Android, implementations might not be able to
reliably return `0` from calls to `vkGetPrivateData` for
[VkSwapchainKHR](VkSwapchainKHR.md) objects on which [vkSetPrivateData](vkSetPrivateData.md) has not
previously been called.
This erratum is exclusive to the Android platform and objects of type
[VkSwapchainKHR](VkSwapchainKHR.md).

### Valid Usage
  * 
    `objectHandle` must be `device` or a child of `device`
  * 
    `objectHandle` must be a valid handle to an object of type
    `objectType`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `objectType` must be a valid `VkObjectType` value
*  `privateDataSlot` must be a valid `VkPrivateDataSlot` handle
*  `pData` must be a valid pointer to a `uint64_t` value
*  `privateDataSlot` must have been created, allocated, or retrieved from `device`

## See Also

reflink:VK_EXT_private_data, reflink:VK_VERSION_1_3, `VkDevice`, `VkObjectType`, `VkPrivateDataSlot`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetPrivateData).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkSwapchainKHR](VkSwapchainKHR.md), [vkSetPrivateData](vkSetPrivateData.md).
