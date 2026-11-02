---
title: "vkGetShaderInfoAMD"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# vkGetShaderInfoAMD

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetShaderInfoAMD - Get information about a shader in a pipeline

## C Specification

Information about a particular shader that has been compiled as part of a
pipeline object can be extracted by calling:

```c
VkResult vkGetShaderInfoAMD(
    VkDevice                                    device,
    VkPipeline                                  pipeline,
    VkShaderStageFlagBits                       shaderStage,
    VkShaderInfoTypeAMD                         infoType,
    size_t*                                     pInfoSize,
    void*                                       pInfo);
```

## Parameters

  * `device` is the device that created `pipeline`.
  * `pipeline` is the target of the query.
  * `shaderStage` is a [VkShaderStageFlagBits](VkShaderStageFlagBits.md) specifying the
    particular shader within the pipeline about which information is being
    queried.
  * `infoType` describes what kind of information is being queried.
  * `pInfoSize` is a pointer to a value related to the amount of data
    the query returns, as described below.
  * `pInfo` is either `NULL` or a pointer to a buffer.

## Description

If `pInfo` is `NULL`, then the maximum size of the information that can
be retrieved about the shader, in bytes, is returned in `pInfoSize`.
Otherwise, `pInfoSize` must point to a variable set by the application
to the size of the buffer, in bytes, pointed to by `pInfo`, and on
return the variable is overwritten with the amount of data actually written
to `pInfo`.
If `pInfoSize` is less than the maximum size that can be retrieved by
the pipeline cache, then at most `pInfoSize` bytes will be written to
`pInfo`, and `VK_INCOMPLETE` will be returned, instead of
`VK_SUCCESS`, to indicate that not all required of the pipeline cache
was returned.

Not all information is available for every shader and implementations may
not support all kinds of information for any shader.
When a certain type of information is unavailable, the function returns
`VK_ERROR_FEATURE_NOT_PRESENT`.

If information is successfully and fully queried, the function will return
`VK_SUCCESS`.

For `infoType` `VK_SHADER_INFO_TYPE_STATISTICS_AMD`, a
[VkShaderStatisticsInfoAMD](VkShaderStatisticsInfoAMD.md) structure will be written to the buffer
pointed to by `pInfo`.
This structure will be populated with statistics regarding the physical
device resources used by that shader along with other miscellaneous
information and is described in further detail below.

For `infoType` `VK_SHADER_INFO_TYPE_DISASSEMBLY_AMD`, `pInfo` is
a pointer to a null-terminated UTF-8 string containing human-readable
disassembly.
The exact formatting and contents of the disassembly string are
vendor-specific.

The formatting and contents of all other types of information, including
`infoType` `VK_SHADER_INFO_TYPE_BINARY_AMD`, are left to the vendor
and are not further specified by this extension.

**NOTE**
This query does not behave consistently with the behavior described in
[Opaque Binary Data Results](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fundamentals-binaryresults), for historical
reasons.

If the amount of data available is larger than the passed `pInfoSize`,
the query returns up to the size of the passed buffer, and signals overflow
with a `VK_INCOMPLETE` success status instead of returning a
`VK_ERROR_NOT_ENOUGH_SPACE_KHR` error status.

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pipeline` must be a valid `VkPipeline` handle
*  `shaderStage` must be a valid [VkShaderStageFlagBits](VkShaderStageFlagBits.md) value
*  `infoType` must be a valid `VkShaderInfoTypeAMD` value
*  `pInfoSize` must be a valid pointer to a `size_t` value
*  If the value referenced by `pInfoSize` is not `0`, and `pInfo` is not `NULL`, `pInfo` must be a valid pointer to an array of `pInfoSize` bytes
*  `pipeline` must have been created, allocated, or retrieved from `device`

### Return Codes
Success::
* `VK_INCOMPLETE`
* `VK_SUCCESS`
Failure::
* `VK_ERROR_FEATURE_NOT_PRESENT`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_AMD_shader_info, `VkDevice`, `VkPipeline`, `VkShaderInfoTypeAMD`, [VkShaderStageFlagBits](VkShaderStageFlagBits.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetShaderInfoAMD).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkResult](VkResult.md), [VkShaderStageFlagBits](VkShaderStageFlagBits.md), [VkShaderStatisticsInfoAMD](VkShaderStatisticsInfoAMD.md).
