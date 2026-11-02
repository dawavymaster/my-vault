---
title: "VkPerfHintInfoQCOM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc"
license: "CC-BY-4.0"
---

# VkPerfHintInfoQCOM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPerfHintInfoQCOM - Structure specifying the parameters used for setting a performance hint on a queue

## C Specification

The `VkPerfHintInfoQCOM` structure is defined as:

```c
typedef struct VkPerfHintInfoQCOM {
    VkStructureType       sType;
    void*                 pNext;
    VkPerfHintTypeQCOM    type;
    uint32_t              scale;
} VkPerfHintInfoQCOM;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `type` is a `VkPerfHintTypeQCOM` value indicating the type of
    performance hint to apply.
  * `scale` is a normalized fixed-point scale factor.

## Description

The device has two global frequency constraints, `f~min~` and `f~max~`, that
can be influenced by the `VK_PERF_HINT_TYPE_FREQUENCY_MIN_QCOM`,
`VK_PERF_HINT_TYPE_FREQUENCY_MAX_QCOM`, and
`VK_PERF_HINT_TYPE_FREQUENCY_SCALED_QCOM` performance hints.
These constraints determine the range of clock frequencies that the platform
performance algorithms may select from.
If no constraints are set, `f~min~` and `f~max~` are set to the minimum and
maximum frequencies the device can support, `F~min~` and `F~max~`
respectively.

The `f~min~` constraint applied by
`VK_PERF_HINT_TYPE_FREQUENCY_SCALED_QCOM` is calculated with the
following:

  {empty}:: $f_{min} = \lfloor\frac{scale}{100} \times
            F_{max}\rfloor$

The implementation rounds `f~min~` down to the next available lower
frequency the device supports, clamped to `F~min~`.

The global frequency constraints are determined by combining the performance
hints from all of the device's active queues of all processes on the host.
Performance hints that influence device frequency are ranked, where a higher
ranked hint supersedes all lower ranked hints.
These are listed in order of highest rank to lowest:

  * `VK_PERF_HINT_TYPE_FREQUENCY_MAX_QCOM`
  * `VK_PERF_HINT_TYPE_FREQUENCY_SCALED_QCOM` and `scale` equal to
    `100`
  * `VK_PERF_HINT_TYPE_FREQUENCY_SCALED_QCOM` and `scale` equal to
    `99`
  * `VK_PERF_HINT_TYPE_FREQUENCY_SCALED_QCOM` and `scale` equal to
    `98`
  * ...
  * `VK_PERF_HINT_TYPE_FREQUENCY_SCALED_QCOM` and `scale` equal to
    `0`
  * `VK_PERF_HINT_TYPE_DEFAULT_QCOM`
  * `VK_PERF_HINT_TYPE_FREQUENCY_MIN_QCOM`

**NOTE**
This means that `VK_PERF_HINT_TYPE_FREQUENCY_MIN_QCOM` only takes effect
if all of the device's other active queues running on the host also have the
`VK_PERF_HINT_TYPE_FREQUENCY_MIN_QCOM` hint applied.

If any queue is active that never had a performance hint applied and
therefore is in the `VK_PERF_HINT_TYPE_DEFAULT_QCOM` state, it will
supersede in setting the constraints over
`VK_PERF_HINT_TYPE_FREQUENCY_MIN_QCOM`.
This is necessary to avoid negatively impacting performance for normal
queues while a low power queue is active.

### Valid Usage
  * 
    If `type` is not `VK_PERF_HINT_TYPE_FREQUENCY_SCALED_QCOM`,
    `scale` must equal `0`
  * 
    `scale` must be less than or equal to `100`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PERF_HINT_INFO_QCOM`
*  `pNext` must be `NULL`
*  `type` must be a valid `VkPerfHintTypeQCOM` value

## See Also

reflink:VK_QCOM_queue_perf_hint, `VkPerfHintTypeQCOM`, [VkStructureType](VkStructureType.md), `vkQueueSetPerfHintQCOM`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPerfHintInfoQCOM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md).
