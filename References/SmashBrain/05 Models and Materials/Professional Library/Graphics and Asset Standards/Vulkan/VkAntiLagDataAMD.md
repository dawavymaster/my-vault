---
title: "VkAntiLagDataAMD"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkAntiLagDataAMD

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkAntiLagDataAMD - Structure specifying the parameters for vkAntiLagUpdateAMD

## C Specification

The `VkAntiLagDataAMD` structure is defined as:

```c
typedef struct VkAntiLagDataAMD {
    VkStructureType                        sType;
    const void*                            pNext;
    VkAntiLagModeAMD                       mode;
    uint32_t                               maxFPS;
    const VkAntiLagPresentationInfoAMD*    pPresentationInfo;
} VkAntiLagDataAMD;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `mode` is a `VkAntiLagModeAMD` value specifying the anti-lag
    status.
  * `maxFPS` is the framerate limit, in frames per second, used by the
    application.
    This limit will be imposed if anti-lag is enabled.
    If the application tries to render faster, the framerate will be reduced
    to match this limit.
    A value of 0 will disable the limit.
  * `pPresentationInfo` is a pointer to a
    `VkAntiLagPresentationInfoAMD` structure containing information
    about the application stage.

## Description

This structure specifies anti-lag parameters.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_ANTI_LAG_DATA_AMD`
*  `mode` must be a valid `VkAntiLagModeAMD` value
*  If `pPresentationInfo` is not `NULL`, `pPresentationInfo` must be a valid pointer to a valid `VkAntiLagPresentationInfoAMD` structure

## See Also

reflink:VK_AMD_anti_lag, `VkAntiLagModeAMD`, `VkAntiLagPresentationInfoAMD`, [VkStructureType](VkStructureType.md), `vkAntiLagUpdateAMD`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkAntiLagDataAMD).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md).
