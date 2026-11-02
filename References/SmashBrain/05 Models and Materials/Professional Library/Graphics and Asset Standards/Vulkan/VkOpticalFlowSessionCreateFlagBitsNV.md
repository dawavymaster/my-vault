---
title: "VkOpticalFlowSessionCreateFlagBitsNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_NV_optical_flow/optical_flow.adoc"
license: "CC-BY-4.0"
---

# VkOpticalFlowSessionCreateFlagBitsNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_NV_optical_flow/optical_flow.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkOpticalFlowSessionCreateFlagBitsNV - Bits specifying flags for optical flow session

## C Specification

Bits which can be set in
[VkOpticalFlowSessionCreateInfoNV](VkOpticalFlowSessionCreateInfoNV.md)::`flags`, controlling optical
flow session operations, are:

```c
typedef enum VkOpticalFlowSessionCreateFlagBitsNV {
    VK_OPTICAL_FLOW_SESSION_CREATE_ENABLE_HINT_BIT_NV = 0x00000001,
    VK_OPTICAL_FLOW_SESSION_CREATE_ENABLE_COST_BIT_NV = 0x00000002,
    VK_OPTICAL_FLOW_SESSION_CREATE_ENABLE_GLOBAL_FLOW_BIT_NV = 0x00000004,
    VK_OPTICAL_FLOW_SESSION_CREATE_ALLOW_REGIONS_BIT_NV = 0x00000008,
    VK_OPTICAL_FLOW_SESSION_CREATE_BOTH_DIRECTIONS_BIT_NV = 0x00000010,
} VkOpticalFlowSessionCreateFlagBitsNV;
```

## Description

  * `VK_OPTICAL_FLOW_SESSION_CREATE_ENABLE_HINT_BIT_NV` specifies that a
    `VkImageView` with external flow vectors will be used as hints in
    performing the motion search and must be bound to
    `VK_OPTICAL_FLOW_SESSION_BINDING_POINT_HINT_NV`.
  * `VK_OPTICAL_FLOW_SESSION_CREATE_ENABLE_COST_BIT_NV` specifies that
    the cost for the forward flow is generated in a `VkImageView` which
    must be bound to `VK_OPTICAL_FLOW_SESSION_BINDING_POINT_COST_NV`.
    Additionally, if
    `VK_OPTICAL_FLOW_SESSION_CREATE_BOTH_DIRECTIONS_BIT_NV` is also set,
    the cost for backward flow is generated in a `VkImageView` which
    must be bound to
    `VK_OPTICAL_FLOW_SESSION_BINDING_POINT_BACKWARD_COST_NV`.
    The cost is the confidence level of the flow vector for each grid in the
    frame.
    The cost implies how (in)accurate the flow vector is.
    Higher cost value implies the flow vector to be less accurate and
    vice-versa.
  * `VK_OPTICAL_FLOW_SESSION_CREATE_ENABLE_GLOBAL_FLOW_BIT_NV` specifies
    that a global flow vector is estimated from forward flow in a single
    pixel `VkImageView` which must be bound to
    `VK_OPTICAL_FLOW_SESSION_BINDING_POINT_GLOBAL_FLOW_NV`.
  * `VK_OPTICAL_FLOW_SESSION_CREATE_ALLOW_REGIONS_BIT_NV` specifies that
    regions of interest can be specified in
    `VkOpticalFlowExecuteInfoNV`.
  * `VK_OPTICAL_FLOW_SESSION_CREATE_BOTH_DIRECTIONS_BIT_NV` specifies
    that backward flow is generated in addition to forward flow which is
    always generated.

## See Also

reflink:VK_NV_optical_flow, tlink:VkOpticalFlowSessionCreateFlagsNV

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkOpticalFlowSessionCreateFlagBitsNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkOpticalFlowSessionCreateInfoNV](VkOpticalFlowSessionCreateInfoNV.md).
