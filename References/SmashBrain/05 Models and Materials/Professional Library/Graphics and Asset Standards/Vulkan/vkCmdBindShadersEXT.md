---
title: "vkCmdBindShadersEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc"
license: "CC-BY-4.0"
---

# vkCmdBindShadersEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2021 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdBindShadersEXT - Bind shader objects to a command buffer

## C Specification

Once shader objects have been created, they can be bound to the command
buffer using the command:

```c
void vkCmdBindShadersEXT(
    VkCommandBuffer                             commandBuffer,
    uint32_t                                    stageCount,
    const VkShaderStageFlagBits*                pStages,
    const VkShaderEXT*                          pShaders);
```

## Parameters

  * `commandBuffer` is the command buffer that the shader object will be
    bound to.
  * `stageCount` is the length of the `pStages` and `pShaders`
    arrays.
  * `pStages` is a pointer to an array of [VkShaderStageFlagBits](VkShaderStageFlagBits.md)
    values specifying one stage per array index that is affected by the
    corresponding value in the `pShaders` array.
  * `pShaders` is a pointer to an array of `VkShaderEXT` handles
    and/or dlink:VK_NULL_HANDLE values describing the shader binding
    operations to be performed on each stage in `pStages`.

## Description

When binding linked shaders, an application may bind them in any
combination of one or more calls to `vkCmdBindShadersEXT` (i.e., shaders
that were created linked together do not need to be bound in the same
`vkCmdBindShadersEXT` call).

Any shader object bound to a particular stage may be unbound by setting its
value in `pShaders` to dlink:VK_NULL_HANDLE.
If `pShaders` is `NULL`, `vkCmdBindShadersEXT` behaves as if
`pShaders` was an array of `stageCount` dlink:VK_NULL_HANDLE values
(i.e., any shaders bound to the stages specified in `pStages` are
unbound).

### Valid Usage
  * 
    The [`shaderObject`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderObject) feature must be
    enabled
  * 
    Every element of `pStages` must be unique
  * 
    `pStages` must not contain `VK_SHADER_STAGE_ALL_GRAPHICS` or
    `VK_SHADER_STAGE_ALL`
  * 
    `pStages` must not contain `VK_SHADER_STAGE_RAYGEN_BIT_KHR`,
    `VK_SHADER_STAGE_ANY_HIT_BIT_KHR`,
    `VK_SHADER_STAGE_CLOSEST_HIT_BIT_KHR`,
    `VK_SHADER_STAGE_MISS_BIT_KHR`,
    `VK_SHADER_STAGE_INTERSECTION_BIT_KHR`, or
    `VK_SHADER_STAGE_CALLABLE_BIT_KHR`
  * 
    `pStages` must not contain
    `VK_SHADER_STAGE_SUBPASS_SHADING_BIT_HUAWEI`
  * 
    `pStages` must not contain
    `VK_SHADER_STAGE_CLUSTER_CULLING_BIT_HUAWEI`
  * 
    For each element of `pStages`, if `pShaders` is not `NULL`, and
    the element of the `pShaders` array with the same index is not
    dlink:VK_NULL_HANDLE, it must have been created with a `stage`
    equal to the corresponding element of `pStages`
  * 
    If `pStages` contains both `VK_SHADER_STAGE_TASK_BIT_EXT` and
    `VK_SHADER_STAGE_VERTEX_BIT`, and `pShaders` is not `NULL`, and
    the same index in `pShaders` as `VK_SHADER_STAGE_TASK_BIT_EXT`
    in `pStages` is not dlink:VK_NULL_HANDLE, the same index in
    `pShaders` as `VK_SHADER_STAGE_VERTEX_BIT` in `pStages`
    must be dlink:VK_NULL_HANDLE
  * 
    If `pStages` contains both `VK_SHADER_STAGE_MESH_BIT_EXT` and
    `VK_SHADER_STAGE_VERTEX_BIT`, and `pShaders` is not `NULL`, and
    the same index in `pShaders` as `VK_SHADER_STAGE_MESH_BIT_EXT`
    in `pStages` is not dlink:VK_NULL_HANDLE, the same index in
    `pShaders` as `VK_SHADER_STAGE_VERTEX_BIT` in `pStages`
    must be dlink:VK_NULL_HANDLE
  * 
    If `pStages` contains `VK_SHADER_STAGE_COMPUTE_BIT`, the
    `VkCommandPool` that `commandBuffer` was allocated from must
    support compute operations
  * 
    If `pStages` contains `VK_SHADER_STAGE_VERTEX_BIT`,
    `VK_SHADER_STAGE_TESSELLATION_CONTROL_BIT`,
    `VK_SHADER_STAGE_TESSELLATION_EVALUATION_BIT`,
    `VK_SHADER_STAGE_GEOMETRY_BIT`, or
    `VK_SHADER_STAGE_FRAGMENT_BIT`, the `VkCommandPool` that
    `commandBuffer` was allocated from must support graphics operations
  * 
    If `pStages` contains `VK_SHADER_STAGE_MESH_BIT_EXT` or
    `VK_SHADER_STAGE_TASK_BIT_EXT`, the `VkCommandPool` that
    `commandBuffer` was allocated from must support graphics operations

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pStages` must be a valid pointer to an array of `stageCount` valid [VkShaderStageFlagBits](VkShaderStageFlagBits.md) values
*  If `pShaders` is not `NULL`, `pShaders` must be a valid pointer to an array of `stageCount` valid or dlink:VK_NULL_HANDLE `VkShaderEXT` handles
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT`, or `VK_QUEUE_GRAPHICS_BIT` operations
*  This command must only be called outside of a video coding scope
*  `stageCount` must be greater than `0`
*  Both of `commandBuffer`, and the elements of `pShaders` that are valid handles of non-ignored parameters must have been created, allocated, or retrieved from the same `VkDevice`

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Both|Outside|VK_QUEUE_COMPUTE_BIT + 
VK_QUEUE_GRAPHICS_BIT|State
```

### Conditional Rendering
vkCmdBindShadersEXT is not affected by conditional rendering

## See Also

reflink:VK_EXT_shader_object, [VkCommandBuffer](VkCommandBuffer.md), `VkShaderEXT`, [VkShaderStageFlagBits](VkShaderStageFlagBits.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdBindShadersEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkShaderStageFlagBits](VkShaderStageFlagBits.md).
