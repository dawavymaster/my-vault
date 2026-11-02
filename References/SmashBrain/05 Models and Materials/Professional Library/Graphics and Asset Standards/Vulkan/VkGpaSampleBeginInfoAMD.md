---
title: "VkGpaSampleBeginInfoAMD"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/gpa_interface.adoc"
license: "CC-BY-4.0"
---

# VkGpaSampleBeginInfoAMD

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/gpa_interface.adoc). Copyright 2020-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkGpaSampleBeginInfoAMD - Structure specifying parameters of a GPA sample

## C Specification

The `VkGpaSampleBeginInfoAMD` structure is defined as:

```c
typedef struct VkGpaSampleBeginInfoAMD {
    VkStructureType               sType;
    const void*                   pNext;
    VkGpaSampleTypeAMD            sampleType;
    VkBool32                      sampleInternalOperations;
    VkBool32                      cacheFlushOnCounterCollection;
    VkBool32                      sqShaderMaskEnable;
    VkGpaSqShaderStageFlagsAMD    sqShaderMask;
    uint32_t                      perfCounterCount;
    const VkGpaPerfCounterAMD*    pPerfCounters;
    uint32_t                      streamingPerfTraceSampleInterval;
    VkDeviceSize                  perfCounterDeviceMemoryLimit;
    VkBool32                      sqThreadTraceEnable;
    VkBool32                      sqThreadTraceSuppressInstructionTokens;
    VkDeviceSize                  sqThreadTraceDeviceMemoryLimit;
    VkPipelineStageFlags          timingPreSample;
    VkPipelineStageFlags          timingPostSample;
} VkGpaSampleBeginInfoAMD;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `sampleType` is a `VkGpaSampleTypeAMD` value specifying the type
    of sample.
  * `sampleInternalOperations` is a boolean indicating whether internal
    driver operations are included in the results.
  * `cacheFlushOnCounterCollection` is a boolean indicating whether the
    driver should insert cache flush and invalidate events before and after
    every sample.
  * `sqShaderMaskEnable` is a boolean indicating whether
    `sqShaderMask` specifies the shader stages to sample.
    If `VK_FALSE`, all shader stages are sampled.
  * `sqShaderMask` is a bitmask of `VkGpaSqShaderStageFlagBitsAMD`
    values specifying which shader stages to sample.
    Shader stage bits that are not relevant to the specific device are
    ignored.
  * `perfCounterCount` is the number of counters in the
    `pPerfCounters` array.
  * `pPerfCounters` is a pointer to an array of
    `VkGpaPerfCounterAMD` structures specifying the counters to be
    sampled.
    If `sampleType` is `VK_GPA_SAMPLE_TYPE_CUMULATIVE_AMD`
    `pPerfCounters` specifies the counters that are sampled at the
    beginning and at the end of the sample period.
    If `sampleType` is `VK_GPA_SAMPLE_TYPE_TRACE_AMD` then the SPM
    data will be added to the samples RGP data blob.
  * `streamingPerfTraceSampleInterval` is a value specifying the period
    for SPM samples in cycles, and is ignored if `sampleType` is not
    `VK_GPA_SAMPLE_TYPE_TRACE_AMD`.
  * `perfCounterDeviceMemoryLimit` is a value specifying the maximum
    amount of GPU memory that this sample can allocate for SPM data.
    If `sampleType` is not `VK_GPA_SAMPLE_TYPE_TRACE_AMD` this value
    is ignored.
  * `sqThreadTraceEnable` is a boolean specifying whether SQTT data
    should be included.
    If `sampleType` is not `VK_GPA_SAMPLE_TYPE_TRACE_AMD` this value
    is ignored.
  * `sqThreadTraceSuppressInstructionTokens` is a boolean specifying
    whether instruction-level SQTT tokens should be captured.
    If `VK_FALSE`, the amount of sample data is significantly reduced.
    If `sampleType` is not `VK_GPA_SAMPLE_TYPE_TRACE_AMD` this value
    is ignored.
  * `sqThreadTraceDeviceMemoryLimit` is a value specifying the maximum
    amount of GPU memory in bytes that this sample can allocate for the SQTT
    buffer.
    If `0`, the maximum size to prevent dropping tokens towards the end of
    the sample is allocated.
    If `sampleType` is not `VK_GPA_SAMPLE_TYPE_TRACE_AMD` this value
    is ignored.
  * `timingPreSample` is a tlink:VkPipelineStageFlags2 mask of pipeline
    stages specifying where the begin timestamp should take place.
    If `sampleType` is not `VK_GPA_SAMPLE_TYPE_TIMING_AMD` this
    value is ignored.
  * `timingPostSample` is a tlink:VkPipelineStageFlags2 mask of pipeline
    stages specifying where the end timestamp should take place.
    If `sampleType` is not `VK_GPA_SAMPLE_TYPE_TIMING_AMD` this
    value is ignored.

## Description

### Valid Usage
  * 
    If `sampleType` is `VK_GPA_SAMPLE_TYPE_CUMULATIVE_AMD`, the
    [`VkPhysicalDeviceGpaFeaturesAMD`::`perfCounters`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-perfCounters) feature must
    be enabled
  * 
    If `sampleType` is `VK_GPA_SAMPLE_TYPE_TRACE_AMD`, at least one
    of the [`VkPhysicalDeviceGpaFeaturesAMD`::`streamingPerfCounters`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-streamingPerfCounters) or
    [`VkPhysicalDeviceGpaFeaturesAMD`::`sqThreadTracing`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-sqThreadTracing) features
    must be enabled
  * 
    If `sqThreadTraceEnable` is `VK_TRUE`, the
    [`VkPhysicalDeviceGpaFeaturesAMD`::`sqThreadTracing`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-sqThreadTracing) feature
    must be enabled

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_GPA_SAMPLE_BEGIN_INFO_AMD`
*  `pNext` must be `NULL`
*  `sampleType` must be a valid `VkGpaSampleTypeAMD` value
*  If `sqShaderMask` is not `0`, `sqShaderMask` must be a valid combination of `VkGpaSqShaderStageFlagBitsAMD` values
*  `pPerfCounters` must be a valid pointer to an array of `perfCounterCount` valid `VkGpaPerfCounterAMD` structures
*  If `timingPreSample` is not `0`, `timingPreSample` must be a valid combination of [VkPipelineStageFlagBits](VkPipelineStageFlagBits.md) values
*  If `timingPostSample` is not `0`, `timingPostSample` must be a valid combination of [VkPipelineStageFlagBits](VkPipelineStageFlagBits.md) values
*  `perfCounterCount` must be greater than `0`

## See Also

reflink:VK_AMD_gpa_interface, `VkBool32`, `VkDeviceSize`, `VkGpaPerfCounterAMD`, `VkGpaSampleTypeAMD`, tlink:VkGpaSqShaderStageFlagsAMD, tlink:VkPipelineStageFlags, [VkStructureType](VkStructureType.md), `vkCmdBeginGpaSampleAMD`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkGpaSampleBeginInfoAMD).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPipelineStageFlagBits](VkPipelineStageFlagBits.md), [VkStructureType](VkStructureType.md).
