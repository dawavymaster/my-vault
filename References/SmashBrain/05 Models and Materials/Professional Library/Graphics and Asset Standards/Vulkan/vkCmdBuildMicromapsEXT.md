---
title: "vkCmdBuildMicromapsEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_opacity_micromap/micromaps.adoc"
license: "CC-BY-4.0"
---

# vkCmdBuildMicromapsEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_opacity_micromap/micromaps.adoc). Copyright 2020-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdBuildMicromapsEXT - Build a micromap

## C Specification

To build micromaps represented as a `VkMicromapEXT` object call:

```c
void vkCmdBuildMicromapsEXT(
    VkCommandBuffer                             commandBuffer,
    uint32_t                                    infoCount,
    const VkMicromapBuildInfoEXT*               pInfos);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `infoCount` is the number of micromaps to build.
    It specifies the number of the `pInfos` structures that must be
    provided.
  * `pInfos` is a pointer to an array of `infoCount`
    [VkMicromapBuildInfoEXT](VkMicromapBuildInfoEXT.md) structures defining the data used to build
    each micromap.

## Description

The `vkCmdBuildMicromapsEXT` command provides the ability to initiate
multiple micromap builds, however there is no ordering or synchronization
implied between any of the individual micromap builds.

**NOTE**
This means that there cannot be any memory aliasing between any micromap
memories or scratch memories being used by any of the builds.

The input buffers passed to this command will be referenced by the
implementation for the duration of the command's execution on the device.
Micromaps must be fully self-contained.
The application can reuse or free any memory which was used by this
command's execution on the device as an input or as scratch without
affecting the results of a subsequent acceleration structure build using the
micromap or traversal of that acceleration structure, provided proper
synchronization is used as described below.

Accesses to the micromap scratch buffers as identified by the
[VkMicromapBuildInfoEXT](VkMicromapBuildInfoEXT.md)::`scratchData` buffer device addresses
must be [synchronized](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies) with the
`VK_PIPELINE_STAGE_2_MICROMAP_BUILD_BIT_EXT`
[pipeline stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages) and an
[access type](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-access-types) of
(`VK_ACCESS_2_MICROMAP_READ_BIT_EXT` |
`VK_ACCESS_2_MICROMAP_WRITE_BIT_EXT`).
Accesses to [VkMicromapBuildInfoEXT](VkMicromapBuildInfoEXT.md)::`dstMicromap` must be
[synchronized](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies) with the
`VK_PIPELINE_STAGE_2_MICROMAP_BUILD_BIT_EXT`
[pipeline stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages) and an
[access type](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-access-types) of
`VK_ACCESS_2_MICROMAP_WRITE_BIT_EXT`.

Accesses to other input buffers as identified by any used values of
[VkMicromapBuildInfoEXT](VkMicromapBuildInfoEXT.md)::`data` or
[VkMicromapBuildInfoEXT](VkMicromapBuildInfoEXT.md)::`triangleArray` must be
[synchronized](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies) with the
`VK_PIPELINE_STAGE_2_MICROMAP_BUILD_BIT_EXT`
[pipeline stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages) and an
[access type](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-access-types) of
`VK_ACCESS_SHADER_READ_BIT`.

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
    The
    [[VkPhysicalDeviceOpacityMicromapFeaturesEXT](VkPhysicalDeviceOpacityMicromapFeaturesEXT.md)::`micromap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-micromapEXT)
    feature must be enabled
  * 
    For each element of `pInfos`, the `buffer` used to create its
    `dstMicromap` member must be bound to device memory
  * 
    If `pInfos`[i].`mode` is `VK_BUILD_MICROMAP_MODE_BUILD_EXT`,
    all addresses between `pInfos`[i].`scratchData`.deviceAddress
    and `pInfos`[i].`scratchData`.deviceAddress {plus} N - 1 must
    be in the buffer device address range of the same buffer, where N is
    given by the `buildScratchSize` member of the
    [VkMicromapBuildSizesInfoEXT](VkMicromapBuildSizesInfoEXT.md) structure returned from a call to
    [vkGetMicromapBuildSizesEXT](vkGetMicromapBuildSizesEXT.md) with an identical
    [VkMicromapBuildInfoEXT](VkMicromapBuildInfoEXT.md) structure and primitive count
  * 
    The buffers from which the buffer device addresses for all of the
    `data` and `triangleArray` members of all `pInfos`[i] are
    queried must have been created with the
    `VK_BUFFER_USAGE_MICROMAP_BUILD_INPUT_READ_ONLY_BIT_EXT` usage flag
    set
  * 
    For each element of `pInfos`[i] the buffer from which the buffer
    device address `pInfos`[i].`scratchData`.deviceAddress is
    queried must have been created with the
    `VK_BUFFER_USAGE_STORAGE_BUFFER_BIT` usage flag set
  * 
    For each element of `pInfos`, if the value of
    [VkMicromapBuildSizesInfoEXT](VkMicromapBuildSizesInfoEXT.md)::`buildScratchSize`, returned from
    a call to [vkGetMicromapBuildSizesEXT](vkGetMicromapBuildSizesEXT.md) with an identical
    [VkMicromapBuildInfoEXT](VkMicromapBuildInfoEXT.md) structure, is not `0`,
    `scratchData`.deviceAddress must be a valid
    `VkDeviceAddress`
  * 
    For each element of `pInfos`, `data`.deviceAddress must be a
    valid `VkDeviceAddress`
  * 
    For each element of `pInfos`, `triangleArray`.deviceAddress
    must be a valid `VkDeviceAddress`
  * 
    For each element of `pInfos`, its `scratchData`.deviceAddress
    member must be a multiple of
    [VkPhysicalDeviceAccelerationStructurePropertiesKHR](VkPhysicalDeviceAccelerationStructurePropertiesKHR.md)::`minAccelerationStructureScratchOffsetAlignment`
  * 
    For each element of `pInfos`, its `triangleArray`.deviceAddress
    and `data`.deviceAddress members must be a multiple of `256`
  * 
    The range of memory backing the `dstMicromap` member of any element
    of `pInfos` that is accessed by the execution of this command on the
    device must not overlap the memory backing the `dstMicromap` member
    of any other element of `pInfos`, which is accessed by the execution
    of this command on the device
  * 
    The range of memory backing the `dstMicromap` member of any element
    of `pInfos` that is accessed by the execution of this command on the
    device must not overlap the memory backing the `scratchData` member
    of any element of `pInfos` (including the same element), which is
    accessed by the execution of this command on the device
  * 
    The range of memory backing the `scratchData` member of any element
    of `pInfos` that is accessed by the execution of this command on the
    device must not overlap the memory backing the `scratchData` member
    of any other element of `pInfos`, which is accessed by the execution
    of this command on the device

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pInfos` must be a valid pointer to an array of `infoCount` valid [VkMicromapBuildInfoEXT](VkMicromapBuildInfoEXT.md) structures
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT` operations
*  This command must only be called outside of a render pass instance
*  This command must not be called between suspended render pass instances
*  This command must only be called outside of a video coding scope
*  `infoCount` must be greater than `0`

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Outside|Outside|VK_QUEUE_COMPUTE_BIT|Action
```

### Conditional Rendering
vkCmdBuildMicromapsEXT is not affected by conditional rendering

## See Also

reflink:VK_EXT_opacity_micromap, [VkCommandBuffer](VkCommandBuffer.md), [VkMicromapBuildInfoEXT](VkMicromapBuildInfoEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdBuildMicromapsEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkMicromapBuildInfoEXT](VkMicromapBuildInfoEXT.md), [VkMicromapBuildSizesInfoEXT](VkMicromapBuildSizesInfoEXT.md), [VkMicromapCreateInfoEXT](VkMicromapCreateInfoEXT.md), [VkPhysicalDeviceAccelerationStructurePropertiesKHR](VkPhysicalDeviceAccelerationStructurePropertiesKHR.md), [VkPhysicalDeviceOpacityMicromapFeaturesEXT](VkPhysicalDeviceOpacityMicromapFeaturesEXT.md), [vkGetMicromapBuildSizesEXT](vkGetMicromapBuildSizesEXT.md).
