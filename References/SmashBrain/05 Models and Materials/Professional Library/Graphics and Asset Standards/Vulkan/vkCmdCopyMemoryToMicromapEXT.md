---
title: "vkCmdCopyMemoryToMicromapEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_opacity_micromap/micromaps.adoc"
license: "CC-BY-4.0"
---

# vkCmdCopyMemoryToMicromapEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_opacity_micromap/micromaps.adoc). Copyright 2020-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdCopyMemoryToMicromapEXT - Copy device memory to a micromap

## C Specification

To copy device memory to a micromap call:

```c
void vkCmdCopyMemoryToMicromapEXT(
    VkCommandBuffer                             commandBuffer,
    const VkCopyMemoryToMicromapInfoEXT*        pInfo);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `pInfo` is a pointer to a [VkCopyMemoryToMicromapInfoEXT](VkCopyMemoryToMicromapInfoEXT.md)
    structure defining the copy operation.

## Description

Accesses to `pInfo`->dst must be [synchronized](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies) with the `VK_PIPELINE_STAGE_2_MICROMAP_BUILD_BIT_EXT`
[pipeline stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages) and an
[access type](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-access-types) of
`VK_ACCESS_2_MICROMAP_WRITE_BIT_EXT`.
Accesses to the buffer indicated by `pInfo`->src must be synchronized
with the `VK_PIPELINE_STAGE_2_MICROMAP_BUILD_BIT_EXT` pipeline stage and
an access type of `VK_ACCESS_TRANSFER_READ_BIT`.

This command can accept micromaps produced by either
[vkCopyMicromapToMemoryEXT](vkCopyMicromapToMemoryEXT.md) or [vkCmdCopyMicromapToMemoryEXT](vkCmdCopyMicromapToMemoryEXT.md).

### Valid Usage
  * 
    `pInfo`->src.deviceAddress must be a valid `VkDeviceAddress`
  * 
    `pInfo`->src.deviceAddress must be aligned to `256` bytes
  * 
    The `buffer` used to create `pInfo`->dst must be bound to
    device memory

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pInfo` must be a valid pointer to a valid [VkCopyMemoryToMicromapInfoEXT](VkCopyMemoryToMicromapInfoEXT.md) structure
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT` operations
*  This command must only be called outside of a render pass instance
*  This command must not be called between suspended render pass instances
*  This command must only be called outside of a video coding scope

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
vkCmdCopyMemoryToMicromapEXT is not affected by conditional rendering

## See Also

reflink:VK_EXT_opacity_micromap, [VkCommandBuffer](VkCommandBuffer.md), [VkCopyMemoryToMicromapInfoEXT](VkCopyMemoryToMicromapInfoEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdCopyMemoryToMicromapEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkCopyMemoryToMicromapInfoEXT](VkCopyMemoryToMicromapInfoEXT.md), [vkCmdCopyMicromapToMemoryEXT](vkCmdCopyMicromapToMemoryEXT.md), [vkCopyMicromapToMemoryEXT](vkCopyMicromapToMemoryEXT.md).
