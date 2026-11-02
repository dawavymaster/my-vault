---
title: "VkLatencySubmissionPresentIdNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkLatencySubmissionPresentIdNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkLatencySubmissionPresentIdNV - Structure used to associate a queue submission with an application-rendered frame

## C Specification

The `VkLatencySubmissionPresentIdNV` structure is defined as:

```c
typedef struct VkLatencySubmissionPresentIdNV {
    VkStructureType    sType;
    const void*        pNext;
    uint64_t           presentID;
} VkLatencySubmissionPresentIdNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `presentID` is the application-defined identifier of the
    application-rendered frame that this submission belongs to.
    It is not related to presentIds passed via
[VkPresentIdKHR](VkPresentIdKHR.md)::`pPresentIds` or
[VkPresentId2KHR](VkPresentId2KHR.md)::`pPresentIds`.

## Description

If the implicit submission attribution rules defined in
[https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#low-latency2-frame-attribution](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#low-latency2-frame-attribution) are not sufficient, an application can
associate submissions with application-rendered frames by chaining
`VkLatencySubmissionPresentIdNV` to its [vkQueueSubmit](vkQueueSubmit.md)
or [vkQueueSubmit2](vkQueueSubmit2.md)
calls.
A non-zero `presentID` passed via `VkLatencySubmissionPresentIdNV`
must be greater than or equal to any non-zero `presentID` previously
passed via `VkLatencySubmissionPresentIdNV` on the same queue.

A logical device enters _explicit submission attribution_ mode when any
queue on that device receives a `VkLatencySubmissionPresentIdNV` with a
non-zero `presentID`.
While a device is in explicit submission attribution mode, each
[vkQueueSubmit](vkQueueSubmit.md)
or [vkQueueSubmit2](vkQueueSubmit2.md)
call will be associated with the `presentID` value of the first of these
rules to apply:

  * The `presentID` in `VkLatencySubmissionPresentIdNV` chained to
    the submission, if non-zero.
  * The most recent `presentID` passed via
    `VkLatencySubmissionPresentIdNV` on the same queue, if non-zero.
  * The maximum `presentID` previously passed via
    `VkLatencySubmissionPresentIdNV` on the device.

A [vkQueueSubmit](vkQueueSubmit.md)
or [vkQueueSubmit2](vkQueueSubmit2.md)
call that chains `VkLatencySubmissionPresentIdNV` with a `presentID`
of zero clears the tracked `presentID` for that queue.
The device will exit explicit submission attribution mode when all queues'
tracked `presentID` values have been cleared.
It will then return to using the implicit attribution rules.

Explicit submission attribution is only respected by implementations
advertising support for ``VK_NV_low_latency2`` with a
`VkExtensionProperties`::`specVersion` greater than or equal to 3.
Implementations advertising a lower `specVersion` ignore
`VkLatencySubmissionPresentIdNV`, so applications should verify the
advertised `specVersion` before relying on explicit submission
attribution.

**NOTE**
Most applications do not need to pass `VkLatencySubmissionPresentIdNV`.
The implicit rules described in [https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#low-latency2-frame-attribution](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#low-latency2-frame-attribution) are
sufficient for the vast majority of applications.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_LATENCY_SUBMISSION_PRESENT_ID_NV`

### Structure Chaining
Extends the structures::
  * [VkSubmitInfo](VkSubmitInfo.md)
  * [VkSubmitInfo2](VkSubmitInfo2.md)

## See Also

reflink:VK_NV_low_latency2, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkLatencySubmissionPresentIdNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPresentId2KHR](VkPresentId2KHR.md), [VkPresentIdKHR](VkPresentIdKHR.md), [VkStructureType](VkStructureType.md), [VkSubmitInfo](VkSubmitInfo.md), [VkSubmitInfo2](VkSubmitInfo2.md), [vkQueueSubmit](vkQueueSubmit.md), [vkQueueSubmit2](vkQueueSubmit2.md).
