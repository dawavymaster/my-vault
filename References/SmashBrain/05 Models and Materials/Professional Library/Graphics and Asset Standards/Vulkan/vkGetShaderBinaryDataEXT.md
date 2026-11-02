---
title: "vkGetShaderBinaryDataEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc"
license: "CC-BY-4.0"
---

# vkGetShaderBinaryDataEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2021 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetShaderBinaryDataEXT - Get the binary shader code from a shader object

## C Specification

Binary shader code can be retrieved from a shader object using the command:

```c
VkResult vkGetShaderBinaryDataEXT(
    VkDevice                                    device,
    VkShaderEXT                                 shader,
    size_t*                                     pDataSize,
    void*                                       pData);
```

## Parameters

  * `device` is the logical device that the shader object was created
    from.
  * `shader` is the shader object to retrieve binary shader code from.
  * `pDataSize` is a pointer to a `size_t` value related to the size
    of the binary shader code, as described below.
  * `pData` is either `NULL` or a pointer to a buffer.

## Description

If `pData` is `NULL`, then the size of the binary shader code of the
shader object, in bytes, is returned in `pDataSize`.
Otherwise, `pDataSize` must point to a variable set by the application
to the size of the buffer, in bytes, pointed to by `pData`, and on
return the variable is overwritten with the amount of data actually written
to `pData`.
If `pDataSize` is less than the size of the binary shader code, nothing
is written to `pData`, and `VK_INCOMPLETE` will be returned instead
of `VK_SUCCESS`.

**NOTE**
The behavior of this command when `pDataSize` is too small differs from
how some other getter-type commands work in Vulkan.
Because shader binary data is only usable in its entirety, it would never be
useful for the implementation to return partial data.
Because of this, nothing is written to `pData` unless `pDataSize` is
large enough to fit the data in its entirety.

This behavior is not consistent with the behavior described in
[Opaque Binary Data Results](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fundamentals-binaryresults), for historical
reasons.

If the amount of data available is larger than the passed `pDataSize`,
the query returns a `VK_INCOMPLETE` success status instead of a
`VK_ERROR_NOT_ENOUGH_SPACE_KHR` error status.

Binary shader code retrieved using `vkGetShaderBinaryDataEXT` can be
passed to a subsequent call to [vkCreateShadersEXT](vkCreateShadersEXT.md) on a compatible
physical device by specifying `VK_SHADER_CODE_TYPE_BINARY_EXT` in the
`codeType` member of [VkShaderCreateInfoEXT](VkShaderCreateInfoEXT.md).

The shader code returned by repeated calls to this function with the same
`VkShaderEXT` is guaranteed to be invariant for the lifetime of the
`VkShaderEXT` object.

### Valid Usage
  * 
    The [`shaderObject`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderObject) feature must be
    enabled
  * 
    If `pData` is not `NULL`, it must be aligned to `16` bytes

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `shader` must be a valid `VkShaderEXT` handle
*  `pDataSize` must be a valid pointer to a `size_t` value
*  If the value referenced by `pDataSize` is not `0`, and `pData` is not `NULL`, `pData` must be a valid pointer to an array of `pDataSize` bytes
*  `shader` must have been created, allocated, or retrieved from `device`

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

reflink:VK_EXT_shader_object, `VkDevice`, `VkShaderEXT`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetShaderBinaryDataEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkResult](VkResult.md), [VkShaderCreateInfoEXT](VkShaderCreateInfoEXT.md), [vkCreateShadersEXT](vkCreateShadersEXT.md).
