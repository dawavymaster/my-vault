---
title: "vkBuildMicromapsEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_opacity_micromap/micromaps.adoc"
license: "CC-BY-4.0"
---

# vkBuildMicromapsEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_opacity_micromap/micromaps.adoc). Copyright 2020-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkBuildMicromapsEXT - Build a micromap on the host

## C Specification

To build `VkMicromapEXT` on the host, call:

WARNING: This functionality is superseded by vkCmdBuildMicromapsEXT. See Legacy Functionality for more information.

```c
VkResult vkBuildMicromapsEXT(
    VkDevice                                    device,
    VkDeferredOperationKHR                      deferredOperation,
    uint32_t                                    infoCount,
    const VkMicromapBuildInfoEXT*               pInfos);
```

## Parameters

  * `device` is the `VkDevice` for which the micromaps are being
    built.
  * `deferredOperation` is an optional `VkDeferredOperationKHR` to
    [request deferral](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#deferred-host-operations-requesting) for this
    command.
  * `infoCount` is the number of micromaps to build.
    It specifies the number of the `pInfos` that must be provided.
  * `pInfos` is a pointer to an array of `infoCount`
    [VkMicromapBuildInfoEXT](VkMicromapBuildInfoEXT.md) structures defining the geometry used to
    build each micromap.

## Description

This command fulfills the same task as [vkCmdBuildMicromapsEXT](vkCmdBuildMicromapsEXT.md) but is
executed by the host.

The `vkBuildMicromapsEXT` command provides the ability to initiate
multiple micromap builds, however there is no ordering or synchronization
implied between any of the individual micromap builds.

**NOTE**
This means that there cannot be any memory aliasing between any micromap
memories or scratch memories being used by any of the builds.

The input buffers passed to this command will be referenced by the
implementation for the duration of the command.
Micromaps must be fully self-contained.
The application can reuse or free any memory which was used by the command
as an input or as scratch without affecting the results of a subsequent
acceleration structure build using the micromap or traversal of that
acceleration structure.

### Valid Usage

  * 
    For each `pInfos`[i], `dstMicromap` must have been created with
    a value of [VkMicromapCreateInfoEXT](VkMicromapCreateInfoEXT.md)::`size` greater than or
    equal to the memory size required by the build operation, as returned by
    [vkGetMicromapBuildSizesEXT](vkGetMicromapBuildSizesEXT.md) with $`pBuildInfo` =
    `pInfos`[i]$
  * 
    The `mode` member of each element of `pInfos` must be a valid
    `VkBuildMicromapModeEXT` value
  * 
    The `dstMicromap` member of any element of `pInfos` must be a
    valid `VkMicromapEXT` handle
  * 
    For each element of `pInfos` its `type` member must match the
    value of [VkMicromapCreateInfoEXT](VkMicromapCreateInfoEXT.md)::`type` when its
    `dstMicromap` was created

  * 
    For each element of `pInfos`, the `buffer` used to create its
    `dstMicromap` member must be bound to host-visible device memory
  * 
    For each element of `pInfos`, all referenced addresses of
    `pInfos`[i].`data`.hostAddress must be valid host memory
  * 
    For each element of `pInfos`, all referenced addresses of
    `pInfos`[i].`triangleArray`.hostAddress must be valid host
    memory
  * 
    The [[VkPhysicalDeviceOpacityMicromapFeaturesEXT](VkPhysicalDeviceOpacityMicromapFeaturesEXT.md)::`micromapHostCommands`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-micromapHostCommandsEXT)
    feature must be enabled
  * 
    If `pInfos`[i].`mode` is `VK_BUILD_MICROMAP_MODE_BUILD_EXT`,
    and N is not `0`, then all addresses between
    `pInfos`[i].`scratchData`.hostAddress and
    `pInfos`[i].`scratchData`.hostAddress ${plus} N - 1$ must
    be valid host memory, where N is given by the value of
    [VkMicromapBuildSizesInfoEXT](VkMicromapBuildSizesInfoEXT.md)::`buildScratchSize` returned from
    a call to [vkGetMicromapBuildSizesEXT](vkGetMicromapBuildSizesEXT.md) with an identical
    [VkMicromapBuildInfoEXT](VkMicromapBuildInfoEXT.md) structure
  * 
    For each element of `pInfos`, the `buffer` used to create its
    `dstMicromap` member must be bound to memory that was not allocated
    with multiple instances
  * 
    The range of memory backing the `dstMicromap` member of any element
    of `pInfos` that is accessed by this command must not overlap the
    memory backing the `dstMicromap` member of any other element of
    `pInfos`, which is accessed by this command
  * 
    The range of memory backing the `dstMicromap` member of any element
    of `pInfos` that is accessed by this command must not overlap the
    memory backing the `scratchData` member of any element of
    `pInfos` (including the same element), which is accessed by this
    command
  * 
    The range of memory backing the `scratchData` member of any element
    of `pInfos` that is accessed by this command must not overlap the
    memory backing the `scratchData` member of any other element of
    `pInfos`, which is accessed by this command

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  If `deferredOperation` is not dlink:VK_NULL_HANDLE, `deferredOperation` must be a valid `VkDeferredOperationKHR` handle
*  `pInfos` must be a valid pointer to an array of `infoCount` valid [VkMicromapBuildInfoEXT](VkMicromapBuildInfoEXT.md) structures
*  `infoCount` must be greater than `0`
*  If `deferredOperation` is a valid handle, it must have been created, allocated, or retrieved from `device`

### Return Codes
Success::
* `VK_OPERATION_DEFERRED_KHR`
* `VK_OPERATION_NOT_DEFERRED_KHR`
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_EXT_opacity_micromap, `VkDeferredOperationKHR`, `VkDevice`, [VkMicromapBuildInfoEXT](VkMicromapBuildInfoEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkBuildMicromapsEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkMicromapBuildInfoEXT](VkMicromapBuildInfoEXT.md), [VkMicromapBuildSizesInfoEXT](VkMicromapBuildSizesInfoEXT.md), [VkMicromapCreateInfoEXT](VkMicromapCreateInfoEXT.md), [VkPhysicalDeviceOpacityMicromapFeaturesEXT](VkPhysicalDeviceOpacityMicromapFeaturesEXT.md), [VkResult](VkResult.md), [vkCmdBuildMicromapsEXT](vkCmdBuildMicromapsEXT.md), [vkGetMicromapBuildSizesEXT](vkGetMicromapBuildSizesEXT.md).
