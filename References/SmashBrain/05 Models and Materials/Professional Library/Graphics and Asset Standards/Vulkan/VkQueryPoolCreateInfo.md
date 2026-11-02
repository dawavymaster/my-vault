---
title: "VkQueryPoolCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/queries.adoc"
license: "CC-BY-4.0"
---

# VkQueryPoolCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/queries.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 Intel Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkQueryPoolCreateInfo - Structure specifying parameters of a newly created query pool

## C Specification

The `VkQueryPoolCreateInfo` structure is defined as:

```c
typedef struct VkQueryPoolCreateInfo {
    VkStructureType                  sType;
    const void*                      pNext;
    VkQueryPoolCreateFlags           flags;
    VkQueryType                      queryType;
    uint32_t                         queryCount;
    VkQueryPipelineStatisticFlags    pipelineStatistics;
} VkQueryPoolCreateInfo;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of `VkQueryPoolCreateFlagBits`.
  * `queryType` is a [VkQueryType](VkQueryType.md) value specifying the type of
    queries managed by the pool.
  * `queryCount` is the number of queries managed by the pool.
  * `pipelineStatistics`
    is a bitmask of [VkQueryPipelineStatisticFlagBits](VkQueryPipelineStatisticFlagBits.md) specifying which
    counters will be returned in queries on the new pool, as described below
    in [https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#queries-pipestats](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#queries-pipestats).
    `pipelineStatistics` is ignored if `queryType` is not
    `VK_QUERY_TYPE_PIPELINE_STATISTICS`.

## Description

### Valid Usage
  * 
    If the [`pipelineStatisticsQuery`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-pipelineStatisticsQuery) feature is not enabled, `queryType`
    must not be `VK_QUERY_TYPE_PIPELINE_STATISTICS`
  * 
    If the [elapsedTimerQuery](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-elapsedTimerQuery) feature is not
    enabled, `queryType` must not be
    `VK_QUERY_TYPE_TIME_ELAPSED_QCOM`
  * 
    If the [`meshShaderQueries`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-meshShaderQueries) feature
    is not enabled, `queryType` must not be
    `VK_QUERY_TYPE_MESH_PRIMITIVES_GENERATED_EXT`
  * 
    If the [`meshShaderQueries`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-meshShaderQueries) feature
    is not enabled, and `queryType` is
    `VK_QUERY_TYPE_PIPELINE_STATISTICS`, `pipelineStatistics` must
    not contain
    `VK_QUERY_PIPELINE_STATISTIC_TASK_SHADER_INVOCATIONS_BIT_EXT` or
    `VK_QUERY_PIPELINE_STATISTIC_MESH_SHADER_INVOCATIONS_BIT_EXT`
  * 
    If `queryType` is `VK_QUERY_TYPE_PIPELINE_STATISTICS`,
    `pipelineStatistics` must be a valid combination of
    [VkQueryPipelineStatisticFlagBits](VkQueryPipelineStatisticFlagBits.md) values
  * 
    If `queryType` is `VK_QUERY_TYPE_PIPELINE_STATISTICS`,
    `pipelineStatistics` must not be zero
  * 
    If `queryType` is `VK_QUERY_TYPE_PERFORMANCE_QUERY_KHR`, the
    `pNext` chain must include a
    [VkQueryPoolPerformanceCreateInfoKHR](VkQueryPoolPerformanceCreateInfoKHR.md) structure
  * 
    `queryCount` must be greater than 0
  * 
    If `queryType` is `VK_QUERY_TYPE_RESULT_STATUS_ONLY_KHR`, then
    at least one of the queue families of the device must support
    [result status queries](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#queries-result-status-only), as indicated by
    `VkQueueFamilyQueryResultStatusPropertiesKHR`::`queryResultStatusSupport`
  * 
    If the `pNext` chain includes a [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md)
    structure and its `videoCodecOperation` member is
    `VK_VIDEO_CODEC_OPERATION_DECODE_VP9_BIT_KHR`, then the
    [`videoDecodeVP9`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-videoDecodeVP9) feature must be
    enabled
  * 
    If `queryType` is `VK_QUERY_TYPE_VIDEO_ENCODE_FEEDBACK_KHR`,
    then the `pNext` chain must include a [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md)
    structure with `videoCodecOperation` specifying an encode operation
  * 
    If `queryType` is `VK_QUERY_TYPE_VIDEO_ENCODE_FEEDBACK_KHR`,
    then the `pNext` chain must include a
    `VkQueryPoolVideoEncodeFeedbackCreateInfoKHR` structure
  * 
    If `queryType` is `VK_QUERY_TYPE_VIDEO_ENCODE_FEEDBACK_KHR`, and
    the `pNext` chain includes a [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md) structure
    and a `VkQueryPoolVideoEncodeFeedbackCreateInfoKHR` structure, then
    `VkQueryPoolVideoEncodeFeedbackCreateInfoKHR`::`encodeFeedbackFlags`
    must not contain any bits that are not set in
    [VkVideoEncodeCapabilitiesKHR](VkVideoEncodeCapabilitiesKHR.md)::`supportedEncodeFeedbackFlags`,
    as returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the
    [video profile](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-profiles) described by
    [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md) and its `pNext` chain
  * 
    If `queryType` is `VK_QUERY_TYPE_VIDEO_ENCODE_FEEDBACK_KHR` and
    the `pNext` chain includes a
    `VkQueryPoolVideoEncodeFeedbackCreateInfoKHR` structure with its
    `encodeFeedbackFlags` member containing
    `VK_VIDEO_ENCODE_FEEDBACK_AVERAGE_QUANTIZATION_BIT_KHR`,
    `VK_VIDEO_ENCODE_FEEDBACK_MIN_QUANTIZATION_BIT_KHR`,
    `VK_VIDEO_ENCODE_FEEDBACK_MAX_QUANTIZATION_BIT_KHR`,
    `VK_VIDEO_ENCODE_FEEDBACK_INTRA_PIXELS_BIT_KHR`,
    `VK_VIDEO_ENCODE_FEEDBACK_INTER_PIXELS_BIT_KHR`,
    `VK_VIDEO_ENCODE_FEEDBACK_SKIPPED_PIXELS_BIT_KHR`, or
    `VK_VIDEO_ENCODE_FEEDBACK_PICTURE_PARTITION_COUNT_BIT_KHR`, then
    [`videoEncodeFeedback2`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-videoEncodeFeedback2) must be
    enabled
  * 
    If `queryType` is `VK_QUERY_TYPE_VIDEO_ENCODE_FEEDBACK_KHR` and
    the `pNext` chain includes a
    [VkQueryPoolVideoEncodePerPartitionFeedbackCreateInfoKHR](VkQueryPoolVideoEncodePerPartitionFeedbackCreateInfoKHR.md) structure
    with a non-zero `maxPerPartitionFeedbackEntries` member, then
    [`videoEncodeFeedback2`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-videoEncodeFeedback2) must be
    enabled
  * 
    If `queryType` is `VK_QUERY_TYPE_VIDEO_ENCODE_FEEDBACK_KHR` and
    the `pNext` chain includes a
    [VkQueryPoolVideoEncodePerPartitionFeedbackCreateInfoKHR](VkQueryPoolVideoEncodePerPartitionFeedbackCreateInfoKHR.md) structure
    with a non-zero `maxPerPartitionFeedbackEntries` member, then
    [VkQueryPoolVideoEncodePerPartitionFeedbackCreateInfoKHR](VkQueryPoolVideoEncodePerPartitionFeedbackCreateInfoKHR.md)::`perPartitionEncodeFeedbackFlags`
    must not be zero
  * 
    If `queryType` is `VK_QUERY_TYPE_VIDEO_ENCODE_FEEDBACK_KHR` and
    the `pNext` chain includes a
    [VkQueryPoolVideoEncodePerPartitionFeedbackCreateInfoKHR](VkQueryPoolVideoEncodePerPartitionFeedbackCreateInfoKHR.md) structure,
    then its `maxPerPartitionFeedbackEntries` must be less than or
    equal to
    `VkVideoEncodeFeedback2CapabilitiesKHR`::`maxPerPartitionFeedbackEntries`,
    as returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the
    [video profile](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-profiles) described by
    [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md) and its `pNext` chain
  * 
    If `queryType` is `VK_QUERY_TYPE_VIDEO_ENCODE_FEEDBACK_KHR` and
    the `pNext` chain includes a
    [VkQueryPoolVideoEncodePerPartitionFeedbackCreateInfoKHR](VkQueryPoolVideoEncodePerPartitionFeedbackCreateInfoKHR.md) structure,
    then its `perPartitionEncodeFeedbackFlags` must not contain any
    bits that are not set in
    `VkVideoEncodeFeedback2CapabilitiesKHR`::`supportedPerPartitionEncodeFeedbackFlags`,
    as returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the
    [video profile](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-profiles) described by
    [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md) and its `pNext` chain
  * 
    If the `pNext` chain includes a [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md)
    structure and its `videoCodecOperation` member is
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR`, then the
    [`videoEncodeAV1`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-videoEncodeAV1) feature must be
    enabled
  * 
    If the `pNext` chain includes a
    `VkVideoEncodeProfileRgbConversionInfoVALVE` structure, then the
    [`videoEncodeRgbConversion`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-videoEncodeRgbConversion)
    feature must be enabled

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_QUERY_POOL_CREATE_INFO`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkQueryPoolPerformanceCreateInfoKHR](VkQueryPoolPerformanceCreateInfoKHR.md), `VkQueryPoolPerformanceQueryCreateInfoINTEL`, `VkQueryPoolVideoEncodeFeedbackCreateInfoKHR`, [VkQueryPoolVideoEncodePerPartitionFeedbackCreateInfoKHR](VkQueryPoolVideoEncodePerPartitionFeedbackCreateInfoKHR.md), [VkVideoDecodeAV1ProfileInfoKHR](VkVideoDecodeAV1ProfileInfoKHR.md), [VkVideoDecodeH264ProfileInfoKHR](VkVideoDecodeH264ProfileInfoKHR.md), `VkVideoDecodeH265ProfileInfoKHR`, `VkVideoDecodeUsageInfoKHR`, `VkVideoDecodeVP9ProfileInfoKHR`, `VkVideoEncodeAV1ProfileInfoKHR`, [VkVideoEncodeH264ProfileInfoKHR](VkVideoEncodeH264ProfileInfoKHR.md), `VkVideoEncodeH265ProfileInfoKHR`, [VkVideoEncodeUsageInfoKHR](VkVideoEncodeUsageInfoKHR.md), or [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `flags` is not `0`, `flags` must be a valid combination of `VkQueryPoolCreateFlagBits` values
*  `queryType` must be a valid [VkQueryType](VkQueryType.md) value

## See Also

reflink:VK_VERSION_1_0, tlink:VkQueryPipelineStatisticFlags, tlink:VkQueryPoolCreateFlags, [VkQueryType](VkQueryType.md), [VkStructureType](VkStructureType.md), [vkCreateQueryPool](vkCreateQueryPool.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkQueryPoolCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkQueryPipelineStatisticFlagBits](VkQueryPipelineStatisticFlagBits.md), [VkQueryPoolPerformanceCreateInfoKHR](VkQueryPoolPerformanceCreateInfoKHR.md), [VkQueryPoolVideoEncodePerPartitionFeedbackCreateInfoKHR](VkQueryPoolVideoEncodePerPartitionFeedbackCreateInfoKHR.md), [VkQueryType](VkQueryType.md), [VkStructureType](VkStructureType.md), [VkVideoDecodeAV1ProfileInfoKHR](VkVideoDecodeAV1ProfileInfoKHR.md), [VkVideoDecodeH264ProfileInfoKHR](VkVideoDecodeH264ProfileInfoKHR.md), [VkVideoEncodeCapabilitiesKHR](VkVideoEncodeCapabilitiesKHR.md), [VkVideoEncodeH264ProfileInfoKHR](VkVideoEncodeH264ProfileInfoKHR.md), [VkVideoEncodeUsageInfoKHR](VkVideoEncodeUsageInfoKHR.md), [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md), [vkCreateQueryPool](vkCreateQueryPool.md), [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md).
