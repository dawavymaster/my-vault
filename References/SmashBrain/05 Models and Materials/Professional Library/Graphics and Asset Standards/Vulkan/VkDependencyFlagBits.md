---
title: "VkDependencyFlagBits"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# VkDependencyFlagBits

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDependencyFlagBits - Bitmask specifying how execution and memory dependencies are formed

## C Specification

Bits which can be set in [vkCmdPipelineBarrier](vkCmdPipelineBarrier.md)::`dependencyFlags`,
specifying how execution and memory dependencies are formed, are:

```c
typedef enum VkDependencyFlagBits {
    VK_DEPENDENCY_BY_REGION_BIT = 0x00000001,
  // Provided by VK_VERSION_1_1
    VK_DEPENDENCY_DEVICE_GROUP_BIT = 0x00000004,
  // Provided by VK_VERSION_1_1
    VK_DEPENDENCY_VIEW_LOCAL_BIT = 0x00000002,
  // Provided by VK_EXT_attachment_feedback_loop_layout
    VK_DEPENDENCY_FEEDBACK_LOOP_BIT_EXT = 0x00000008,
  // Provided by VK_KHR_maintenance8
    VK_DEPENDENCY_QUEUE_FAMILY_OWNERSHIP_TRANSFER_USE_ALL_STAGES_BIT_KHR = 0x00000020,
  // Provided by VK_KHR_maintenance9
    VK_DEPENDENCY_ASYMMETRIC_EVENT_BIT_KHR = 0x00000040,
  // Provided by VK_KHR_multiview
    VK_DEPENDENCY_VIEW_LOCAL_BIT_KHR = VK_DEPENDENCY_VIEW_LOCAL_BIT,
  // Provided by VK_KHR_device_group
    VK_DEPENDENCY_DEVICE_GROUP_BIT_KHR = VK_DEPENDENCY_DEVICE_GROUP_BIT,
} VkDependencyFlagBits;
```

## Description

  * `VK_DEPENDENCY_BY_REGION_BIT` specifies that dependencies will be
    split into multiple [framebuffer-local regions](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-framebuffer-regions) according to the $(x,y,layer,sample)$
    coordinates.
  * `VK_DEPENDENCY_VIEW_LOCAL_BIT` specifies that dependencies will be
    split into multiple [framebuffer-local regions](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-framebuffer-regions) according to the $view$.
  * `VK_DEPENDENCY_DEVICE_GROUP_BIT` specifies that dependencies are
    [non-device-local](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-device-local-dependencies).
  * `VK_DEPENDENCY_FEEDBACK_LOOP_BIT_EXT` specifies that the render pass
    will write to and read from the same image with
    [feedback loop enabled](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-feedbackloop).
  * `VK_DEPENDENCY_QUEUE_FAMILY_OWNERSHIP_TRANSFER_USE_ALL_STAGES_BIT_KHR`
    specifies that source and destination stages are not ignored when
    performing a [queue family ownership
    transfer](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers).
  * `VK_DEPENDENCY_ASYMMETRIC_EVENT_BIT_KHR` specifies that the access
    scopes of [vkCmdSetEvent2](vkCmdSetEvent2.md) and [vkCmdWaitEvents2](vkCmdWaitEvents2.md) do not need to
    match for a given event when it is specified in both commands, and the
    access scope of [vkCmdSetEvent2](vkCmdSetEvent2.md) is empty.

## See Also

reflink:VK_VERSION_1_0, tlink:VkDependencyFlags

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDependencyFlagBits).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [vkCmdPipelineBarrier](vkCmdPipelineBarrier.md), [vkCmdSetEvent2](vkCmdSetEvent2.md), [vkCmdWaitEvents2](vkCmdWaitEvents2.md).
