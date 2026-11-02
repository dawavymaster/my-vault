---
title: "vkCmdWriteMicromapsPropertiesEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_opacity_micromap/micromaps.adoc"
license: "CC-BY-4.0"
---

# vkCmdWriteMicromapsPropertiesEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_opacity_micromap/micromaps.adoc). Copyright 2020-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdWriteMicromapsPropertiesEXT - Write micromap result parameters to query results.

## C Specification

To query `VkMicromapEXT` size parameters call:

```c
void vkCmdWriteMicromapsPropertiesEXT(
    VkCommandBuffer                             commandBuffer,
    uint32_t                                    micromapCount,
    const VkMicromapEXT*                        pMicromaps,
    VkQueryType                                 queryType,
    VkQueryPool                                 queryPool,
    uint32_t                                    firstQuery);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `micromapCount` is the count of micromaps for which to query the
    property.
  * `pMicromaps` is a pointer to an array of existing previously built
    micromaps.
  * `queryType` is a [VkQueryType](VkQueryType.md) value specifying the type of
    queries managed by the pool.
  * `queryPool` is the query pool that will manage the results of the
    query.
  * `firstQuery` is the first query index within the query pool that
    will contain the `micromapCount` number of results.

## Description

Accesses to any of the micromaps listed in `pMicromaps` must be
[synchronized](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies) with the
`VK_PIPELINE_STAGE_2_MICROMAP_BUILD_BIT_EXT`
[pipeline stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages) and an
[access type](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-access-types) of
`VK_ACCESS_2_MICROMAP_READ_BIT_EXT`.

  * If `queryType` is
    `VK_QUERY_TYPE_MICROMAP_SERIALIZATION_SIZE_EXT`, then the value
    written out is the number of bytes required by a serialized micromap.
  * If `queryType` is `VK_QUERY_TYPE_MICROMAP_COMPACTED_SIZE_EXT`,
    then the value written out is the number of bytes required by a
    compacted micromap.

### Valid Usage
  * 
    `queryPool` must have been created with a `queryType` matching
    `queryType`
  * 
    All queries used by this command must be _unavailable_
  * 
    The `buffer` used to create each micromap in `pMicromaps` must
    be bound to device memory
  * 
    The sum of `firstQuery` plus `micromapCount` must be less than
    or equal to the number of queries in `queryPool`
  * 
    All micromaps in `pMicromaps` must have been constructed prior to
    the execution of this command on the device

  * 
    All micromaps in `pMicromaps` must have been constructed with
    `VK_BUILD_MICROMAP_ALLOW_COMPACTION_BIT_EXT` if `queryType` is
    `VK_QUERY_TYPE_MICROMAP_COMPACTED_SIZE_EXT`
  * 
    `queryType` must be
    `VK_QUERY_TYPE_MICROMAP_COMPACTED_SIZE_EXT`, or
    `VK_QUERY_TYPE_MICROMAP_SERIALIZATION_SIZE_EXT`

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pMicromaps` must be a valid pointer to an array of `micromapCount` valid `VkMicromapEXT` handles
*  `queryPool` must be a valid `VkQueryPool` handle
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT` operations
*  This command must only be called outside of a render pass instance
*  This command must not be called between suspended render pass instances
*  This command must only be called outside of a video coding scope
*  `micromapCount` must be greater than `0`
*  Each of `commandBuffer`, `queryPool`, and the elements of `pMicromaps` must have been created, allocated, or retrieved from the same `VkDevice`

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
vkCmdWriteMicromapsPropertiesEXT is not affected by conditional rendering

## See Also

reflink:VK_EXT_opacity_micromap, [VkCommandBuffer](VkCommandBuffer.md), `VkMicromapEXT`, `VkQueryPool`, [VkQueryType](VkQueryType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdWriteMicromapsPropertiesEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkQueryType](VkQueryType.md).
