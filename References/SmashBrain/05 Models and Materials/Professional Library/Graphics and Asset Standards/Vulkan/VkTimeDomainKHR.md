---
title: "VkTimeDomainKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# VkTimeDomainKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkTimeDomainKHR - Supported time domains

## C Specification

The set of supported time domains consists of:

```c
typedef enum VkTimeDomainKHR {
    VK_TIME_DOMAIN_DEVICE_KHR = 0,
    VK_TIME_DOMAIN_CLOCK_MONOTONIC_KHR = 1,
    VK_TIME_DOMAIN_CLOCK_MONOTONIC_RAW_KHR = 2,
    VK_TIME_DOMAIN_QUERY_PERFORMANCE_COUNTER_KHR = 3,
  // Provided by VK_EXT_present_timing
    VK_TIME_DOMAIN_PRESENT_STAGE_LOCAL_EXT = 1000208000,
  // Provided by VK_EXT_present_timing
    VK_TIME_DOMAIN_SWAPCHAIN_LOCAL_EXT = 1000208001,
  // Provided by VK_EXT_calibrated_timestamps
    VK_TIME_DOMAIN_DEVICE_EXT = VK_TIME_DOMAIN_DEVICE_KHR,
  // Provided by VK_EXT_calibrated_timestamps
    VK_TIME_DOMAIN_CLOCK_MONOTONIC_EXT = VK_TIME_DOMAIN_CLOCK_MONOTONIC_KHR,
  // Provided by VK_EXT_calibrated_timestamps
    VK_TIME_DOMAIN_CLOCK_MONOTONIC_RAW_EXT = VK_TIME_DOMAIN_CLOCK_MONOTONIC_RAW_KHR,
  // Provided by VK_EXT_calibrated_timestamps
    VK_TIME_DOMAIN_QUERY_PERFORMANCE_COUNTER_EXT = VK_TIME_DOMAIN_QUERY_PERFORMANCE_COUNTER_KHR,
} VkTimeDomainKHR;
```

```c
typedef VkTimeDomainKHR VkTimeDomainEXT;

```

## Description

  * `VK_TIME_DOMAIN_DEVICE_KHR` specifies the device time domain.
    Timestamp values in this time domain use the same units and are
    comparable with device timestamp values captured using
    [vkCmdWriteTimestamp](vkCmdWriteTimestamp.md)
    or [vkCmdWriteTimestamp2](vkCmdWriteTimestamp2.md)
    and are defined to be incrementing according to the
    [`timestampPeriod`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-timestampPeriod) of the device.
  * `VK_TIME_DOMAIN_PRESENT_STAGE_LOCAL_EXT` specifies a time domain
    unique to a particular swapchain and a specific present stage.
    Timestamp values in this time domain are in units of nanoseconds and are
    comparable only with other values from the same swapchain and present
    stage.
  * `VK_TIME_DOMAIN_SWAPCHAIN_LOCAL_EXT` specifies a time domain unique
    to a particular swapchain.
    Timestamp values in this time domain are in units of nanoseconds and are
    comparable only with other values from the same swapchain.
  * `VK_TIME_DOMAIN_CLOCK_MONOTONIC_KHR` specifies the CLOCK_MONOTONIC
    time domain available on POSIX platforms.
    Timestamp values in this time domain are in units of nanoseconds and are
    comparable with platform timestamp values captured using the POSIX
    clock_gettime API as computed by this example:

**NOTE**
An implementation supporting
``VK_KHR_calibrated_timestamps``
or
``VK_EXT_calibrated_timestamps``
will use the same time domain for all its `VkQueue` so that timestamp
values reported for `VK_TIME_DOMAIN_DEVICE_KHR` can be matched to any
timestamp captured through [vkCmdWriteTimestamp](vkCmdWriteTimestamp.md)
or [vkCmdWriteTimestamp2](vkCmdWriteTimestamp2.md)
.

```c
struct timespec tv;
clock_gettime(CLOCK_MONOTONIC, &tv);
return tv.tv_nsec + tv.tv_sec*1000000000ull;
```

  * `VK_TIME_DOMAIN_CLOCK_MONOTONIC_RAW_KHR` specifies the
    CLOCK_MONOTONIC_RAW time domain available on POSIX platforms.
    Timestamp values in this time domain are in units of nanoseconds and are
    comparable with platform timestamp values captured using the POSIX
    clock_gettime API as computed by this example:

```c
struct timespec tv;
clock_gettime(CLOCK_MONOTONIC_RAW, &tv);
return tv.tv_nsec + tv.tv_sec*1000000000ull;
```

  * `VK_TIME_DOMAIN_QUERY_PERFORMANCE_COUNTER_KHR` specifies the
    performance counter (QPC) time domain available on Windows.
    Timestamp values in this time domain are in the same units as those
    provided by the Windows QueryPerformanceCounter API and are comparable
    with platform timestamp values captured using that API as computed by
    this example:

```c
LARGE_INTEGER counter;
QueryPerformanceCounter(&counter);
return counter.QuadPart;
```

## See Also

reflink:VK_EXT_calibrated_timestamps, reflink:VK_KHR_calibrated_timestamps, `VkCalibratedTimestampInfoKHR`, [VkPastPresentationTimingEXT](VkPastPresentationTimingEXT.md), [VkSwapchainTimeDomainPropertiesEXT](VkSwapchainTimeDomainPropertiesEXT.md), [vkGetPhysicalDeviceCalibrateableTimeDomainsKHR](vkGetPhysicalDeviceCalibrateableTimeDomainsKHR.md), [vkGetPhysicalDeviceCalibrateableTimeDomainsKHR](vkGetPhysicalDeviceCalibrateableTimeDomainsKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkTimeDomainKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPastPresentationTimingEXT](VkPastPresentationTimingEXT.md), [VkSwapchainTimeDomainPropertiesEXT](VkSwapchainTimeDomainPropertiesEXT.md), [vkCmdWriteTimestamp](vkCmdWriteTimestamp.md), [vkCmdWriteTimestamp2](vkCmdWriteTimestamp2.md), [vkGetPhysicalDeviceCalibrateableTimeDomainsKHR](vkGetPhysicalDeviceCalibrateableTimeDomainsKHR.md).
