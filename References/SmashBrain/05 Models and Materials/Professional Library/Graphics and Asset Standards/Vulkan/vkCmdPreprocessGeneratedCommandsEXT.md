---
title: "vkCmdPreprocessGeneratedCommandsEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/device_generated_commands/generatedcommands.adoc"
license: "CC-BY-4.0"
---

# vkCmdPreprocessGeneratedCommandsEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/device_generated_commands/generatedcommands.adoc). Copyright (c) 2019-2020 NVIDIA Corporation Copyright (c) 2024 VALVE Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdPreprocessGeneratedCommandsEXT - Performs preprocessing for generated commands

## C Specification

Commands can be preprocessed prior to execution using the following
command:

```c
void vkCmdPreprocessGeneratedCommandsEXT(
    VkCommandBuffer                             commandBuffer,
    const VkGeneratedCommandsInfoEXT*           pGeneratedCommandsInfo,
    VkCommandBuffer                             stateCommandBuffer);
```

## Parameters

  * `commandBuffer` is the command buffer which does the preprocessing.
  * `pGeneratedCommandsInfo` is a pointer to a
    [VkGeneratedCommandsInfoEXT](VkGeneratedCommandsInfoEXT.md) structure containing parameters
    affecting the preprocessing step.
  * `stateCommandBuffer` is a command buffer from which to snapshot
    current states affecting the preprocessing step.
    When a graphics action command token is used, graphics state is
    snapshotted.
    When a compute action command token is used, compute state is
    snapshotted.
    When a ray tracing action command token is used, ray tracing state is
    snapshotted.
    It can be deleted at any time after this command has been recorded.

## Description

**NOTE**
`stateCommandBuffer` access is not synchronized by the driver, meaning
that this command buffer must not be modified between threads in an unsafe
manner.

### Valid Usage
  * 
    `commandBuffer` must not be a protected command buffer
  * 
    `pGeneratedCommandsInfo`'s `indirectCommandsLayout` must have
    been created with the
    `VK_INDIRECT_COMMANDS_LAYOUT_USAGE_EXPLICIT_PREPROCESS_BIT_EXT` bit
    set
  * 
    If the token sequence of the passed
    [VkGeneratedCommandsInfoEXT](VkGeneratedCommandsInfoEXT.md)::`indirectCommandsLayout` contains
    a `VK_INDIRECT_COMMANDS_TOKEN_TYPE_EXECUTION_SET_EXT` token, the
    initial shader state of
    [VkGeneratedCommandsInfoEXT](VkGeneratedCommandsInfoEXT.md)::`indirectExecutionSet` must be
    bound on `stateCommandBuffer`
  * 
    `stateCommandBuffer` must be in the recording state
  * 
    The [[VkPhysicalDeviceDeviceGeneratedCommandsFeaturesEXT](VkPhysicalDeviceDeviceGeneratedCommandsFeaturesEXT.md)::`deviceGeneratedCommands`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-deviceGeneratedCommands)
    feature must be enabled
  * 
    Only stages specified in [[VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT](VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT.md)::`supportedIndirectCommandsShaderStages`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-supportedIndirectCommandsShaderStages)
    can be set in `pGeneratedCommandsInfo`->shaderStages

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pGeneratedCommandsInfo` must be a valid pointer to a valid [VkGeneratedCommandsInfoEXT](VkGeneratedCommandsInfoEXT.md) structure
*  `stateCommandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT`, or `VK_QUEUE_GRAPHICS_BIT` operations
*  This command must only be called outside of a render pass instance
*  This command must not be called between suspended render pass instances
*  This command must only be called outside of a video coding scope
*  `commandBuffer` must be a primary [VkCommandBuffer](VkCommandBuffer.md)
*  Both of `commandBuffer`, and `stateCommandBuffer` must have been created, allocated, or retrieved from the same `VkDevice`

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} `stateCommandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary|Outside|Outside|VK_QUEUE_COMPUTE_BIT + 
VK_QUEUE_GRAPHICS_BIT|Action
```

### Conditional Rendering
vkCmdPreprocessGeneratedCommandsEXT is not affected by conditional rendering

## See Also

reflink:VK_EXT_device_generated_commands, [VkCommandBuffer](VkCommandBuffer.md), [VkGeneratedCommandsInfoEXT](VkGeneratedCommandsInfoEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdPreprocessGeneratedCommandsEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkGeneratedCommandsInfoEXT](VkGeneratedCommandsInfoEXT.md), [VkPhysicalDeviceDeviceGeneratedCommandsFeaturesEXT](VkPhysicalDeviceDeviceGeneratedCommandsFeaturesEXT.md), [VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT](VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT.md).
