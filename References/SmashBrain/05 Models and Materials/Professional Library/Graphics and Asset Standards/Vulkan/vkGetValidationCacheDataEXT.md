---
title: "vkGetValidationCacheDataEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc"
license: "CC-BY-4.0"
---

# vkGetValidationCacheDataEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2021 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetValidationCacheDataEXT - Get the data store from a validation cache

## C Specification

Data can be retrieved from a validation cache object using the command:

```c
VkResult vkGetValidationCacheDataEXT(
    VkDevice                                    device,
    VkValidationCacheEXT                        validationCache,
    size_t*                                     pDataSize,
    void*                                       pData);
```

## Parameters

  * `device` is the logical device that owns the validation cache.
  * `validationCache` is the validation cache to retrieve data from.
  * `pDataSize` is a pointer to a value related to the amount of data in
    the validation cache, as described below.
  * `pData` is either `NULL` or a pointer to a buffer.

## Description

If `pData` is `NULL`, then the maximum size of the data that can be
retrieved from the validation cache, in bytes, is returned in
`pDataSize`.
Otherwise, `pDataSize` must point to a variable set by the application
to the size of the buffer, in bytes, pointed to by `pData`, and on
return the variable is overwritten with the amount of data actually written
to `pData`.
If `pDataSize` is less than the maximum size that can be retrieved by
the validation cache, at most `pDataSize` bytes will be written to
`pData`, and `vkGetValidationCacheDataEXT` will return
`VK_INCOMPLETE` instead of `VK_SUCCESS`, to indicate that not all of
the validation cache was returned.

Any data written to `pData` is valid and can be provided as the
`pInitialData` member of the [VkValidationCacheCreateInfoEXT](VkValidationCacheCreateInfoEXT.md)
structure passed to [vkCreateValidationCacheEXT](vkCreateValidationCacheEXT.md).

Two calls to `vkGetValidationCacheDataEXT` with the same parameters
must retrieve the same data unless a command that modifies the contents of
the cache is called between them.

Applications can store the data retrieved from the validation cache, and
use these data, possibly in a future run of the application, to populate new
validation cache objects.
The results of validation, however, may depend on the vendor ID, device ID,
driver version, and other details of the device.
To enable applications to detect when previously retrieved data is
incompatible with the device, the initial bytes written to `pData` must
be a header consisting of the following members:

### Layout for Validation Cache Header Version `VK_VALIDATION_CACHE_HEADER_VERSION_ONE_EXT`
```text
| Offset | Size | Meaning
| 0 | 4                    | length in bytes of the entire validation cache header
                             written as a stream of bytes, with the least
                             significant byte first
| 4 | 4                    | a `VkValidationCacheHeaderVersionEXT` value
                             written as a stream of bytes, with the least
                             significant byte first
| 8 | `VK_UUID_SIZE`   | a layer commit ID expressed as a UUID, which uniquely
                             identifies the version of the validation layers used
                             to generate these validation results
```

The first four bytes encode the length of the entire validation cache
header, in bytes.
This value includes all fields in the header including the validation cache
version field and the size of the length field.

The next four bytes encode the validation cache version, as described for
`VkValidationCacheHeaderVersionEXT`.
A consumer of the validation cache should use the cache version to
interpret the remainder of the cache header.

If `pDataSize` is less than what is necessary to store this header,
nothing will be written to `pData` and zero will be written to
`pDataSize`.

**NOTE**
This query does not behave consistently with the behavior described in
[Opaque Binary Data Results](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fundamentals-binaryresults), for historical
reasons.

If the amount of data available is larger than the passed `pDataSize`,
the query returns up to the size of the passed buffer, and signals overflow
with a `VK_INCOMPLETE` success status instead of returning a
`VK_ERROR_NOT_ENOUGH_SPACE_KHR` error status.

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `validationCache` must be a valid [VkValidationCacheEXT](VkValidationCacheEXT.md) handle
*  `pDataSize` must be a valid pointer to a `size_t` value
*  If the value referenced by `pDataSize` is not `0`, and `pData` is not `NULL`, `pData` must be a valid pointer to an array of `pDataSize` bytes
*  `validationCache` must have been created, allocated, or retrieved from `device`

### Return Codes
Success::
* `VK_INCOMPLETE`
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_EXT_validation_cache, `VkDevice`, [VkValidationCacheEXT](VkValidationCacheEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetValidationCacheDataEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkResult](VkResult.md), [VkValidationCacheCreateInfoEXT](VkValidationCacheCreateInfoEXT.md), [VkValidationCacheEXT](VkValidationCacheEXT.md), [vkCreateValidationCacheEXT](vkCreateValidationCacheEXT.md).
