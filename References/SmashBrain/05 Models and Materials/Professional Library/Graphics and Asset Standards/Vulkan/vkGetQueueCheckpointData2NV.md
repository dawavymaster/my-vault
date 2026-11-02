---
title: "vkGetQueueCheckpointData2NV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc"
license: "CC-BY-4.0"
---

# vkGetQueueCheckpointData2NV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetQueueCheckpointData2NV - Retrieve diagnostic checkpoint data

## C Specification

If the device encounters an error during execution, the implementation will
return a `VK_ERROR_DEVICE_LOST` error to the application at some point
during host execution.
When this happens, the application can call
`vkGetQueueCheckpointData2NV` to retrieve information on the most recent
diagnostic checkpoints that were executed by the device.

```c
void vkGetQueueCheckpointData2NV(
    VkQueue                                     queue,
    uint32_t*                                   pCheckpointDataCount,
    VkCheckpointData2NV*                        pCheckpointData);
```

## Parameters

  * `queue` is the `VkQueue` object the caller would like to
    retrieve checkpoint data for.
  * `pCheckpointDataCount` is a pointer to an integer related to the
    number of checkpoint markers available or queried, as described below.
  * `pCheckpointData` is either `NULL` or a pointer to an array of
    `VkCheckpointData2NV` structures.

## Description

If `pCheckpointData` is `NULL`, then the number of checkpoint markers
available is returned in `pCheckpointDataCount`.
Otherwise, `pCheckpointDataCount` must point to a variable set by the
application to the number of elements in the `pCheckpointData` array,
and on return the variable is overwritten with the number of structures
actually written to `pCheckpointData`.

If `pCheckpointDataCount` is less than the number of checkpoint markers
available, at most `pCheckpointDataCount` structures will be written.

### Valid Usage
  * 
    The device that `queue` belongs to must be in the lost state

### Valid Usage (Implicit)
*  `queue` must be a valid `VkQueue` handle
*  `pCheckpointDataCount` must be a valid pointer to a `uint32_t` value
*  If the value referenced by `pCheckpointDataCount` is not `0`, and `pCheckpointData` is not `NULL`, `pCheckpointData` must be a valid pointer to an array of `pCheckpointDataCount` `VkCheckpointData2NV` structures

## See Also

reflink:VK_KHR_synchronization2, reflink:VK_NV_device_diagnostic_checkpoints, reflink:VK_VERSION_1_3, `VkCheckpointData2NV`, `VkQueue`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetQueueCheckpointData2NV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).
