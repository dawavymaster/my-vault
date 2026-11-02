---
title: "vkSetPrivateData"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/private_data.adoc"
license: "CC-BY-4.0"
---

# vkSetPrivateData

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/private_data.adoc). Copyright 2020-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkSetPrivateData - Associate data with a Vulkan object

## C Specification

To store application-defined data in a slot associated with a Vulkan object,
call:

```c
VkResult vkSetPrivateData(
    VkDevice                                    device,
    VkObjectType                                objectType,
    uint64_t                                    objectHandle,
    VkPrivateDataSlot                           privateDataSlot,
    uint64_t                                    data);
```

```c
VkResult vkSetPrivateDataEXT(
    VkDevice                                    device,
    VkObjectType                                objectType,
    uint64_t                                    objectHandle,
    VkPrivateDataSlot                           privateDataSlot,
    uint64_t                                    data);
```

## Parameters

  * `device` is the device that created the object.
  * `objectType` is a `VkObjectType` specifying the type of object
    to associate data with.
  * `objectHandle` is a handle to the object to associate data with.
  * `privateDataSlot` is a handle to a `VkPrivateDataSlot`
    specifying location of private data storage.
  * `data` is application-defined data to associate the object with.
    This data will be stored at `privateDataSlot`.

## Description

### Valid Usage
  * 
    `objectHandle` must be `device` or a child of `device`
  * 
    `objectHandle` must be a valid handle to an object of type
    `objectType`
  * 
    `privateDataSlot` must not have been created with
    `VK_PRIVATE_DATA_SLOT_CREATE_BASE_OBJECT_HANDLE_BIT_NV`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `objectType` must be a valid `VkObjectType` value
*  `privateDataSlot` must be a valid `VkPrivateDataSlot` handle
*  `privateDataSlot` must have been created, allocated, or retrieved from `device`

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_EXT_private_data, reflink:VK_VERSION_1_3, `VkDevice`, `VkObjectType`, `VkPrivateDataSlot`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkSetPrivateData).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkResult](VkResult.md).
