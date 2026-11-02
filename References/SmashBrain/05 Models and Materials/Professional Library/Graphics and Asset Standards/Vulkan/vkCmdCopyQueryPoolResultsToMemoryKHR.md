---
title: "vkCmdCopyQueryPoolResultsToMemoryKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/queries.adoc"
license: "CC-BY-4.0"
---

# vkCmdCopyQueryPoolResultsToMemoryKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/queries.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 Intel Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdCopyQueryPoolResultsToMemoryKHR - Copy the results of queries in a query pool to a memory range

## C Specification

To copy query statuses and numerical results directly to buffer memory,
call:

```c
void vkCmdCopyQueryPoolResultsToMemoryKHR(
    VkCommandBuffer                             commandBuffer,
    VkQueryPool                                 queryPool,
    uint32_t                                    firstQuery,
    uint32_t                                    queryCount,
    const VkStridedDeviceAddressRangeKHR*       pDstRange,
    VkAddressCommandFlagsKHR                    dstFlags,
    VkQueryResultFlags                          queryResultFlags);
```

## Parameters

  * `commandBuffer` is the command buffer into which this command will
    be recorded.
  * `queryPool` is the query pool managing the queries containing the
    desired results.
  * `firstQuery` is the initial query index.
  * `queryCount` is the number of queries.
    `firstQuery` and `queryCount` together define a range of
    queries.
  * `pDstRange` is a pointer to a `VkStridedDeviceAddressRangeKHR`
    describing a range of memory addressed with a stride that will receive
    the results of the copy command.
  * `dstFlags` is a tlink:VkAddressCommandFlagsKHR value defining the
    flags for the destination address range.
  * `queryResultFlags` is a bitmask of [VkQueryResultFlagBits](VkQueryResultFlagBits.md)
    specifying how and when results are returned.

## Description

Any results written for a query are written according to
[a layout dependent on the query type](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#queries-operation-memorylayout).

Results for any query in `queryPool` identified by `firstQuery` and
`queryCount` that is available are copied to `pDstRange`.

If `VK_QUERY_RESULT_WITH_AVAILABILITY_BIT` is set, results for all
queries in `queryPool` identified by `firstQuery` and
`queryCount` are copied to `pDstRange`, along with an extra
availability value written directly after the results of each query and
interpreted as an unsigned integer.
A value of zero indicates that the results are not yet available, otherwise
the query is complete and results are available.

If `VK_QUERY_RESULT_WITH_STATUS_BIT_KHR` is set, results for all queries
in `queryPool` identified by `firstQuery` and `queryCount` are
copied to `pDstRange`, along with an extra status value written directly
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

Results for any available query written by this command are final and
represent the final result of the query.
If `VK_QUERY_RESULT_PARTIAL_BIT` is set, then for any query that is
unavailable, an intermediate result between zero and the final result value
is written for that query.
Otherwise, any result written by this command is undefined:.

If `VK_QUERY_RESULT_64_BIT` is set, results and availability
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

This command defines an execution dependency between other query commands
that reference the same query.

The first [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes)
includes all commands which reference the queries in `queryPool`
indicated by `firstQuery` and `queryCount` that occur earlier in
[submission order](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-submission-order).
If `queryResultFlags` does not include `VK_QUERY_RESULT_WAIT_BIT`,
[vkCmdEndQueryIndexedEXT](vkCmdEndQueryIndexedEXT.md),
[vkCmdWriteTimestamp2](vkCmdWriteTimestamp2.md),
[vkCmdEndQuery](vkCmdEndQuery.md), and [vkCmdWriteTimestamp](vkCmdWriteTimestamp.md) are excluded from this
scope.

The second [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes)
includes all commands which reference the queries in `queryPool`
indicated by `firstQuery` and `queryCount` that occur later in
[submission order](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-submission-order).

The operation of this command happens after the first scope and happens
before the second scope.

`vkCmdCopyQueryPoolResultsToMemoryKHR` is considered to be a transfer
operation, and its writes to buffer memory must be synchronized using
`VK_PIPELINE_STAGE_TRANSFER_BIT` and `VK_ACCESS_TRANSFER_WRITE_BIT`
before using the results.

### Valid Usage

  * 
    If the range specified by `pDstRange` is not bound completely
    to memory when accessed, `dstFlags` must not include
    `VK_ADDRESS_COMMAND_FULLY_BOUND_BIT_KHR`
  * 
    If the buffer from which the range specified by `pDstRange` was
    queried was created with `VK_BUFFER_CREATE_PROTECTED_BIT`, and
    `protectedNoFault` is not supported,
    `dstFlags` must include
    `VK_ADDRESS_COMMAND_PROTECTED_BIT_KHR`
  * 
    If the buffer from which the range specified by `pDstRange` was
    queried was created without `VK_BUFFER_CREATE_PROTECTED_BIT`, and
    `protectedNoFault` is not supported,
    `dstFlags` must not include
    `VK_ADDRESS_COMMAND_PROTECTED_BIT_KHR`
  * 
    `dstFlags` must not include both
    `VK_ADDRESS_COMMAND_STORAGE_BUFFER_USAGE_BIT_KHR` and
    `VK_ADDRESS_COMMAND_UNKNOWN_STORAGE_BUFFER_USAGE_BIT_KHR`
  * 
    If any buffer, which is bound to a range of `VkDeviceMemory` that
    overlaps the range backing `pDstRange`, was created with
    `VK_BUFFER_USAGE_STORAGE_BUFFER_BIT`, `dstFlags` must
    include `VK_ADDRESS_COMMAND_STORAGE_BUFFER_USAGE_BIT_KHR` or
    `VK_ADDRESS_COMMAND_UNKNOWN_STORAGE_BUFFER_USAGE_BIT_KHR`
  * 
    If any buffer, which is bound to a range of `VkDeviceMemory` that
    overlaps the range backing `pDstRange`, was created without
    `VK_BUFFER_USAGE_STORAGE_BUFFER_BIT`, `dstFlags` must not
    include `VK_ADDRESS_COMMAND_STORAGE_BUFFER_USAGE_BIT_KHR`
  * 
    `dstFlags` must not include both
    `VK_ADDRESS_COMMAND_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR` and
    `VK_ADDRESS_COMMAND_UNKNOWN_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR`
  * 
    If any buffer, which is bound to a range of `VkDeviceMemory` that
    overlaps the range backing `pDstRange`, was created with
    `VK_BUFFER_USAGE_TRANSFORM_FEEDBACK_BUFFER_BIT_EXT`,
    `dstFlags` must include
    `VK_ADDRESS_COMMAND_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR` or
    `VK_ADDRESS_COMMAND_UNKNOWN_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR`
  * 
    If any buffer, which is bound to a range of `VkDeviceMemory` that
    overlaps the range backing `pDstRange`, was created without
    `VK_BUFFER_USAGE_TRANSFORM_FEEDBACK_BUFFER_BIT_EXT`,
    `dstFlags` must not include
    `VK_ADDRESS_COMMAND_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR`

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
    `VK_QUERY_TYPE_TIMESTAMP`, `queryResultFlags` must not contain
    `VK_QUERY_RESULT_PARTIAL_BIT`
  * 
    If the `queryType` used to create `queryPool` was
    `VK_QUERY_TYPE_TIME_ELAPSED_QCOM`, `queryResultFlags` must not contain
    `VK_QUERY_RESULT_PARTIAL_BIT`
or `VK_QUERY_RESULT_WITH_STATUS_BIT_KHR`
  * 
    If the `queryType` used to create `queryPool` was
    `VK_QUERY_TYPE_PERFORMANCE_QUERY_KHR`, `queryResultFlags` must not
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
    then `queryResultFlags` must not include
    `VK_QUERY_RESULT_WITH_STATUS_BIT_KHR`
  * 
    If the `queryType` used to create `queryPool` was
    `VK_QUERY_TYPE_RESULT_STATUS_ONLY_KHR`, then `queryResultFlags` must
    include `VK_QUERY_RESULT_WITH_STATUS_BIT_KHR`
  * 
    If `queryResultFlags` includes `VK_QUERY_RESULT_WITH_STATUS_BIT_KHR`,
    then it must not include `VK_QUERY_RESULT_WITH_AVAILABILITY_BIT`

  * 
    All queries used by the command must not be uninitialized when the
    command is executed
  * 
    If `VK_QUERY_RESULT_64_BIT` is not set in `queryResultFlags`
    then `pDstRange`->address and `pDstRange`->stride must be
    multiples of 4
  * 
    If `VK_QUERY_RESULT_64_BIT` is set in `queryResultFlags` then
    `pDstRange`->address and `pDstRange`->stride must be multiples
    of 8
  * 
    `pDstRange`->size must be large enough to contain the result of
    each query, as described [here](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#queries-operation-memorylayout)
  * 
    The buffer from which the range defined by `pDstRange` was queried
    must have been created with `VK_BUFFER_USAGE_TRANSFER_DST_BIT`
    usage flag
  * 
    If the `queryType` used to create `queryPool` was
    `VK_QUERY_TYPE_PERFORMANCE_QUERY_KHR`,
    `VkPhysicalDevicePerformanceQueryPropertiesKHR`::`allowCommandBufferQueryCopies`
    must be `VK_TRUE`
  * 
    `vkCmdCopyQueryPoolResultsToMemoryKHR` must not be called if the
    `queryType` used to create `queryPool` was
    `VK_QUERY_TYPE_PERFORMANCE_QUERY_INTEL`
  * 
    All queries used by the command must not be active
  * 
    All queries used by the command must have been made _available_ by
    prior executed commands
  * 
    `dstFlags` must not include
    `VK_ADDRESS_COMMAND_PROTECTED_BIT_KHR`

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `queryPool` must be a valid `VkQueryPool` handle
*  `pDstRange` must be a valid pointer to a valid `VkStridedDeviceAddressRangeKHR` structure
*  If `dstFlags` is not `0`, `dstFlags` must be a valid combination of [VkAddressCommandFlagBitsKHR](VkAddressCommandFlagBitsKHR.md) values
*  If `queryResultFlags` is not `0`, `queryResultFlags` must be a valid combination of [VkQueryResultFlagBits](VkQueryResultFlagBits.md) values
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_TRANSFER_BIT` operations
*  This command must only be called outside of a render pass instance
*  This command must not be called between suspended render pass instances
*  This command must only be called outside of a video coding scope
*  Both of `commandBuffer`, and `queryPool` must have been created, allocated, or retrieved from the same `VkDevice`

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Outside|Outside|VK_QUEUE_TRANSFER_BIT|Action
```

### Conditional Rendering
vkCmdCopyQueryPoolResultsToMemoryKHR is not affected by conditional rendering

## See Also

reflink:VK_KHR_device_address_commands, tlink:VkAddressCommandFlagsKHR, [VkCommandBuffer](VkCommandBuffer.md), `VkQueryPool`, tlink:VkQueryResultFlags, `VkStridedDeviceAddressRangeKHR`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdCopyQueryPoolResultsToMemoryKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAddressCommandFlagBitsKHR](VkAddressCommandFlagBitsKHR.md), [VkCommandBuffer](VkCommandBuffer.md), [VkQueryResultFlagBits](VkQueryResultFlagBits.md), [vkCmdEndQuery](vkCmdEndQuery.md), [vkCmdEndQueryIndexedEXT](vkCmdEndQueryIndexedEXT.md), [vkCmdWriteTimestamp](vkCmdWriteTimestamp.md), [vkCmdWriteTimestamp2](vkCmdWriteTimestamp2.md), [vkGetPhysicalDeviceQueueFamilyPerformanceQueryPassesKHR](vkGetPhysicalDeviceQueueFamilyPerformanceQueryPassesKHR.md).
