---
title: "vkGetQueryPoolResults"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/queries.adoc"
license: "CC-BY-4.0"
---

# vkGetQueryPoolResults

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/queries.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 Intel Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetQueryPoolResults - Copy results of queries in a query pool to a host memory region

## C Specification

To retrieve status and results for a set of queries, call:

```c
VkResult vkGetQueryPoolResults(
    VkDevice                                    device,
    VkQueryPool                                 queryPool,
    uint32_t                                    firstQuery,
    uint32_t                                    queryCount,
    size_t                                      dataSize,
    void*                                       pData,
    VkDeviceSize                                stride,
    VkQueryResultFlags                          flags);
```

## Parameters

  * `device` is the logical device that owns the query pool.
  * `queryPool` is the query pool managing the queries containing the
    desired results.
  * `firstQuery` is the initial query index.
  * `queryCount` is the number of queries to read.
  * `dataSize` is the size in bytes of the buffer pointed to by
    `pData`.
  * `pData` is a pointer to an application-allocated buffer where the
    results will be written.
  * `stride` is the stride in bytes between results for individual
    queries within `pData`.
  * `flags` is a bitmask of [VkQueryResultFlagBits](VkQueryResultFlagBits.md) specifying how
    and when results are returned.

## Description

Any results written for a query are written according to
[a layout dependent on the query type](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#queries-operation-memorylayout).

If no bits are set in `flags`, and all requested queries are in the
available state, results are written as an array of 32-bit unsigned integer
values.
Behavior when not all queries are available is described
[below](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#queries-wait-bit-not-set).

If `VK_QUERY_RESULT_WITH_AVAILABILITY_BIT` is set, results for all
queries in `queryPool` identified by `firstQuery` and
`queryCount` are copied to `pData`, along with an extra availability
or status
value written directly after the results of each query and interpreted as an
unsigned integer.
A value of zero indicates that the results are not yet available, otherwise
the query is complete and results are available.
The size of the availability
or status
values is 64 bits if `VK_QUERY_RESULT_64_BIT` is set in `flags`.
Otherwise, it is 32 bits.

If `VK_QUERY_RESULT_WITH_STATUS_BIT_KHR` is set, results for all queries
in `queryPool` identified by `firstQuery` and `queryCount` are
copied to `pData`, along with an extra status value written directly
after the results of each query and interpreted as a signed integer.
A value of zero indicates that the results are not yet available.
Positive values indicate that the operations within the query completed
successfully, and the query results are valid.
Negative values indicate that the operations within the query completed
unsuccessfully.

`VkQueryResultStatusKHR` defines specific meaning for values returned
here, though implementations are free to return other values.

If the status value written is negative, indicating that the operations
within the query completed unsuccessfully, then all other results written by
this command are undefined: unless otherwise specified for any of the
results of the used query type.

**NOTE**
If `VK_QUERY_RESULT_WITH_AVAILABILITY_BIT`
or `VK_QUERY_RESULT_WITH_STATUS_BIT_KHR`
is set, the layout of data in the buffer is a __(result,availability)__
or __(result,status)__
pair for each query returned, and `stride` is the stride between each
pair.

Results for any available query written by this command are final and
represent the final result of the query.
If `VK_QUERY_RESULT_PARTIAL_BIT` is set, then for any query that is
unavailable, an intermediate result between zero and the final result value
is written for that query.
Otherwise, any result written by this command is undefined:.

If `VK_QUERY_RESULT_64_BIT` is set, results and, if returned,
availability
or status
values for all queries are written as an array of 64-bit values.
If the `queryPool` was created with
`VK_QUERY_TYPE_PERFORMANCE_QUERY_KHR`, results for each query are
written as an array of the type indicated by
`VkPerformanceCounterKHR`::`storage` for the counter being queried.
Otherwise, results and availability
or status
values are written as an array of 32-bit values.
If an unsigned integer query's value overflows the result type, the value
may either wrap or saturate.
If the [`maintenance7`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance7) feature is enabled, for
an unsigned integer query, the 32-bit result value must be equal to the 32
least significant bits of the equivalent 64-bit result value.
If a signed integer query's value overflows the result type, the value is
undefined:.
If a floating-point query's value is not representable as the result type,
the value is undefined:.

If `VK_QUERY_RESULT_WAIT_BIT` is set, this command defines an execution
dependency with any earlier commands that write one of the identified
queries.
The first [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes)
includes all instances of [vkCmdEndQuery](vkCmdEndQuery.md),
[vkCmdEndQueryIndexedEXT](vkCmdEndQueryIndexedEXT.md),
[vkCmdWriteAccelerationStructuresPropertiesKHR](vkCmdWriteAccelerationStructuresPropertiesKHR.md),
[vkCmdWriteAccelerationStructuresPropertiesNV](vkCmdWriteAccelerationStructuresPropertiesNV.md),
[vkCmdWriteMicromapsPropertiesEXT](vkCmdWriteMicromapsPropertiesEXT.md),
[vkCmdWriteTimestamp2](vkCmdWriteTimestamp2.md),
and [vkCmdWriteTimestamp](vkCmdWriteTimestamp.md) that reference any query in `queryPool`
indicated by `firstQuery` and `queryCount`.
The second [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes)
includes the host operations of this command.

If `VK_QUERY_RESULT_WAIT_BIT` is not set, `vkGetQueryPoolResults`
may return `VK_NOT_READY` if there are queries in the unavailable
state.

**NOTE**
Applications must take care to ensure that use of the
`VK_QUERY_RESULT_WAIT_BIT` bit has the desired effect.

For example, if a query has been used previously and a command buffer
records the commands [vkCmdResetQueryPool](vkCmdResetQueryPool.md), [vkCmdBeginQuery](vkCmdBeginQuery.md), and
[vkCmdEndQuery](vkCmdEndQuery.md) for that query, then the query will remain in the
available state until
[vkResetQueryPool](vkResetQueryPool.md) is called or
the [vkCmdResetQueryPool](vkCmdResetQueryPool.md) command executes on a queue.
Applications can use fences or events to ensure that a query has already
been reset before checking for its results or availability status.
Otherwise, a stale value could be returned from a previous use of the query.

The above also applies when `VK_QUERY_RESULT_WAIT_BIT` is used in
combination with `VK_QUERY_RESULT_WITH_AVAILABILITY_BIT`.
In this case, the returned availability status may reflect the result of a
previous use of the query unless
[vkResetQueryPool](vkResetQueryPool.md) is called or
the [vkCmdResetQueryPool](vkCmdResetQueryPool.md) command has been executed since the last use
of the query.

A similar situation can arise with the
`VK_QUERY_RESULT_WITH_STATUS_BIT_KHR` flag.

**NOTE**
Applications can double-buffer query pool usage, with a pool per frame, and
reset queries at the end of the frame in which they are read.

### Valid Usage

  * 
    `firstQuery` must be less than the number of queries in
    `queryPool`
  * 
    The sum of `firstQuery` and `queryCount` must be less than or
    equal to the number of queries in `queryPool`

  * 
    If `queryCount` is greater than 1, `stride` must not be zero
  * 
    If the `queryType` used to create `queryPool` was
    `VK_QUERY_TYPE_TIMESTAMP`, `flags` must not contain
    `VK_QUERY_RESULT_PARTIAL_BIT`
  * 
    If the `queryType` used to create `queryPool` was
    `VK_QUERY_TYPE_TIME_ELAPSED_QCOM`, `flags` must not contain
    `VK_QUERY_RESULT_PARTIAL_BIT`
or `VK_QUERY_RESULT_WITH_STATUS_BIT_KHR`
  * 
    If the `queryType` used to create `queryPool` was
    `VK_QUERY_TYPE_PERFORMANCE_QUERY_KHR`, `flags` must not
    contain `VK_QUERY_RESULT_WITH_AVAILABILITY_BIT`,
    `VK_QUERY_RESULT_WITH_STATUS_BIT_KHR`,
    `VK_QUERY_RESULT_PARTIAL_BIT`, or `VK_QUERY_RESULT_64_BIT`
  * 
    If the `queryType` used to create `queryPool` was
    `VK_QUERY_TYPE_PERFORMANCE_QUERY_KHR`, the `queryPool` must
    have been recorded once for each pass as retrieved via a call to
    [vkGetPhysicalDeviceQueueFamilyPerformanceQueryPassesKHR](vkGetPhysicalDeviceQueueFamilyPerformanceQueryPassesKHR.md)
  * 
    If the `queryType` used to create `queryPool` was not
    `VK_QUERY_TYPE_RESULT_STATUS_ONLY_KHR`
    or `VK_QUERY_TYPE_VIDEO_ENCODE_FEEDBACK_KHR`,
    then `flags` must not include
    `VK_QUERY_RESULT_WITH_STATUS_BIT_KHR`
  * 
    If the `queryType` used to create `queryPool` was
    `VK_QUERY_TYPE_RESULT_STATUS_ONLY_KHR`, then `flags` must
    include `VK_QUERY_RESULT_WITH_STATUS_BIT_KHR`
  * 
    If `flags` includes `VK_QUERY_RESULT_WITH_STATUS_BIT_KHR`,
    then it must not include `VK_QUERY_RESULT_WITH_AVAILABILITY_BIT`

  * 
    All queries used by the command must not be uninitialized
  * 
    If `VK_QUERY_RESULT_64_BIT` is not set in `flags`
    and the `queryType` used to create `queryPool` was not
    `VK_QUERY_TYPE_PERFORMANCE_QUERY_KHR`,
    then `pData` must be aligned to a multiple of `4`
  * 
    If `queryCount` is greater than 1, `VK_QUERY_RESULT_64_BIT` is
    not set in `flags`
    and the `queryType` used to create `queryPool` was not
    `VK_QUERY_TYPE_PERFORMANCE_QUERY_KHR`,
    then `stride` must be a multiple of `4`
  * 
    If `VK_QUERY_RESULT_64_BIT` is set in `flags` then `pData`
    must be aligned to a multiple of `8`
  * 
    If `queryCount` is greater than 1 and `VK_QUERY_RESULT_64_BIT`
    is set in `flags`, then `stride` must be a multiple of `8`
  * 
    If `queryCount` is greater than 1 and
    `VK_QUERY_RESULT_WITH_AVAILABILITY_BIT` is set, `stride` must
    be large enough to contain the unsigned integer representing
    availability
or status
    in addition to the query result
  * 
    If the `queryType` used to create `queryPool` was
    `VK_QUERY_TYPE_PERFORMANCE_QUERY_KHR`, then `pData` must be
    aligned to a multiple of the size of `VkPerformanceCounterResultKHR`
  * 
    If `queryCount` is greater than 1 and the `queryType` used to
    create `queryPool` was `VK_QUERY_TYPE_PERFORMANCE_QUERY_KHR`,
    then `stride` must be a multiple of the size of
    `VkPerformanceCounterResultKHR`
  * 
    If `queryCount` is greater than 1 and the `queryType` used to
    create `queryPool` was `VK_QUERY_TYPE_PERFORMANCE_QUERY_KHR`,
    then `stride` must be large enough to contain the
    [VkQueryPoolPerformanceCreateInfoKHR](VkQueryPoolPerformanceCreateInfoKHR.md)::`counterIndexCount` used
    to create `queryPool` times the size of
    `VkPerformanceCounterResultKHR`
  * 
    `dataSize` must be large enough to contain the result of each
    query, as described [here](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#queries-operation-memorylayout)

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `queryPool` must be a valid `VkQueryPool` handle
*  `pData` must be a valid pointer to an array of `dataSize` bytes
*  If `flags` is not `0`, `flags` must be a valid combination of [VkQueryResultFlagBits](VkQueryResultFlagBits.md) values
*  `dataSize` must be greater than `0`
*  `queryPool` must have been created, allocated, or retrieved from `device`

### Return Codes
Success::
* `VK_NOT_READY`
* `VK_SUCCESS`
Failure::
* `VK_ERROR_DEVICE_LOST`
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_VERSION_1_0, `VkDevice`, `VkDeviceSize`, `VkQueryPool`, tlink:VkQueryResultFlags

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetQueryPoolResults).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkQueryPoolPerformanceCreateInfoKHR](VkQueryPoolPerformanceCreateInfoKHR.md), [VkQueryResultFlagBits](VkQueryResultFlagBits.md), [VkResult](VkResult.md), [vkCmdBeginQuery](vkCmdBeginQuery.md), [vkCmdEndQuery](vkCmdEndQuery.md), [vkCmdEndQueryIndexedEXT](vkCmdEndQueryIndexedEXT.md), [vkCmdResetQueryPool](vkCmdResetQueryPool.md), [vkCmdWriteAccelerationStructuresPropertiesKHR](vkCmdWriteAccelerationStructuresPropertiesKHR.md), [vkCmdWriteAccelerationStructuresPropertiesNV](vkCmdWriteAccelerationStructuresPropertiesNV.md), [vkCmdWriteMicromapsPropertiesEXT](vkCmdWriteMicromapsPropertiesEXT.md), [vkCmdWriteTimestamp](vkCmdWriteTimestamp.md), [vkCmdWriteTimestamp2](vkCmdWriteTimestamp2.md), [vkGetPhysicalDeviceQueueFamilyPerformanceQueryPassesKHR](vkGetPhysicalDeviceQueueFamilyPerformanceQueryPassesKHR.md), [vkResetQueryPool](vkResetQueryPool.md).
