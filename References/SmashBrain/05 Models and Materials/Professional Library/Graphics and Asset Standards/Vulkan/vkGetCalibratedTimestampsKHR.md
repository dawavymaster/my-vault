---
title: "vkGetCalibratedTimestampsKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# vkGetCalibratedTimestampsKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkGetCalibratedTimestampsKHR - Query calibrated timestamps

## C Specification

In order to be able to correlate the time a particular operation took place
at on timelines of different time domains (e.g. a device operation vs. a
host operation), Vulkan allows querying calibrated timestamps from multiple
time domains.

To query calibrated timestamps from a set of time domains, call:

```c
VkResult vkGetCalibratedTimestampsKHR(
    VkDevice                                    device,
    uint32_t                                    timestampCount,
    const VkCalibratedTimestampInfoKHR*         pTimestampInfos,
    uint64_t*                                   pTimestamps,
    uint64_t*                                   pMaxDeviation);
```

```c
VkResult vkGetCalibratedTimestampsEXT(
    VkDevice                                    device,
    uint32_t                                    timestampCount,
    const VkCalibratedTimestampInfoKHR*         pTimestampInfos,
    uint64_t*                                   pTimestamps,
    uint64_t*                                   pMaxDeviation);
```

## Parameters

  * `device` is the logical device used to perform the query.
  * `timestampCount` is the number of timestamps to query.
  * `pTimestampInfos` is a pointer to an array of `timestampCount`
    `VkCalibratedTimestampInfoKHR` structures, describing the time
    domains the calibrated timestamps should be captured from.
  * `pTimestamps` is a pointer to an array of `timestampCount`
    64-bit unsigned integer values in which the requested calibrated
    timestamp values are returned.
  * `pMaxDeviation` is a pointer to a 64-bit unsigned integer value in
    which the strictly positive maximum deviation, in nanoseconds, of the
    calibrated timestamp values is returned.

## Description

**NOTE**
The maximum deviation may vary between calls to
`vkGetCalibratedTimestampsKHR` even for the same set of time domains due
to implementation and platform specific reasons.
It is the application's responsibility to assess whether the returned
maximum deviation makes the timestamp values suitable for any particular
purpose and can choose to re-issue the timestamp calibration call pursuing
a lower deviation value.

Calibrated timestamp values can be extrapolated to estimate future
coinciding timestamp values, however, depending on the nature of the time
domains and other properties of the platform extrapolating values over a
sufficiently long period of time may no longer be accurate enough to fit
any particular purpose, so applications are expected to re-calibrate the
timestamps on a regular basis.

### Valid Usage
  * 
    The `timeDomain` value of each `VkCalibratedTimestampInfoKHR` in
    `pTimestampInfos` must be unique
    except for those with a value of
    `VK_TIME_DOMAIN_PRESENT_STAGE_LOCAL_EXT`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pTimestampInfos` must be a valid pointer to an array of `timestampCount` valid `VkCalibratedTimestampInfoKHR` structures
*  `pTimestamps` must be a valid pointer to an array of `timestampCount` `uint64_t` values
*  `pMaxDeviation` must be a valid pointer to a `uint64_t` value
*  `timestampCount` must be greater than `0`

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_EXT_calibrated_timestamps, reflink:VK_KHR_calibrated_timestamps, `VkCalibratedTimestampInfoKHR`, `VkDevice`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetCalibratedTimestampsKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkResult](VkResult.md).
