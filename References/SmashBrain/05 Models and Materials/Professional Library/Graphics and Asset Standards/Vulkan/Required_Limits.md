---
title: "Required_Limits"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc"
license: "CC-BY-4.0"
---

# Required_Limits

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
Required_Limits - Vulkan required limit tables

## Description

The following table specifies the required: minimum/maximum for all Vulkan
graphics implementations.
Where a limit corresponds to a fine-grained device feature which is
optional:, the feature name is listed with two required: limits, one when
the feature is supported and one when it is not supported.
If an implementation supports a feature, the limits reported are the same
whether or not the feature is enabled.

### Required Limit Types
```text
| Type                     | Limit                                      | Feature
| `uint32_t`            | `maxImageDimension1D`                  | -
| `uint32_t`            | `maxImageDimension2D`                  | -
| `uint32_t`            | `maxImageDimension3D`                  | -
| `uint32_t`            | `maxImageDimensionCube`                | -
| `uint32_t`            | `maxImageArrayLayers`                  | -
| `uint32_t`            | `maxTexelBufferElements`               | -
| `uint32_t`            | `maxUniformBufferRange`                | -
| `uint32_t`            | `maxStorageBufferRange`                | -
| `uint32_t`            | `maxPushConstantsSize`                 | -
| `uint32_t`            | `maxMemoryAllocationCount`             | -
| `uint32_t`            | `maxSamplerAllocationCount`            | -
| `VkDeviceSize`    | `bufferImageGranularity`               | -
| `VkDeviceSize`    | `sparseAddressSpaceSize`               | `sparseBinding`
| `uint32_t`            | `maxBoundDescriptorSets`               | -
| `uint32_t`            | `maxPerStageDescriptorSamplers`        | -
| `uint32_t`            | `maxPerStageDescriptorUniformBuffers`  | -
| `uint32_t`            | `maxPerStageDescriptorStorageBuffers`  | -
| `uint32_t`            | `maxPerStageDescriptorSampledImages`   | -
| `uint32_t`            | `maxPerStageDescriptorStorageImages`   | -
| `uint32_t`            | `maxPerStageDescriptorInputAttachments`| -
| `uint32_t`            | `maxPerStageResources`                 | -
| `uint32_t`            | `maxDescriptorSetSamplers`             | -
| `uint32_t`            | `maxDescriptorSetUniformBuffers`       | -
| `uint32_t`            | `maxDescriptorSetUniformBuffersDynamic`| -
| `uint32_t`            | `maxDescriptorSetStorageBuffers`       | -
| `uint32_t`            | `maxDescriptorSetStorageBuffersDynamic`| -
| `uint32_t`            | `maxDescriptorSetSampledImages`        | -
| `uint32_t`            | `maxDescriptorSetStorageImages`        | -
| `uint32_t`            | `maxDescriptorSetInputAttachments`     | -
| `uint32_t`            | `maxVertexInputAttributes`             | -
| `uint32_t`            | `maxVertexInputBindings`               | -
| `uint32_t`            | `maxVertexInputAttributeOffset`        | -
| `uint32_t`            | `maxVertexInputBindingStride`          | -
| `uint32_t`            | `maxVertexOutputComponents`            | -
| `uint32_t`            | `maxTessellationGenerationLevel`       | `tessellationShader`
| `uint32_t`            | `maxTessellationPatchSize`             | `tessellationShader`
| `uint32_t`            | `maxTessellationControlPerVertexInputComponents`  | `tessellationShader`
| `uint32_t`            | `maxTessellationControlPerVertexOutputComponents` | `tessellationShader`
| `uint32_t`            | `maxTessellationControlPerPatchOutputComponents`  | `tessellationShader`
| `uint32_t`            | `maxTessellationControlTotalOutputComponents`     | `tessellationShader`
| `uint32_t`            | `maxTessellationEvaluationInputComponents`        | `tessellationShader`
| `uint32_t`            | `maxTessellationEvaluationOutputComponents`       | `tessellationShader`
| `uint32_t`            | `maxGeometryShaderInvocations`         | `geometryShader`
| `uint32_t`            | `maxGeometryInputComponents`           | `geometryShader`
| `uint32_t`            | `maxGeometryOutputComponents`          | `geometryShader`
| `uint32_t`            | `maxGeometryOutputVertices`            | `geometryShader`
| `uint32_t`            | `maxGeometryTotalOutputComponents`     | `geometryShader`
| `uint32_t`            | `maxFragmentInputComponents`           | -
| `uint32_t`            | `maxFragmentOutputAttachments`         | -
| `uint32_t`            | `maxFragmentDualSrcAttachments`        | `dualSrcBlend`
| `uint32_t`            | `maxFragmentCombinedOutputResources`   | -
| `uint32_t`            | `maxComputeSharedMemorySize`           | -
| 3 {times} `uint32_t`  | `maxComputeWorkGroupCount`             | -
| `uint32_t`            | `maxComputeWorkGroupInvocations`       | -
| 3 {times} `uint32_t`  | `maxComputeWorkGroupSize`              | -
| `uint32_t`            | `subPixelPrecisionBits`                | -
| `uint32_t`            | `subTexelPrecisionBits`                | -
| `uint32_t`            | `mipmapPrecisionBits`                  | -
| `uint32_t`            | `maxDrawIndexedIndexValue`             | `fullDrawIndexUint32`
| `uint32_t`            | `maxDrawIndirectCount`                 | `multiDrawIndirect`
| `float`               | `maxSamplerLodBias`                    | -
| `float`               | `maxSamplerAnisotropy`                 | `samplerAnisotropy`
| `uint32_t`            | `maxViewports`                         | `multiViewport`
| 2 {times} `uint32_t`  | `maxViewportDimensions`                | -
| 2 {times} `float`     | `viewportBoundsRange`                  | -
| `uint32_t`            | `viewportSubPixelBits`                 | -
| `size_t`              | `minMemoryMapAlignment`                | -
| `VkDeviceSize`    | `minTexelBufferOffsetAlignment`        | -
| `VkDeviceSize`    | `minUniformBufferOffsetAlignment`      | -
| `VkDeviceSize`    | `minStorageBufferOffsetAlignment`      | -
| `int32_t`             | `minTexelOffset`                       | -
| `uint32_t`            | `maxTexelOffset`                       | -
| `int32_t`             | `minTexelGatherOffset`                 | `shaderImageGatherExtended`
| `uint32_t`            | `maxTexelGatherOffset`                 | `shaderImageGatherExtended`
| `float`               | `minInterpolationOffset`               | `sampleRateShading`
| `float`               | `maxInterpolationOffset`               | `sampleRateShading`
| `uint32_t`            | `subPixelInterpolationOffsetBits`      | `sampleRateShading`
| `uint32_t`            | `maxFramebufferWidth`                  | -
| `uint32_t`            | `maxFramebufferHeight`                 | -
| `uint32_t`            | `maxFramebufferLayers`                 |
-
| tlink:VkSampleCountFlags | `framebufferColorSampleCounts`         | -
| tlink:VkSampleCountFlags | `framebufferIntegerColorSampleCounts`  | -
| tlink:VkSampleCountFlags | `framebufferDepthSampleCounts`         | -
| tlink:VkSampleCountFlags | `framebufferStencilSampleCounts`       | -
| tlink:VkSampleCountFlags | `framebufferNoAttachmentsSampleCounts` | -
| `uint32_t`            | `maxColorAttachments`                  | -
| tlink:VkSampleCountFlags | `sampledImageColorSampleCounts`        | -
| tlink:VkSampleCountFlags | `sampledImageIntegerSampleCounts`      | -
| tlink:VkSampleCountFlags | `sampledImageDepthSampleCounts`        | -
| tlink:VkSampleCountFlags | `sampledImageStencilSampleCounts`      | -
| tlink:VkSampleCountFlags | `storageImageSampleCounts`             | `shaderStorageImageMultisample`
| `uint32_t`            | `maxSampleMaskWords`                   | -
| `VkBool32`        | `timestampComputeAndGraphics`          | -
| `float`               | `timestampPeriod`                      | -
| `uint32_t`            | `maxClipDistances`                     | `shaderClipDistance`
| `uint32_t`            | `maxCullDistances`                     | `shaderCullDistance`
| `uint32_t`            | `maxCombinedClipAndCullDistances`      | `shaderCullDistance`
| `uint32_t`            | `discreteQueuePriorities`              | -
| 2 {times} `float`     | `pointSizeRange`                       | `largePoints`
| 2 {times} `float`     | `lineWidthRange`                       | `wideLines`
| `float`               | `pointSizeGranularity`                 | `largePoints`
| `float`               | `lineWidthGranularity`                 | `wideLines`
| `VkBool32`        | `strictLines`                          | -
| `VkBool32`        | `standardSampleLocations`              | -
| `VkDeviceSize`    | `optimalBufferCopyOffsetAlignment`     | -
| `VkDeviceSize`    | `optimalBufferCopyRowPitchAlignment`   | -
| `VkDeviceSize`    | `nonCoherentAtomSize`                  | -
| `uint32_t`            | `maxDiscardRectangles`                 | ``VK_EXT_discard_rectangles``
| `VkBool32`        | `filterMinmaxSingleComponentFormats`   |
`[`samplerFilterMinmax`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-samplerFilterMinmax)` 
``VK_EXT_sampler_filter_minmax``
| `VkBool32`        | `filterMinmaxImageComponentMapping`    |
`[`samplerFilterMinmax`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-samplerFilterMinmax)` 
``VK_EXT_sampler_filter_minmax``
| `VkDeviceSize`    | `maxBufferSize`                        | `[`maintenance4`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance4)`
| `float`           | `primitiveOverestimationSize`                 | ``VK_EXT_conservative_rasterization``
| `float`           | `maxExtraPrimitiveOverestimationSize`         | ``VK_EXT_conservative_rasterization``
| `float`           | `extraPrimitiveOverestimationSizeGranularity` | ``VK_EXT_conservative_rasterization``
| `VkBool32`        | `degenerateTrianglesRasterized`                | ``VK_EXT_conservative_rasterization``
| `VkBool32`        | `degenerateLinesRasterized`                   | ``VK_EXT_conservative_rasterization``
| `VkBool32`        | `fullyCoveredFragmentShaderInputVariable`     | ``VK_EXT_conservative_rasterization``
| `VkBool32`        | `conservativeRasterizationPostDepthCoverage`  | ``VK_EXT_conservative_rasterization``
| `uint32_t`     | `maxUpdateAfterBindDescriptorsInAllPools`             | `[`descriptorIndexing`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorIndexing)`
| `VkBool32` | `shaderUniformBufferArrayNonUniformIndexingNative`    | -
| `VkBool32` | `shaderSampledImageArrayNonUniformIndexingNative`     | -
| `VkBool32` | `shaderStorageBufferArrayNonUniformIndexingNative`    | -
| `VkBool32` | `shaderStorageImageArrayNonUniformIndexingNative`     | -
| `VkBool32` | `shaderInputAttachmentArrayNonUniformIndexingNative`  | -
| `uint32_t`     | `maxPerStageDescriptorUpdateAfterBindSamplers`        | `[`descriptorIndexing`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorIndexing)`
| `uint32_t`     | `maxPerStageDescriptorUpdateAfterBindUniformBuffers`  | `[`descriptorIndexing`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorIndexing)`
| `uint32_t`     | `maxPerStageDescriptorUpdateAfterBindStorageBuffers`  | `[`descriptorIndexing`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorIndexing)`
| `uint32_t`     | `maxPerStageDescriptorUpdateAfterBindSampledImages`   | `[`descriptorIndexing`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorIndexing)`
| `uint32_t`     | `maxPerStageDescriptorUpdateAfterBindStorageImages`   | `[`descriptorIndexing`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorIndexing)`
| `uint32_t`     | `maxPerStageDescriptorUpdateAfterBindInputAttachments`| `[`descriptorIndexing`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorIndexing)`
| `uint32_t`     | `maxPerStageUpdateAfterBindResources`                 | `[`descriptorIndexing`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorIndexing)`
| `uint32_t`     | `maxDescriptorSetUpdateAfterBindSamplers`             | `[`descriptorIndexing`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorIndexing)`
| `uint32_t`     | `maxDescriptorSetUpdateAfterBindUniformBuffers`       | `[`descriptorIndexing`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorIndexing)`
| `uint32_t`     | `maxDescriptorSetUpdateAfterBindUniformBuffersDynamic`| `[`descriptorIndexing`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorIndexing)`
| `uint32_t`     | `maxDescriptorSetUpdateAfterBindStorageBuffers`       | `[`descriptorIndexing`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorIndexing)`
| `uint32_t`     | `maxDescriptorSetUpdateAfterBindStorageBuffersDynamic`| `[`descriptorIndexing`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorIndexing)`
| `uint32_t`     | `maxDescriptorSetUpdateAfterBindSampledImages`        | `[`descriptorIndexing`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorIndexing)`
| `uint32_t`     | `maxDescriptorSetUpdateAfterBindStorageImages`        | `[`descriptorIndexing`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorIndexing)`
| `uint32_t`     | `maxDescriptorSetUpdateAfterBindInputAttachments`     | `[`descriptorIndexing`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorIndexing)`
| `uint32_t`     | `maxInlineUniformBlockSize`                               |`[`inlineUniformBlock`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-inlineUniformBlock)`
| `uint32_t`     | `maxPerStageDescriptorInlineUniformBlocks`                |`[`inlineUniformBlock`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-inlineUniformBlock)`
| `uint32_t`     | `maxPerStageDescriptorUpdateAfterBindInlineUniformBlocks` |`[`inlineUniformBlock`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-inlineUniformBlock)`
| `uint32_t`     | `maxDescriptorSetInlineUniformBlocks`                     |`[`inlineUniformBlock`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-inlineUniformBlock)`
| `uint32_t`     | `maxDescriptorSetUpdateAfterBindInlineUniformBlocks`      |`[`inlineUniformBlock`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-inlineUniformBlock)`
| `uint32_t`     | `maxInlineUniformTotalSize`                               |`[`inlineUniformBlock`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-inlineUniformBlock)`
| `uint32_t`            | `maxVertexAttribDivisor`               | Vulkan 1.4, `VK_KHR_vertex_attribute_divisor`, `VK_EXT_vertex_attribute_divisor`
| `uint32_t`            | [VkPhysicalDeviceMeshShaderPropertiesNV](VkPhysicalDeviceMeshShaderPropertiesNV.md)::`maxDrawMeshTasksCount`               | ``VK_NV_mesh_shader``
| `uint32_t`            | [VkPhysicalDeviceMeshShaderPropertiesNV](VkPhysicalDeviceMeshShaderPropertiesNV.md)::`maxTaskWorkGroupInvocations`         | ``VK_NV_mesh_shader``
| 3 {times} `uint32_t`  | [VkPhysicalDeviceMeshShaderPropertiesNV](VkPhysicalDeviceMeshShaderPropertiesNV.md)::`maxTaskWorkGroupSize`                | ``VK_NV_mesh_shader``
| `uint32_t`            | [VkPhysicalDeviceMeshShaderPropertiesNV](VkPhysicalDeviceMeshShaderPropertiesNV.md)::`maxTaskTotalMemorySize`              | ``VK_NV_mesh_shader``
| `uint32_t`            | [VkPhysicalDeviceMeshShaderPropertiesNV](VkPhysicalDeviceMeshShaderPropertiesNV.md)::`maxTaskOutputCount`                  | ``VK_NV_mesh_shader``
| `uint32_t`            | [VkPhysicalDeviceMeshShaderPropertiesNV](VkPhysicalDeviceMeshShaderPropertiesNV.md)::`maxMeshWorkGroupInvocations`         | ``VK_NV_mesh_shader``
| 3 {times} `uint32_t`  | [VkPhysicalDeviceMeshShaderPropertiesNV](VkPhysicalDeviceMeshShaderPropertiesNV.md)::`maxMeshWorkGroupSize`                | ``VK_NV_mesh_shader``
| `uint32_t`            | [VkPhysicalDeviceMeshShaderPropertiesNV](VkPhysicalDeviceMeshShaderPropertiesNV.md)::`maxMeshTotalMemorySize`              | ``VK_NV_mesh_shader``
| `uint32_t`            | [VkPhysicalDeviceMeshShaderPropertiesNV](VkPhysicalDeviceMeshShaderPropertiesNV.md)::`maxMeshOutputVertices`               | ``VK_NV_mesh_shader``
| `uint32_t`            | [VkPhysicalDeviceMeshShaderPropertiesNV](VkPhysicalDeviceMeshShaderPropertiesNV.md)::`maxMeshOutputPrimitives`             | ``VK_NV_mesh_shader``
| `uint32_t`            | [VkPhysicalDeviceMeshShaderPropertiesNV](VkPhysicalDeviceMeshShaderPropertiesNV.md)::`maxMeshMultiviewViewCount`           | ``VK_NV_mesh_shader``
| `uint32_t`            | [VkPhysicalDeviceMeshShaderPropertiesNV](VkPhysicalDeviceMeshShaderPropertiesNV.md)::`meshOutputPerVertexGranularity`      | ``VK_NV_mesh_shader``
| `uint32_t`            | [VkPhysicalDeviceMeshShaderPropertiesNV](VkPhysicalDeviceMeshShaderPropertiesNV.md)::`meshOutputPerPrimitiveGranularity`   | ``VK_NV_mesh_shader``
| `uint32_t`            | [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxTaskWorkGroupTotalCount`                 | ``VK_EXT_mesh_shader``
| 3 {times} `uint32_t`  | [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxTaskWorkGroupCount`                      | ``VK_EXT_mesh_shader``
| `uint32_t`            | [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxTaskWorkGroupInvocations`                | ``VK_EXT_mesh_shader``
| 3 {times} `uint32_t`  | [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxTaskWorkGroupSize`                       | ``VK_EXT_mesh_shader``
| `uint32_t`            | [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxTaskPayloadSize`                         | ``VK_EXT_mesh_shader``
| `uint32_t`            | [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxTaskSharedMemorySize`                    | ``VK_EXT_mesh_shader``
| `uint32_t`            | [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxTaskPayloadAndSharedMemorySize`          | ``VK_EXT_mesh_shader``
| `uint32_t`            | [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxMeshWorkGroupTotalCount`                 | ``VK_EXT_mesh_shader``
| 3 {times} `uint32_t`  | [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxMeshWorkGroupCount`                      | ``VK_EXT_mesh_shader``
| `uint32_t`            | [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxMeshWorkGroupInvocations`                | ``VK_EXT_mesh_shader``
| 3 {times} `uint32_t`  | [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxMeshWorkGroupSize`                       | ``VK_EXT_mesh_shader``
| `uint32_t`            | [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxMeshSharedMemorySize`                    | ``VK_EXT_mesh_shader``
| `uint32_t`            | [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxMeshPayloadAndSharedMemorySize`          | ``VK_EXT_mesh_shader``
| `uint32_t`            | [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxMeshOutputMemorySize`                    | ``VK_EXT_mesh_shader``
| `uint32_t`            | [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxMeshPayloadAndOutputMemorySize`          | ``VK_EXT_mesh_shader``
| `uint32_t`            | [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxMeshOutputComponents`                    | ``VK_EXT_mesh_shader``
| `uint32_t`            | [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxMeshOutputVertices`                      | ``VK_EXT_mesh_shader``
| `uint32_t`            | [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxMeshOutputPrimitives`                    | ``VK_EXT_mesh_shader``
| `uint32_t`            | [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxMeshOutputLayers`                        | ``VK_EXT_mesh_shader``
| `uint32_t`            | [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxMeshMultiviewViewCount`                  | ``VK_EXT_mesh_shader``
| `uint32_t`            | [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`meshOutputPerVertexGranularity`             | ``VK_EXT_mesh_shader``
| `uint32_t`            | [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`meshOutputPerPrimitiveGranularity`          | ``VK_EXT_mesh_shader``
| `uint32_t`            | [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxPreferredTaskWorkGroupInvocations`       | ``VK_EXT_mesh_shader``
| `uint32_t`            | [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxPreferredMeshWorkGroupInvocations`       | ``VK_EXT_mesh_shader``
| `VkBool32`        | [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`prefersLocalInvocationVertexOutput`         | ``VK_EXT_mesh_shader``
| `VkBool32`        | [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`prefersLocalInvocationPrimitiveOutput`      | ``VK_EXT_mesh_shader``
| `VkBool32`        | [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`prefersCompactVertexOutput`                 | ``VK_EXT_mesh_shader``
| `VkBool32`        | [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`prefersCompactPrimitiveOutput`              | ``VK_EXT_mesh_shader``
| `uint32_t`            | `maxTransformFeedbackStreams`                 | ``VK_EXT_transform_feedback``
| `uint32_t`            | `maxTransformFeedbackBuffers`                 | ``VK_EXT_transform_feedback``
| `VkDeviceSize`    | `maxTransformFeedbackBufferSize`              | ``VK_EXT_transform_feedback``
| `uint32_t`            | `maxTransformFeedbackStreamDataSize`          | ``VK_EXT_transform_feedback``
| `uint32_t`            | `maxTransformFeedbackBufferDataSize`          | ``VK_EXT_transform_feedback``
| `uint32_t`            | `maxTransformFeedbackBufferDataStride`        | ``VK_EXT_transform_feedback``
| `VkBool32`        | `transformFeedbackQueries`                    | ``VK_EXT_transform_feedback``
| `VkBool32`        | `transformFeedbackStreamsLinesTriangles`      | ``VK_EXT_transform_feedback``
| `VkBool32`        | `transformFeedbackRasterizationStreamSelect`  | ``VK_EXT_transform_feedback``
| `VkBool32`        | `transformFeedbackDraw`                       | ``VK_EXT_transform_feedback``
| `uint32_t`            | `splitBarrierReservedSharedMemory`         | `[`shaderSplitBarrier`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderSplitBarrier)`
| `VkExtent2D`         | `minFragmentDensityTexelSize`         | `[`fragmentDensityMap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-fragmentDensityMap)`
| `VkExtent2D`         | `maxFragmentDensityTexelSize`         | `[`fragmentDensityMap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-fragmentDensityMap)`
| `VkBool32`        | `fragmentDensityInvocations`          | `[`fragmentDensityMap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-fragmentDensityMap)`
| `VkBool32`        | `subsampledLoads`                           | ``VK_EXT_fragment_density_map2``
| `VkBool32`        | `subsampledCoarseReconstructionEarlyAccess` | ``VK_EXT_fragment_density_map2``
| `uint32_t`            | `maxSubsampledArrayLayers`                  | ``VK_EXT_fragment_density_map2``
| `uint32_t`            | `maxDescriptorSetSubsampledSamplers`        | ``VK_EXT_fragment_density_map2``
| `VkExtent2D`         | `fragmentDensityOffsetGranularity`    | `[`fragmentDensityMapOffset`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-fragmentDensityMapOffset)`
| `uint32_t`         | `maxFragmentDensityMapLayers`    | `[`fragmentDensityMapLayered`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-fragmentDensityMapLayered)`
| `uint32_t`            | `maxGeometryCount`                         | ``VK_NV_ray_tracing``, ``VK_KHR_acceleration_structure``
| `uint32_t`            | `maxInstanceCount`                         | ``VK_NV_ray_tracing``, ``VK_KHR_acceleration_structure``
| `uint32_t`            | `maxVerticesPerCluster`                        | `[`clusterAccelerationStructure`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-clusterAccelerationStructure)`
| `uint32_t`            | `maxTrianglesPerCluster`                       | `[`clusterAccelerationStructure`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-clusterAccelerationStructure)`
| `uint32_t`            | `clusterScratchByteAlignment`                  | `[`clusterAccelerationStructure`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-clusterAccelerationStructure)`
| `uint32_t`            | `clusterByteAlignment`                         | `[`clusterAccelerationStructure`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-clusterAccelerationStructure)`
| `uint32_t`            | `clusterTemplateByteAlignment`                 | `[`clusterAccelerationStructure`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-clusterAccelerationStructure)`
| `uint32_t`            | `clusterBottomLevelByteAlignment`              | `[`clusterAccelerationStructure`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-clusterAccelerationStructure)`
| `uint32_t`            | `clusterTemplateBoundsByteAlignment`           | `[`clusterAccelerationStructure`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-clusterAccelerationStructure)`
| `uint32_t`            | `maxClusterGeometryIndex`                      | `[`clusterAccelerationStructure`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-clusterAccelerationStructure)`
| `uint32_t`            | `shaderGroupHandleSize`                    | ``VK_NV_ray_tracing``, ``VK_KHR_ray_tracing_pipeline``
| `uint32_t`            | `maxShaderGroupStride`                     | ``VK_NV_ray_tracing``, ``VK_KHR_ray_tracing_pipeline``
| `uint32_t`            | `shaderGroupBaseAlignment`                 | ``VK_NV_ray_tracing``, ``VK_KHR_ray_tracing_pipeline``
| `uint32_t`            | `maxRecursionDepth`                        | ``VK_NV_ray_tracing``
| `uint32_t`            | `maxTriangleCount`                         | ``VK_NV_ray_tracing``
| `uint32_t`            | `maxPerStageDescriptorAccelerationStructures`
                                                                            | ``VK_KHR_acceleration_structure``
| `uint32_t`            | `maxPerStageDescriptorUpdateAfterBindAccelerationStructures`
                                                                            | ``VK_KHR_acceleration_structure``
| `uint32_t`            | `maxDescriptorSetAccelerationStructures`   | ``VK_NV_ray_tracing``, ``VK_KHR_acceleration_structure``
| `uint32_t`            | `maxDescriptorSetUpdateAfterBindAccelerationStructures`
                                                                            | ``VK_KHR_acceleration_structure``
| `uint32_t`            | `minAccelerationStructureScratchOffsetAlignment`
                                                                            | ``VK_KHR_acceleration_structure``
| `uint32_t`            | `maxRayRecursionDepth`                     | ``VK_KHR_ray_tracing_pipeline``
| `uint32_t`            | `shaderGroupHandleCaptureReplaySize`       | ``VK_KHR_ray_tracing_pipeline``
| `uint32_t`            | `maxRayDispatchInvocationCount`            | ``VK_KHR_ray_tracing_pipeline``
| `uint32_t`            | `shaderGroupHandleAlignment`               | ``VK_KHR_ray_tracing_pipeline``
| `uint32_t`            | `maxRayHitAttributeSize`                   | ``VK_KHR_ray_tracing_pipeline``
| `uint32_t`            | `maxPartitionCount`                        | `[`partitionedAccelerationStructure`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-partitionedAccelerationStructure)`
| `uint64_t`            | `maxTimelineSemaphoreValueDifference`      | `[`timelineSemaphore`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-timelineSemaphore)`
| `uint32_t`            | `lineSubPixelPrecisionBits`                | Vulkan 1.4, `VK_KHR_line_rasterization`, `VK_EXT_line_rasterization`
| `uint32_t`            | `maxCustomBorderColorSamplers`             | ``VK_EXT_custom_border_color``
| `VkDeviceSize`    | `robustStorageBufferAccessSizeAlignment`   | ``VK_EXT_robustness2``, ``VK_KHR_robustness2``
| `VkDeviceSize`    | `robustUniformBufferAccessSizeAlignment`   | ``VK_EXT_robustness2``, ``VK_KHR_robustness2``
| 2 {times} `uint32_t`       | `minFragmentShadingRateAttachmentTexelSize`           | `[`attachmentFragmentShadingRate`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-attachmentFragmentShadingRate)`
| 2 {times} `uint32_t`       | `maxFragmentShadingRateAttachmentTexelSize`           | `[`attachmentFragmentShadingRate`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-attachmentFragmentShadingRate)`
| `uint32_t`                 | `maxFragmentShadingRateAttachmentTexelSizeAspectRatio` | `[`attachmentFragmentShadingRate`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-attachmentFragmentShadingRate)`
| `VkBool32`             | `primitiveFragmentShadingRateWithMultipleViewports`   | `[`primitiveFragmentShadingRate`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-primitiveFragmentShadingRate)`
| `VkBool32`             | `layeredShadingRateAttachments`                       | `[`attachmentFragmentShadingRate`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-attachmentFragmentShadingRate)`
| `VkBool32`             | `fragmentShadingRateNonTrivialCombinerOps`            | `[`pipelineFragmentShadingRate`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-pipelineFragmentShadingRate)`
| 2 {times} `uint32_t`       | `maxFragmentSize`                                     | `[`pipelineFragmentShadingRate`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-pipelineFragmentShadingRate)`
| `uint32_t`                 | `maxFragmentSizeAspectRatio`                          | `[`pipelineFragmentShadingRate`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-pipelineFragmentShadingRate)`
| `uint32_t`                 | `maxFragmentShadingRateCoverageSamples`               | `[`pipelineFragmentShadingRate`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-pipelineFragmentShadingRate)`
| [VkSampleCountFlagBits](VkSampleCountFlagBits.md)   | `maxFragmentShadingRateRasterizationSamples`          | `[`pipelineFragmentShadingRate`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-pipelineFragmentShadingRate)`
| `VkBool32`             | `fragmentShadingRateWithShaderDepthStencilWrites`     | `[`pipelineFragmentShadingRate`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-pipelineFragmentShadingRate)`
| `VkBool32`             | `fragmentShadingRateWithSampleMask`                   | `[`pipelineFragmentShadingRate`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-pipelineFragmentShadingRate)`
| `VkBool32`             | `fragmentShadingRateWithShaderSampleMask`             | `[`pipelineFragmentShadingRate`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-pipelineFragmentShadingRate)`
| `VkBool32`             | `fragmentShadingRateWithConservativeRasterization`    | `[`pipelineFragmentShadingRate`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-pipelineFragmentShadingRate)`
| `VkBool32`             | `fragmentShadingRateWithFragmentShaderInterlock`      | `[`pipelineFragmentShadingRate`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-pipelineFragmentShadingRate)`
| `VkBool32`             | `fragmentShadingRateWithCustomSampleLocations`        | `[`pipelineFragmentShadingRate`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-pipelineFragmentShadingRate)`
| `VkBool32`             | `fragmentShadingRateStrictMultiplyCombiner`           | `[`pipelineFragmentShadingRate`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-pipelineFragmentShadingRate)`
| [VkSampleCountFlagBits](VkSampleCountFlagBits.md)   | `maxFragmentShadingRateInvocationCount`               | `[`supersampleFragmentShadingRates`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-supersampleFragmentShadingRates)`
| `VkBool32`       | `combinedImageSamplerDescriptorSingleArray`          | `link:VK_EXT_descriptor_buffer.html[VK_EXT_descriptor_buffer^]`
| `VkBool32`       | `bufferlessPushDescriptors`            | `link:VK_EXT_descriptor_buffer.html[VK_EXT_descriptor_buffer^]`
| `VkBool32`       | `allowSamplerImageViewPostSubmitCreation`     | `link:VK_EXT_descriptor_buffer.html[VK_EXT_descriptor_buffer^]`
| `VkDeviceSize`   | `descriptorBufferOffsetAlignment`             | `link:VK_EXT_descriptor_buffer.html[VK_EXT_descriptor_buffer^]`
| `uint32_t`           | `maxDescriptorBufferBindings`                 | `link:VK_EXT_descriptor_buffer.html[VK_EXT_descriptor_buffer^]`
| `uint32_t`           | `maxResourceDescriptorBufferBindings`         | `link:VK_EXT_descriptor_buffer.html[VK_EXT_descriptor_buffer^]`
| `uint32_t`           | `maxSamplerDescriptorBufferBindings`          | `link:VK_EXT_descriptor_buffer.html[VK_EXT_descriptor_buffer^]`
| `uint32_t`           | `maxEmbeddedImmutableSamplerBindings`         | `link:VK_EXT_descriptor_buffer.html[VK_EXT_descriptor_buffer^]`
| `uint32_t`           | `maxEmbeddedImmutableSamplers`                | `link:VK_EXT_descriptor_buffer.html[VK_EXT_descriptor_buffer^]`
| `size_t`             | `bufferCaptureReplayDescriptorDataSize`       | `link:VK_EXT_descriptor_buffer.html[VK_EXT_descriptor_buffer^]`
| `size_t`             | `imageCaptureReplayDescriptorDataSize`        | `link:VK_EXT_descriptor_buffer.html[VK_EXT_descriptor_buffer^]`
| `size_t`             | `imageViewCaptureReplayDescriptorDataSize`    | `link:VK_EXT_descriptor_buffer.html[VK_EXT_descriptor_buffer^]`
| `size_t`             | `samplerCaptureReplayDescriptorDataSize`      | `link:VK_EXT_descriptor_buffer.html[VK_EXT_descriptor_buffer^]`
| `size_t`             | `accelerationStructureCaptureReplayDescriptorDataSize`      | `link:VK_EXT_descriptor_buffer.html[VK_EXT_descriptor_buffer^]`
| `size_t`             | `samplerDescriptorSize`                       | `link:VK_EXT_descriptor_buffer.html[VK_EXT_descriptor_buffer^]`
| `size_t`             | `combinedImageSamplerDescriptorSize`          | `link:VK_EXT_descriptor_buffer.html[VK_EXT_descriptor_buffer^]`
| `size_t`             | `sampledImageDescriptorSize`                  | `link:VK_EXT_descriptor_buffer.html[VK_EXT_descriptor_buffer^]`
| `size_t`             | `storageImageDescriptorSize`                  | `link:VK_EXT_descriptor_buffer.html[VK_EXT_descriptor_buffer^]`
| `size_t`             | `uniformTexelBufferDescriptorSize`            | `link:VK_EXT_descriptor_buffer.html[VK_EXT_descriptor_buffer^]`
| `size_t`             | `robustUniformTexelBufferDescriptorSize`      | `link:VK_EXT_descriptor_buffer.html[VK_EXT_descriptor_buffer^]`
| `size_t`             | `storageTexelBufferDescriptorSize`            | `link:VK_EXT_descriptor_buffer.html[VK_EXT_descriptor_buffer^]`
| `size_t`             | `robustStorageTexelBufferDescriptorSize`      | `link:VK_EXT_descriptor_buffer.html[VK_EXT_descriptor_buffer^]`
| `size_t`             | `uniformBufferDescriptorSize`                 | `link:VK_EXT_descriptor_buffer.html[VK_EXT_descriptor_buffer^]`
| `size_t`             | `robustUniformBufferDescriptorSize`           | `link:VK_EXT_descriptor_buffer.html[VK_EXT_descriptor_buffer^]`
| `size_t`             | `storageBufferDescriptorSize`                 | `link:VK_EXT_descriptor_buffer.html[VK_EXT_descriptor_buffer^]`
| `size_t`             | `robustStorageBufferDescriptorSize`           | `link:VK_EXT_descriptor_buffer.html[VK_EXT_descriptor_buffer^]`
| `size_t`             | `inputAttachmentDescriptorSize`               | `link:VK_EXT_descriptor_buffer.html[VK_EXT_descriptor_buffer^]`
| `size_t`             | `accelerationStructureDescriptorSize`         | `link:VK_EXT_descriptor_buffer.html[VK_EXT_descriptor_buffer^]`
| `VkDeviceSize`   | `maxSamplerDescriptorBufferRange`             | `link:VK_EXT_descriptor_buffer.html[VK_EXT_descriptor_buffer^]`
| `VkDeviceSize`   | `maxResourceDescriptorBufferRange`            | `link:VK_EXT_descriptor_buffer.html[VK_EXT_descriptor_buffer^]`
| `VkDeviceSize`   | `samplerDescriptorBufferAddressSpaceSize`     | `link:VK_EXT_descriptor_buffer.html[VK_EXT_descriptor_buffer^]`
| `VkDeviceSize`   | `resourceDescriptorBufferAddressSpaceSize`    | `link:VK_EXT_descriptor_buffer.html[VK_EXT_descriptor_buffer^]`
| `VkDeviceSize`   | `descriptorBufferAddressSpaceSize`            | `link:VK_EXT_descriptor_buffer.html[VK_EXT_descriptor_buffer^]`
| `size_t`             | `combinedImageSamplerDensityMapDescriptorSize`          | `link:VK_EXT_descriptor_buffer.html[VK_EXT_descriptor_buffer^]`
| `uint32_t`                 | `maxSubpassShadingWorkgroupSizeAspectRatio` | `[`subpassShading`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-subpassShading)`
| `VkBool32`             | `graphicsPipelineLibraryFastLinking`                  | `[`graphicsPipelineLibrary`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-graphicsPipelineLibrary)`
| `VkBool32`             | `graphicsPipelineLibraryIndependentInterpolationDecoration` | `[`graphicsPipelineLibrary`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-graphicsPipelineLibrary)`
| `VkBool32`             | `triStripVertexOrderIndependentOfProvokingVertex`     | -
| `uint32_t`                 | `maxWeightFilterPhases`    | `[`textureSampleWeighted`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-textureSampleWeighted)`
| 2 {times} `uint32_t`       | `maxWeightFilterDimension` | `[`textureSampleWeighted`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-textureSampleWeighted)`
| 2 {times} `uint32_t`       | `maxBlockMatchRegion`      | `[`textureBlockMatch`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-textureBlockMatch)`
| 2 {times} `uint32_t`       | `maxBoxFilterBlockSize`    | `[`textureBoxFilter`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-textureBoxFilter)`
| `VkBool32`             | `dynamicPrimitiveTopologyUnrestricted`                | ``VK_EXT_extended_dynamic_state3``
| `uint32_t`                 | [VkPhysicalDeviceOpacityMicromapPropertiesKHR](VkPhysicalDeviceOpacityMicromapPropertiesKHR.md)::`maxOpacity2StateSubdivisionLevel`      | `[`VkPhysicalDeviceOpacityMicromapFeaturesKHR`::`micromap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-micromap)`
| `uint32_t`                 | [VkPhysicalDeviceOpacityMicromapPropertiesKHR](VkPhysicalDeviceOpacityMicromapPropertiesKHR.md)::`maxOpacity4StateSubdivisionLevel`      | `[`VkPhysicalDeviceOpacityMicromapFeaturesKHR`::`micromap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-micromap)`
| `uint32_t`                 | [VkPhysicalDeviceOpacityMicromapPropertiesKHR](VkPhysicalDeviceOpacityMicromapPropertiesKHR.md)::`maxOpacityLossy4StateSubdivisionLevel` | `[`VkPhysicalDeviceOpacityMicromapFeaturesKHR`::`micromap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-micromap)`
| `uint64_t`                 | [VkPhysicalDeviceOpacityMicromapPropertiesKHR](VkPhysicalDeviceOpacityMicromapPropertiesKHR.md)::`maxMicromapTriangles`                  | `[`VkPhysicalDeviceOpacityMicromapFeaturesKHR`::`micromap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-micromap)`
| `uint32_t`                 | `VkPhysicalDeviceOpacityMicromapPropertiesEXT`::`maxOpacity2StateSubdivisionLevel` | ``VK_EXT_opacity_micromap``
| `uint32_t`                 | `VkPhysicalDeviceOpacityMicromapPropertiesEXT`::`maxOpacity4StateSubdivisionLevel` | ``VK_EXT_opacity_micromap``
| `uint64_t`                 | `maxDecompressionIndirectCount`                       | ``VK_NV_memory_decompression``, ``VK_EXT_memory_decompression``
|  3 {times} `uint32_t`                 |
`maxWorkGroupCount` | ``VK_HUAWEI_cluster_culling_shader``
|  3 {times} `uint32_t`                 |
`maxWorkGroupSize` | ``VK_HUAWEI_cluster_culling_shader``
| `uint32_t`                 |
`maxOutputClusterCount` | ``VK_HUAWEI_cluster_culling_shader``
| `VkDeviceSize`                 |
`indirectBufferOffsetAlignment` | ``VK_HUAWEI_cluster_culling_shader``
| `uint32_t`                 | `maxExecutionGraphDepth`                              | `[`shaderEnqueue`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderEnqueue)`
| `uint32_t`                 | `maxExecutionGraphShaderOutputNodes`                  | `[`shaderEnqueue`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderEnqueue)`
| `uint32_t`                 | `maxExecutionGraphShaderPayloadSize`                  | `[`shaderEnqueue`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderEnqueue)`
| `uint32_t`                 | `maxExecutionGraphShaderPayloadCount`                 | `[`shaderEnqueue`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderEnqueue)`
| `uint32_t`                 | `executionGraphDispatchAddressAlignment`              | `[`shaderEnqueue`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderEnqueue)`
| 3 {times} `uint32_t`       | `maxExecutionGraphWorkgroupCount`                     | `[`shaderEnqueue`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderEnqueue)`
| `uint32_t`                 | `maxExecutionGraphWorkgroups`                         | `[`shaderEnqueue`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderEnqueue)`
| `uint32_t`                 | `maxIndirectShaderObjectCount`              | `[`shaderObject`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderObject)`
| `VkDeviceSize`         | `extendedSparseAddressSpaceSize`                      | `sparseBinding`, `[`extendedSparseAddressSpace`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-extendedSparseAddressSpace)`
| `uint32_t`                 | `supportedImageAlignmentMask` | `[`imageAlignmentControl`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-imageAlignmentControl)`
| `VkBool32`             | `separateDepthStencilAttachmentAccess`                        | [`maintenance7`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance7)
| `uint32_t`                 | `maxDescriptorSetTotalUniformBuffersDynamic`                  | `[`maintenance7`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance7)`
| `uint32_t`                 | `maxDescriptorSetTotalStorageBuffersDynamic`                  | `[`maintenance7`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance7)`
| `uint32_t`                 | `maxDescriptorSetTotalBuffersDynamic`                         | `[`maintenance7`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance7)`
| `uint32_t`                 | `maxDescriptorSetUpdateAfterBindTotalUniformBuffersDynamic`   | `[`maintenance7`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance7)`
| `uint32_t`                 | `maxDescriptorSetUpdateAfterBindTotalStorageBuffersDynamic`   | `[`maintenance7`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance7)`
| `uint32_t`                 | `maxDescriptorSetUpdateAfterBindTotalBuffersDynamic`          | `[`maintenance7`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance7)`
| `uint32_t`                 | `cooperativeMatrixWorkgroupScopeMaxWorkgroupSize`             | `[`cooperativeMatrixWorkgroupScope`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-cooperativeMatrixWorkgroupScope)`
| `uint32_t`                 | `cooperativeMatrixFlexibleDimensionsMaxDimension`             | `[`cooperativeMatrixFlexibleDimensions`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-cooperativeMatrixFlexibleDimensions)`
| `uint32_t`                 | `cooperativeMatrixWorkgroupScopeReservedSharedMemory`         | `[`cooperativeMatrixWorkgroupScope`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-cooperativeMatrixWorkgroupScope)`
| `VkBool32`             | `shaderSignedZeroInfNanPreserveFloat16`                       | `[`shaderFloat16`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderFloat16)`
| `VkBool32`             | `cooperativeVectorTrainingFloat16Accumulation`                | -
| `VkBool32`             | `cooperativeVectorTrainingFloat32Accumulation`                | -
| tlink:VkQueueFlags            | `VkPhysicalDeviceQueuePerfHintPropertiesQCOM`::`supportedQueues` | `[`queuePerfHint`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-queuePerfHint)`
| `uint32_t`                 | `maxApronSize`                     | `[`tileShadingApron`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-tileShadingApron)`
| `VkBool32`             | `preferNonCoherent`                | `[`tileShading`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-tileShading)`
| 2 {times} `uint32_t`       | `tileGranularity`                  | `[`tileShading`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-tileShading)`
| 2 {times} `uint32_t`       | `maxTileShadingRate`               | `[`tileShadingDispatchTile`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-tileShadingDispatchTile)`
| `uint32_t`                 | `maxShaderWaitQueues`              | `[`shaderMultipleWaitQueues`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderMultipleWaitQueues)`
| `uint32_t`                 | `maxShaderBindingTableRecordIndex`                    | ``VK_EXT_ray_tracing_invocation_reorder``
| `VkBool32`             | `resolveSrgbFormatAppliesTransferFunction` | `[`maintenance10`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance10)`
| `VkBool32`             | `resolveSrgbFormatSupportsTransferFunctionControl` | `[`maintenance10`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance10)`
| `VkDeviceSize`         | `samplerHeapAlignment`                 | [`descriptorHeap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorHeap)
| `VkDeviceSize`         | `resourceHeapAlignment`                | [`descriptorHeap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorHeap)
| `VkDeviceSize`         | `maxSamplerHeapSize`                   | [`descriptorHeap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorHeap)
| `VkDeviceSize`         | `maxResourceHeapSize`                  | [`descriptorHeap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorHeap)
| `VkDeviceSize`         | `minSamplerHeapReservedRange`             | [`descriptorHeap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorHeap)
| `VkDeviceSize`         | `minSamplerHeapReservedRangeWithEmbedded` | [`descriptorHeap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorHeap)
| `VkDeviceSize`         | `minResourceHeapReservedRange`            | [`descriptorHeap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorHeap)
| `VkDeviceSize`         | `samplerDescriptorSize`                | [`descriptorHeap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorHeap)
| `VkDeviceSize`         | `imageDescriptorSize`                  | [`descriptorHeap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorHeap)
| `VkDeviceSize`         | `bufferDescriptorSize`                 | [`descriptorHeap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorHeap)
| `VkDeviceSize`         | `samplerDescriptorAlignment`           | [`descriptorHeap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorHeap)
| `VkDeviceSize`         | `imageDescriptorAlignment`             | [`descriptorHeap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorHeap)
| `VkDeviceSize`         | `bufferDescriptorAlignment`            | [`descriptorHeap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorHeap)
| `VkDeviceSize`         | `maxPushDataSize`                      | [`descriptorHeap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorHeap)
| `size_t`                   | `imageCaptureReplayOpaqueDataSize`     | [`descriptorHeap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorHeap)
| `uint32_t`                 | `maxDescriptorHeapEmbeddedSamplers`    | [`descriptorHeap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorHeap)
| `uint32_t`                 | `samplerYcbcrConversionCount`          | [`descriptorHeap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorHeap)
| `VkBool32`             | `sparseDescriptorHeaps`                | [`descriptorHeap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorHeap)
| `VkBool32`             | `protectedDescriptorHeaps`             | [`descriptorHeap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorHeap)
| `uint32_t`                 | `numMetrics`                 | [`shaderInstrumentation`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderInstrumentation)
| `VkBool32`             | `perBasicBlockGranularity`   | [`shaderInstrumentation`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderInstrumentation)
| `uint64_t`                 | `maxShaderAbortMessageSize`   | [`shaderAbort`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderAbort)
| `uint32_t`                 | `maxDeviceFaultCount`              | `link:VK_KHR_device_fault.html[VK_KHR_device_fault^]`
| `uint32_t`                 | `maxTensorDimensionCount`          | [`tensors`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-tensors)
| `uint64_t`                 | `maxTensorElements`                | [`tensors`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-tensors)
| `uint64_t`                 | `maxPerDimensionTensorElements`    | [`tensors`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-tensors)
| `int64_t`                  | `maxTensorStride`                  | [`tensors`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-tensors)
| `uint32_t`                 | `maxTensorShaderAccessArrayLength` | [`shaderTensorAccess`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderTensorAccess)
| `uint32_t`                 | `maxTensorShaderAccessSize`        | [`shaderTensorAccess`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderTensorAccess)
| `uint32_t`                 | `maxDescriptorSetStorageTensors`   | [`tensors`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-tensors)
| `uint32_t`                 | `maxPerStageDescriptorSetStorageTensors` | [`shaderTensorAccess`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderTensorAccess)
| `uint32_t`                 | `maxDescriptorSetUpdateAfterBindStorageTensors` | [`descriptorBindingStorageTensorUpdateAfterBind`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorBindingStorageTensorUpdateAfterBind)
| `uint32_t`                 | `maxPerStageDescriptorUpdateAfterBindStorageTensors` | [`descriptorBindingStorageTensorUpdateAfterBind`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorBindingStorageTensorUpdateAfterBind) and [`shaderTensorAccess`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderTensorAccess)
| `VkBool32`             | `shaderStorageTensorArrayNonUniformIndexingNative` | [`shaderStorageTensorArrayNonUniformIndexing`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderStorageTensorArrayNonUniformIndexing)
| tlink:VkShaderStageFlags      | `shaderTensorSupportedStages`      | [`shaderTensorAccess`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderTensorAccess)
```

### Required Limits
```text
| Limit | Unsupported Limit | Supported Limit | Limit Type^1^
| `maxImageDimension1D`                  | - | 4096 (Vulkan Core) +
                                                   8192 (Vulkan Roadmap 2022, Vulkan 1.4)  | min
| `maxImageDimension2D`                  | - | 4096 (Vulkan Core) +
                                                   8192 (Vulkan Roadmap 2022, Vulkan 1.4)  | min
| `maxImageDimension3D`                  | - | 256 (Vulkan Core) +
                                                   512 (Vulkan 1.4)                | min
| `maxImageDimensionCube`                | - | 4096 (Vulkan Core) +
                                                   8192 (Vulkan Roadmap 2022, Vulkan 1.4)  | min
| `maxImageArrayLayers`                  | - | 256 (Vulkan Core) +
                                                   2048 (Vulkan Roadmap 2022, Vulkan 1.4)  | min
| `maxTexelBufferElements`               | - | 65536   | min
| `maxUniformBufferRange`                | - | 16384 (Vulkan Core) +
                                                   65536 (Vulkan Roadmap 2022, Vulkan 1.4) | min
| `maxStorageBufferRange`                | - | 2^27^   | min
| `maxPushConstantsSize`                 | - | 128 (Vulkan Core) +
                                                   256 (Vulkan 1.4)                | min
| `maxMemoryAllocationCount`             | - | 4096    | min
| `maxSamplerAllocationCount`            | - | 4000    | min
| `bufferImageGranularity`               | - | 131072 (Vulkan Core) +
                                                   4096 (Vulkan Roadmap 2022, Vulkan 1.4)  | max
| `sparseAddressSpaceSize`               | 0 | 2^31^   | min
| `maxBoundDescriptorSets`               | - | 4 (Vulkan Core) +
                                                   7 (Vulkan Roadmap 2024, Vulkan 1.4)     | min
| `maxPerStageDescriptorSamplers`        | - | 16 (Vulkan Core) +
                                                   64 (Vulkan Roadmap 2022)                | min
| `maxPerStageDescriptorUniformBuffers`  | - | 12 (Vulkan Core) +
                                                   15 (Vulkan Roadmap 2022, Vulkan 1.4) +
                                                   200 (Vulkan Roadmap 2026)               | min
| `maxPerStageDescriptorStorageBuffers`  | - | 4 (Vulkan Core) +
                                                   30 (Vulkan Roadmap 2022) +
                                                   200 (Vulkan Roadmap 2026)               | min
| `maxPerStageDescriptorSampledImages`   | - | 16 (Vulkan Core) +
                                                   200 (Vulkan Roadmap 2022)               | min
| `maxPerStageDescriptorStorageImages`   | - | 4 (Vulkan Core) +
                                                   16 (Vulkan Roadmap 2022)                | min
| `maxPerStageDescriptorInputAttachments`| - | 4 +
                                                   8 (Vulkan Roadmap 2026)                 | min
| `maxPerStageResources`                 | - | 128 ^2^ (Vulkan Core) +
                                                   200 (Vulkan Roadmap 2022, Vulkan 1.4)   | min
| `maxDescriptorSetSamplers`             | - | 96 ^8^ (Vulkan Core) +
                                                   576 (Vulkan Roadmap 2022)               | min, _n_ {times} PerStage
| `maxDescriptorSetUniformBuffers`       | - | 72 ^8^ (Vulkan Core) +
                                                   90 (Vulkan Roadmap 2022, Vulkan 1.4) +
                                                   1800 (Vulkan Roadmap 2026)              | min, _n_ {times} PerStage
| `maxDescriptorSetUniformBuffersDynamic`| - | 8       | min
| `maxDescriptorSetStorageBuffers`       | - | 24 ^8^ (Vulkan Core) +
                                                   96 (Vulkan Roadmap 2022, Vulkan 1.4) +
                                                   1800 (Vulkan Roadmap 2026)              | min, _n_ {times} PerStage
| `maxDescriptorSetStorageBuffersDynamic`| - | 4       | min
| `maxDescriptorSetTotalUniformBuffersDynamic` | - | `maxDescriptorSetUniformBuffersDynamic` | min
| `maxDescriptorSetTotalStorageBuffersDynamic` | - | `maxDescriptorSetStorageBuffersDynamic` | min
| `maxDescriptorSetTotalBuffersDynamic`        | - | $`maxDescriptorSetUniformBuffersDynamic` {plus} `maxDescriptorSetStorageBuffersDynamic`$| min
| `maxDescriptorSetSampledImages`        | - | 96 ^8^ (Vulkan Core) +
                                                   1800 (Vulkan Roadmap 2022)              | min, _n_ {times} PerStage
| `maxDescriptorSetStorageImages`        | - | 24 ^8^ (Vulkan Core) +
                                                   144 (Vulkan Roadmap 2022, Vulkan 1.4)   | min, _n_ {times} PerStage
| `maxDescriptorSetInputAttachments`     | - | 4 +
                                                   8 (Vulkan Roadmap 2026)                 | min
| `maxVertexInputAttributes`             | - | 16      | min
| `maxVertexInputBindings`               | - | 16 ^10^ | min
| `maxVertexInputAttributeOffset`        | - | 2047    | min
| `maxVertexInputBindingStride`          | - | 2048    | min
| `maxVertexOutputComponents`            | - | 64 +
                                                   124 (Vulkan Roadmap 2026)            | min
| `maxTessellationGenerationLevel`       | 0 | 64      | min
| `maxTessellationPatchSize`             | 0 | 32      | min
| `maxTessellationControlPerVertexInputComponents`  | 0 | 64 +
                                                              128 (Vulkan Roadmap 2026) | min
| `maxTessellationControlPerVertexOutputComponents` | 0 | 64 +
                                                              128 (Vulkan Roadmap 2026) | min
| `maxTessellationControlPerPatchOutputComponents`  | 0 | 120 | min
| `maxTessellationControlTotalOutputComponents`     | 0 | 2048 +
                                                              4096 (Vulkan Roadmap 2026)  | min
| `maxTessellationEvaluationInputComponents`        | 0 | 64 +
                                                              128 (Vulkan Roadmap 2026) | min
| `maxTessellationEvaluationOutputComponents`       | 0 | 64 +
                                                              128 (Vulkan Roadmap 2026) | min
| `maxGeometryShaderInvocations`         | 0 | 32      | min
| `maxGeometryInputComponents`           | 0 | 64 | min
| `maxGeometryOutputComponents`          | 0 | 64 +
                                                   128 (Vulkan Roadmap 2026) | min
| `maxGeometryOutputVertices`            | 0 | 256     | min
| `maxGeometryTotalOutputComponents`     | 0 | 1024    | min
| `maxFragmentInputComponents`           | - | 64 +
                                                   112 (Vulkan Roadmap 2026)       | min
| `maxFragmentOutputAttachments`         | - | 4 +
                                                   8 (Vulkan Roadmap 2026) | min
| `maxFragmentDualSrcAttachments`        | 0 | 1       | min
| `maxFragmentCombinedOutputResources`   | - | 4 (Vulkan Core) +
                                                   16 (Vulkan Roadmap 2022, Vulkan 1.4)            | min
| `maxComputeSharedMemorySize`           | - | 16384 +
                                                   32768 (Vulkan Roadmap 2026) | min
| `maxComputeWorkGroupCount`             | - | (65535,65535,65535) | min
| `maxComputeWorkGroupInvocations`       | - | 128 (Vulkan Core) +
                                                   256 (Vulkan Roadmap 2022, Vulkan 1.4)           | min
| `maxComputeWorkGroupSize`              | - | (128,128,64) (Vulkan Core) +
                                                   (256,256,64) (Vulkan Roadmap 2022, Vulkan 1.4)  | min
| `subgroupSize`                         | - | 1/4 (Vulkan Core) +
                                                   4 (Vulkan Roadmap 2022)                         | min
| `subgroupSupportedStages`              | - | `VK_SHADER_STAGE_COMPUTE_BIT` (Vulkan Core) +
                                                   `VK_SHADER_STAGE_COMPUTE_BIT` \| +
                                                   `VK_SHADER_STAGE_FRAGMENT_BIT` (Vulkan Roadmap 2022)
                                                           | bitfield
| `subgroupSupportedOperations`          | - | `VK_SUBGROUP_FEATURE_BASIC_BIT` (Vulkan Core) +
                                                   `VK_SUBGROUP_FEATURE_BASIC_BIT` \| +
                                                   `VK_SUBGROUP_FEATURE_VOTE_BIT` \| +
                                                   `VK_SUBGROUP_FEATURE_ARITHMETIC_BIT` \| +
                                                   `VK_SUBGROUP_FEATURE_BALLOT_BIT` \| +
                                                   `VK_SUBGROUP_FEATURE_SHUFFLE_BIT` \| +
                                                   `VK_SUBGROUP_FEATURE_SHUFFLE_RELATIVE_BIT` \| +
                                                   `VK_SUBGROUP_FEATURE_QUAD_BIT` (Vulkan Roadmap 2022)
                                                           | bitfield
| `shaderSignedZeroInfNanPreserveFloat16` | - | - (Vulkan Core) +
                                                    `VK_TRUE` (Vulkan Roadmap 2022, Vulkan 1.4) | Boolean
| `shaderSignedZeroInfNanPreserveFloat32` | - | - (Vulkan Core) +
                                                    `VK_TRUE` (Vulkan Roadmap 2022, Vulkan 1.4) | Boolean
| `shaderRoundingModeRTEFloat16`          | - | `VK_FALSE` (Vulkan Core) +
                                                    `VK_TRUE` (Vulkan Roadmap 2024) | Boolean
| `shaderRoundingModeRTEFloat32`          | - | `VK_FALSE` (Vulkan Core) +
                                                    `VK_TRUE` (Vulkan Roadmap 2024) | Boolean
| `maxSubgroupSize`                      | - | - (Vulkan Core) +
                                                   4 (Vulkan Roadmap 2022)              | min
| `subPixelPrecisionBits`                | - | 4 +
                                                   8 (Vulkan Roadmap 2026) | min
| `subTexelPrecisionBits`                | - | 4 (Vulkan Core) +
                                                   8 (Vulkan Roadmap 2022, Vulkan 1.4)  | min
| `mipmapPrecisionBits`                  | - | 4 (Vulkan Core) +
                                                   6 (Vulkan Roadmap 2022, Vulkan 1.4)  | min
| `maxDrawIndexedIndexValue`             | 2^24^-1 | 2^32^-1 | min
| `maxDrawIndirectCount`                 | 1 | 2^16^-1 | min
| `maxSamplerLodBias`                    | - | 2 (Vulkan Core) +
                                                   14 (Vulkan Roadmap 2022, Vulkan 1.4) | min
| `maxSamplerAnisotropy`                 | 1 | 16      | min
| `maxViewports`                         | 1 | 16      | min
| `maxViewportDimensions` ^3^            | - | (4096,4096) (Vulkan Core) +
                                                   (7680,7680) (Vulkan 1.4) +
                                                   (8192,8192) (Vulkan Roadmap 2026) | min
| `viewportBoundsRange` ^4^              | - | (-8192,8191) (Vulkan Core) +
                                                   (-15360,15359) (Vulkan 1.4) | (max,min)
| `viewportSubPixelBits`                 | - | 0   | min
| `minMemoryMapAlignment`                | - | 64  | min
| `minTexelBufferOffsetAlignment`        | - | 256 | max
| `minUniformBufferOffsetAlignment`      | - | 256 | max
| `minStorageBufferOffsetAlignment`      | - | 256 | max
| `minTexelOffset`                       | - | -8  | max
| `maxTexelOffset`                       | - | 7   | min
| `minTexelGatherOffset`                 | 0 | -8  | max
| `maxTexelGatherOffset`                 | 0 | 7   | min
| `minInterpolationOffset`               |0.0| -0.5 ^5^ | max
| `maxInterpolationOffset`               |0.0| 0.5 - (1 ULP) ^5^ | min
| `subPixelInterpolationOffsetBits`      | 0 | 4 ^5^ | min
| `maxFramebufferWidth`                  | - | 4096 (Vulkan Core) +
                                                   7680 (Vulkan 1.4) +
                                                   8192 (Vulkan Roadmap 2026) | min
| `maxFramebufferHeight`                 | - | 4096 (Vulkan Core) +
                                                   7680 (Vulkan 1.4) +
                                                   8192 (Vulkan Roadmap 2026) | min
| `maxFramebufferLayers`                 |
-
| 256   | min
| `framebufferColorSampleCounts`         | - | (`VK_SAMPLE_COUNT_1_BIT` \| `VK_SAMPLE_COUNT_4_BIT`) | min
| `framebufferIntegerColorSampleCounts`  | - | (`VK_SAMPLE_COUNT_1_BIT`)                                | min
| `framebufferDepthSampleCounts`         | - | (`VK_SAMPLE_COUNT_1_BIT` \| `VK_SAMPLE_COUNT_4_BIT`) | min
| `framebufferStencilSampleCounts`       | - | (`VK_SAMPLE_COUNT_1_BIT` \| `VK_SAMPLE_COUNT_4_BIT`) | min
| `framebufferNoAttachmentsSampleCounts` | - | (`VK_SAMPLE_COUNT_1_BIT` \| `VK_SAMPLE_COUNT_4_BIT`) | min
| `maxColorAttachments`                  | - | 4 (Vulkan Core) +
                                                   7 (Vulkan Roadmap 2022) +
                                                   8 (Vulkan Roadmap 2024, Vulkan 1.4)                                  | min
| `sampledImageColorSampleCounts`        | - | (`VK_SAMPLE_COUNT_1_BIT` \| `VK_SAMPLE_COUNT_4_BIT`) | min
| `sampledImageIntegerSampleCounts`      | - | `VK_SAMPLE_COUNT_1_BIT`                                  | min
| `sampledImageDepthSampleCounts`        | - | (`VK_SAMPLE_COUNT_1_BIT` \| `VK_SAMPLE_COUNT_4_BIT`) | min
| `sampledImageStencilSampleCounts`      | - | (`VK_SAMPLE_COUNT_1_BIT` \| `VK_SAMPLE_COUNT_4_BIT`) | min
| `storageImageSampleCounts`             | `VK_SAMPLE_COUNT_1_BIT` | (`VK_SAMPLE_COUNT_1_BIT` \| `VK_SAMPLE_COUNT_4_BIT`) | min
| `maxSampleMaskWords`                   | - | 1     | min
| `timestampComputeAndGraphics`          | - | - (Vulkan Core) +
                                                   `VK_TRUE` (Vulkan Roadmap 2024, Vulkan 1.4) | Boolean
| `timestampPeriod`                      | - | -     |duration
| `maxClipDistances`                     | 0 | 8     | min
| `maxCullDistances`                     | 0 | 8     | min
| `maxCombinedClipAndCullDistances`      | 0 | 8     | min
| `discreteQueuePriorities`              | - | 2     | min
| `pointSizeRange`                       | (1.0,1.0) | (1.0,64.0 - ULP) ^6^ (Vulkan Core) +
                                                           (1.0,256.0 - `pointSizeGranularity`) (Vulkan 1.4) | (max,min)
| `lineWidthRange`                       | (1.0,1.0) | (1.0,8.0 - ULP) ^7^ | (max,min)
| `pointSizeGranularity`                 |  0.0 | 1.0 ^6^ (Vulkan Core) +
                                                      0.125 (Vulkan Roadmap 2022, Vulkan 1.4) | max, fixed point increment
| `lineWidthGranularity`                 |  0.0 | 1.0 ^7^ (Vulkan Core) +
                                                      0.5 (Vulkan Roadmap 2022, Vulkan 1.4)   | max, fixed point increment
| `strictLines`                          | - | -   | implementation-dependent
| `standardSampleLocations`              | - | - (Vulkan Core) +
                                                   `VK_TRUE` (Vulkan Roadmap 2022, Vulkan 1.4) | Boolean
| `optimalBufferCopyOffsetAlignment`     | - | -   | recommendation
| `optimalBufferCopyRowPitchAlignment`   | - | -   | recommendation
| `nonCoherentAtomSize`                  | - | 256 | max
| `maxPushDescriptors`                   | - | 32  | min
| `maxMultiviewViewCount`                | - |  6  | min
| `maxMultiviewInstanceIndex`            | - |  2^27^-1  | min
| `maxDiscardRectangles`                 | 0 | 4   | min
| `sampleLocationSampleCounts`           | - | `VK_SAMPLE_COUNT_4_BIT` | min
| `maxSampleLocationGridSize`            | - | (1,1) | min
| `sampleLocationCoordinateRange`        | - | (0.0, 0.9375) | (max,min)
| `sampleLocationSubPixelBits`           | - | 4 | min
| `variableSampleLocations`              | - | `VK_FALSE` | implementation-dependent
| `nativeUnalignedPerformance`           | - | `VK_FALSE` | implementation-dependent
| `minImportedHostPointerAlignment`      | - | 65536 | max
| `perViewPositionAllComponents`         | - | -   | implementation-dependent
| `filterMinmaxSingleComponentFormats`   | - | -   | implementation-dependent
| `filterMinmaxImageComponentMapping`    | - | -   | implementation-dependent
| `advancedBlendMaxColorAttachments`        | - | 1   | min
| `advancedBlendIndependentBlend`           | - | `VK_FALSE`| implementation-dependent
| `advancedBlendNonPremultipliedSrcColor`   | - | `VK_FALSE`| implementation-dependent
| `advancedBlendNonPremultipliedDstColor`   | - | `VK_FALSE`| implementation-dependent
| `advancedBlendCorrelatedOverlap`          | - | `VK_FALSE`| implementation-dependent
| `advancedBlendAllOperations`              | - | `VK_FALSE`| implementation-dependent
| `maxPerSetDescriptors`                                | - |1024 | min
| `maxMemoryAllocationSize`                             | - | 2^30^ | min
| `maxBufferSize`                                       | - | 2^30^ | min
| `primitiveOverestimationSize`                 | - |0.0   | min
| `maxExtraPrimitiveOverestimationSize`         | - |0.0   | min
| `extraPrimitiveOverestimationSizeGranularity` | - |0.0   | min
| `primitiveUnderestimation`                    | - | `VK_FALSE` | implementation-dependent
| `conservativePointAndLineRasterization`       | - | `VK_FALSE` | implementation-dependent
| `degenerateTrianglesRasterized`               | - | `VK_FALSE` | implementation-dependent
| `degenerateLinesRasterized`                   | - | `VK_FALSE` | implementation-dependent
| `fullyCoveredFragmentShaderInputVariable`     | - | `VK_FALSE` | implementation-dependent
| `conservativeRasterizationPostDepthCoverage`  | - | `VK_FALSE` | implementation-dependent
| `maxUpdateAfterBindDescriptorsInAllPools`             | - |500000| min
| `shaderUniformBufferArrayNonUniformIndexingNative`    | - | `VK_FALSE`| implementation-dependent
| `shaderSampledImageArrayNonUniformIndexingNative`     | - | `VK_FALSE`| implementation-dependent
| `shaderStorageBufferArrayNonUniformIndexingNative`    | - | `VK_FALSE`| implementation-dependent
| `shaderStorageImageArrayNonUniformIndexingNative`     | - | `VK_FALSE`| implementation-dependent
| `shaderInputAttachmentArrayNonUniformIndexingNative`  | - | `VK_FALSE`| implementation-dependent
| `maxPerStageDescriptorUpdateAfterBindSamplers`        | - |500000 ^9^ | min
| `maxPerStageDescriptorUpdateAfterBindUniformBuffers`  | - |12 ^9^ | min
| `maxPerStageDescriptorUpdateAfterBindStorageBuffers`  | - |500000 ^9^ | min
| `maxPerStageDescriptorUpdateAfterBindSampledImages`   | - |500000 ^9^ | min
| `maxPerStageDescriptorUpdateAfterBindStorageImages`   | - |500000 ^9^ | min
| `maxPerStageDescriptorUpdateAfterBindInputAttachments`| - |4 (Vulkan Core) +
                                                                     7 (Vulkan Roadmap 2022) ^14^ | min
| `maxPerStageUpdateAfterBindResources`                 | - |500000 | min
| `maxDescriptorSetUpdateAfterBindSamplers`             | - |500000 ^9^ | min
| `maxDescriptorSetUpdateAfterBindUniformBuffers`       | - |72 ^8^ ^9^ | min, _n_ {times} PerStage
| `maxDescriptorSetUpdateAfterBindUniformBuffersDynamic`| - |8 ^13^ | min
| `maxDescriptorSetUpdateAfterBindStorageBuffers`       | - |500000 ^9^ | min
| `maxDescriptorSetUpdateAfterBindStorageBuffersDynamic`| - |4 ^13^ | min
| `maxDescriptorSetUpdateAfterBindTotalUniformBuffersDynamic` | - | `maxDescriptorSetUpdateAfterBindUniformBuffersDynamic` ^13^ | min
| `maxDescriptorSetUpdateAfterBindTotalStorageBuffersDynamic` | - | `maxDescriptorSetUpdateAfterBindStorageBuffersDynamic` ^13^ | min
| `maxDescriptorSetUpdateAfterBindTotalBuffersDynamic`        | - | $`maxDescriptorSetUpdateAfterBindUniformBuffersDynamic` {plus} `maxDescriptorSetUpdateAfterBindStorageBuffersDynamic`$ ^13^ | min
| `maxDescriptorSetUpdateAfterBindSampledImages`        | - |500000 ^9^ | min
| `maxDescriptorSetUpdateAfterBindStorageImages`        | - |500000 ^9^ | min
| `maxDescriptorSetUpdateAfterBindInputAttachments`     | - |4 ^14^ | min
| `maxInlineUniformBlockSize`                               | - | 256   | min
| `maxPerStageDescriptorInlineUniformBlocks`                | - | 4     | min
| `maxPerStageDescriptorUpdateAfterBindInlineUniformBlocks` | - | 4 ^9^ | min
| `maxDescriptorSetInlineUniformBlocks`                     | - | 4     | min
| `maxDescriptorSetUpdateAfterBindInlineUniformBlocks`      | - | 4 ^9^ | min
| `maxInlineUniformTotalSize`                               | - | 256   | min
| `maxVertexAttribDivisor`               | - | 2^16^-1   | min
| [VkPhysicalDeviceMeshShaderPropertiesNV](VkPhysicalDeviceMeshShaderPropertiesNV.md)::`maxDrawMeshTasksCount`                | - | 2^16^-1   | min
| [VkPhysicalDeviceMeshShaderPropertiesNV](VkPhysicalDeviceMeshShaderPropertiesNV.md)::`maxTaskWorkGroupInvocations`          | - | 32        | min
| [VkPhysicalDeviceMeshShaderPropertiesNV](VkPhysicalDeviceMeshShaderPropertiesNV.md)::`maxTaskWorkGroupSize`                 | - | (32,1,1)  | min
| [VkPhysicalDeviceMeshShaderPropertiesNV](VkPhysicalDeviceMeshShaderPropertiesNV.md)::`maxTaskTotalMemorySize`               | - | 16384     | min
| [VkPhysicalDeviceMeshShaderPropertiesNV](VkPhysicalDeviceMeshShaderPropertiesNV.md)::`maxTaskOutputCount`                   | - | 2^16^-1   | min
| [VkPhysicalDeviceMeshShaderPropertiesNV](VkPhysicalDeviceMeshShaderPropertiesNV.md)::`maxMeshWorkGroupInvocations`          | - | 32        | min
| [VkPhysicalDeviceMeshShaderPropertiesNV](VkPhysicalDeviceMeshShaderPropertiesNV.md)::`maxMeshWorkGroupSize`                 | - | (32,1,1)  | min
| [VkPhysicalDeviceMeshShaderPropertiesNV](VkPhysicalDeviceMeshShaderPropertiesNV.md)::`maxMeshTotalMemorySize`               | - | 16384     | min
| [VkPhysicalDeviceMeshShaderPropertiesNV](VkPhysicalDeviceMeshShaderPropertiesNV.md)::`maxMeshOutputVertices`                | - | 256       | min
| [VkPhysicalDeviceMeshShaderPropertiesNV](VkPhysicalDeviceMeshShaderPropertiesNV.md)::`maxMeshOutputPrimitives`              | - | 256       | min
| [VkPhysicalDeviceMeshShaderPropertiesNV](VkPhysicalDeviceMeshShaderPropertiesNV.md)::`maxMeshMultiviewViewCount`            | - | 1         | min
| [VkPhysicalDeviceMeshShaderPropertiesNV](VkPhysicalDeviceMeshShaderPropertiesNV.md)::`meshOutputPerVertexGranularity`       | - | -         | implementation-dependent
| [VkPhysicalDeviceMeshShaderPropertiesNV](VkPhysicalDeviceMeshShaderPropertiesNV.md)::`meshOutputPerPrimitiveGranularity`    | - | -         | implementation-dependent
| [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxTaskWorkGroupTotalCount`                 | - | 2^22^     | min
| [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxTaskWorkGroupCount`                      | - | (65535,65535,65535) | min
| [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxTaskWorkGroupInvocations`                | - | 128       | min
| [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxTaskWorkGroupSize`                       | - | (128,128,128) | min
| [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxTaskPayloadSize`                         | - | 16384     | min
| [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxTaskSharedMemorySize`                    | - | 32768     | min
| [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxTaskPayloadAndSharedMemorySize`          | - | 32768     | min
| [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxMeshWorkGroupTotalCount`                 | - | 2^22^     | min
| [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxMeshWorkGroupCount`                      | - | (65535,65535,65535) | min
| [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxMeshWorkGroupInvocations`                | - | 128       | min
| [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxMeshWorkGroupSize`                       | - | (128,128,128) | min
| [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxMeshSharedMemorySize`                    | - | 28672     | min
| [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxMeshPayloadAndSharedMemorySize`          | - | 28672     | min
| [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxMeshOutputMemorySize`                    | - | 32768     | min
| [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxMeshPayloadAndOutputMemorySize`          | - | 48128     | min
| [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxMeshOutputComponents`                    | - | 128       | min
| [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxMeshOutputVertices`                      | - | 256       | min
| [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxMeshOutputPrimitives`                    | - | 256       | min
| [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxMeshOutputLayers`                        | - | 8         | min
| [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxMeshMultiviewViewCount`                  | - | 1         | min
| [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`meshOutputPerVertexGranularity`             | 0 | 32        | max
| [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`meshOutputPerPrimitiveGranularity`          | 0 | 32        | max
| [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxPreferredTaskWorkGroupInvocations`       | - | -         | implementation-dependent
| [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxPreferredMeshWorkGroupInvocations`       | - | -         | implementation-dependent
| [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`prefersLocalInvocationVertexOutput`         | - | -         | implementation-dependent
| [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`prefersLocalInvocationPrimitiveOutput`      | - | -         | implementation-dependent
| [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`prefersCompactVertexOutput`                 | - | -         | implementation-dependent
| [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`prefersCompactPrimitiveOutput`              | - | -         | implementation-dependent
| `maxTransformFeedbackStreams`                         | - | 1         | min
| `maxTransformFeedbackBuffers`                         | - | 1         | min
| `maxTransformFeedbackBufferSize`                      | - | 2^27^     | min
| `maxTransformFeedbackStreamDataSize`                  | - | 512       | min
| `maxTransformFeedbackBufferDataSize`                  | - | 512       | min
| `maxTransformFeedbackBufferDataStride`                | - | 512       | min
| `transformFeedbackQueries`                            | - | `VK_FALSE`     | implementation-dependent
| `transformFeedbackStreamsLinesTriangles`              | - | `VK_FALSE`     | implementation-dependent
| `transformFeedbackRasterizationStreamSelect`          | - | `VK_FALSE`     | implementation-dependent
| `transformFeedbackDraw`                               | - | `VK_FALSE`     | implementation-dependent
| `splitBarrierReservedSharedMemory` |   -   | 8   | max
| `minFragmentDensityTexelSize`          | - | (1,1)       | min
| `maxFragmentDensityTexelSize`          | - | (1,1)       | min
| `fragmentDensityInvocations`           | - |  -          | implementation-dependent
| `subsampledLoads`                           | `VK_TRUE`  | `VK_FALSE` | implementation-dependent
| `subsampledCoarseReconstructionEarlyAccess` | `VK_FALSE` | `VK_FALSE` | implementation-dependent
| `maxSubsampledArrayLayers`                  | 2     | 2     | min
| `maxDescriptorSetSubsampledSamplers`        | 1     | 1     | min
| `fragmentDensityOffsetGranularity`     | - | (1024,1024) | max
| `maxFragmentDensityMapLayers`     | - | (2) | max
| [VkPhysicalDeviceRayTracingPropertiesNV](VkPhysicalDeviceRayTracingPropertiesNV.md)::`shaderGroupHandleSize` | - | 16      | min
| [VkPhysicalDeviceRayTracingPropertiesNV](VkPhysicalDeviceRayTracingPropertiesNV.md)::`maxRecursionDepth`     | - | 31      | min
| [VkPhysicalDeviceRayTracingPipelinePropertiesKHR](VkPhysicalDeviceRayTracingPipelinePropertiesKHR.md)::`shaderGroupHandleSize` | - | 32      | exact
| [VkPhysicalDeviceRayTracingPipelinePropertiesKHR](VkPhysicalDeviceRayTracingPipelinePropertiesKHR.md)::`maxRayRecursionDepth`  | - | 1       | min
| `maxShaderGroupStride`                     | - | 4096    | min
| `shaderGroupBaseAlignment`                 | - | 64      | max
| `maxGeometryCount`                         | - | 2^24^-1 | min
| `maxInstanceCount`                         | - | 2^24^-1 | min
| `maxTriangleCount`                         | - | 2^29^-1 | min
| `maxPrimitiveCount`                        | - | 2^29^-1 | min
| `maxPerStageDescriptorAccelerationStructures`                 | - | 16         | min
| `maxPerStageDescriptorUpdateAfterBindAccelerationStructures`  | - | 500000 ^9^ | min
| `maxVerticesPerCluster`                   | - | 256 | min
| `maxTrianglesPerCluster`                  | - | 256 | min
| `clusterScratchByteAlignment`             | - | 256  | max
| `clusterByteAlignment`                    | - | 128  | max
| `clusterTemplateByteAlignment`            | - | 32  | max
| `clusterBottomLevelByteAlignment`         | - | 256  | max
| `clusterTemplateBoundsByteAlignment`      | - | 32  | max
| `maxClusterGeometryIndex`                 | - | 2^24^-1    | min
| `maxDescriptorSetAccelerationStructures`                      | - | 16         | min
| `maxDescriptorSetUpdateAfterBindAccelerationStructures`       | - | 500000 ^9^ | min
| `minAccelerationStructureScratchOffsetAlignment`              | - | 256        | max
| `shaderGroupHandleCaptureReplaySize`              | - | 64  | max
| `maxRayDispatchInvocationCount`                   | - | 2^30^ | min
| `shaderGroupHandleAlignment`                      | - | 32  | max
| `maxRayHitAttributeSize`                          | - | 32  | min
| `maxPartitionCount`                   | - | 2^24^-1 | min
| `maxTimelineSemaphoreValueDifference`      | - | 2^31^-1 | min
| `lineSubPixelPrecisionBits`                | - | 4    | min
| `maxGraphicsShaderGroupCount`               | - | 2^12^   | min
| `maxIndirectCommandsStreamCount` +  (for NV extension)                              | - | 2^12^    | min
| `maxIndirectCommandsStreamStride`           | - | 2048   | min
| `minIndirectCommandsBufferOffsetAlignment`  | - | 256    | max
| `minSequencesCountBufferOffsetAlignment`    | - | 256    | max
| `minSequencesIndexBufferOffsetAlignment`    | - | 256    | max
| `maxIndirectSequenceCount`                  | - | 2^20^   | min
| `maxIndirectCommandsTokenCount`             | - | 16     | min
| `maxIndirectCommandsTokenOffset`            | - | 2047   | min
| `maxIndirectPipelineCount`                  | - | 2^12^   | min
| `deviceGeneratedCommandsTransformFeedback`  | - | false   | implementation-dependent
| `deviceGeneratedCommandsMultiDrawIndirectCount`  | - | false   | implementation-dependent
| `maxIndirectShaderObjectCount`              | 0 | 2^12^   | implementation-dependent
| `maxIndirectCommandsIndirectStride`           | - | 2048   | min
| `supportedIndirectCommandsInputModes` | - | `VK_INDIRECT_COMMANDS_INPUT_MODE_VULKAN_INDEX_BUFFER_EXT` | min
| `supportedIndirectCommandsShaderStages`     | - | (`VK_SHADER_STAGE_COMPUTE_BIT` \| `VK_SHADER_STAGE_VERTEX_BIT` \| `VK_SHADER_STAGE_FRAGMENT_BIT`) | min
| `supportedIndirectCommandsShaderStagesPipelineBinding`     | - | 0 | min
| `supportedIndirectCommandsShaderStagesShaderBinding`     | - | 0 | min
| `maxCustomBorderColorSamplers`              | - | 32    | min
| `robustStorageBufferAccessSizeAlignment`   | - | 4    | max
| `robustUniformBufferAccessSizeAlignment`   | - | 256  | max
| `minFragmentShadingRateAttachmentTexelSize`           | (0,0) | (32,32) | max
| `maxFragmentShadingRateAttachmentTexelSize`           | (0,0) | (8,8)   | min
| `maxFragmentShadingRateAttachmentTexelSizeAspectRatio` |  0   |   1     | min
| `primitiveFragmentShadingRateWithMultipleViewports`   | `VK_FALSE` | `VK_FALSE`   | implementation-dependent
| `layeredShadingRateAttachments`                       | `VK_FALSE` | `VK_FALSE`   | implementation-dependent
| `fragmentShadingRateNonTrivialCombinerOps`            |   -   | `VK_FALSE`   | implementation-dependent
| `maxFragmentSize`                                     |   -   | (2,2)   | min
| `maxFragmentSizeAspectRatio`                          |   -   | 2       | min
| `maxFragmentShadingRateCoverageSamples`               |   -   | 16      | min
| `maxFragmentShadingRateRasterizationSamples`          |   -   | `VK_SAMPLE_COUNT_4_BIT`      | min
| `fragmentShadingRateWithShaderDepthStencilWrites`     |   -   | `VK_FALSE`   | implementation-dependent
| `fragmentShadingRateWithSampleMask`                   |   -   | `VK_FALSE`   | implementation-dependent
| `fragmentShadingRateWithShaderSampleMask`             |   -   | `VK_FALSE`   | implementation-dependent
| `fragmentShadingRateWithConservativeRasterization`    |   -   | `VK_FALSE`   | implementation-dependent
| `fragmentShadingRateWithFragmentShaderInterlock`      |   -   | `VK_FALSE`   | implementation-dependent
| `fragmentShadingRateWithCustomSampleLocations`        |   -   | `VK_FALSE`   | implementation-dependent
| `fragmentShadingRateStrictMultiplyCombiner`           |   -   | `VK_FALSE`   | implementation-dependent
| `maxFragmentShadingRateInvocationCount`               | - | `VK_SAMPLE_COUNT_4_BIT` | min
| `combinedImageSamplerDescriptorSingleArray`          | - | `VK_FALSE` | implementation-dependent
| `bufferlessPushDescriptors`            | - | `VK_FALSE` | implementation-dependent
| `allowSamplerImageViewPostSubmitCreation`     | - | `VK_FALSE` | implementation-dependent
| `descriptorBufferOffsetAlignment`             | - | 256 | max
| `maxDescriptorBufferBindings`                 | - | 3 | min
| `maxResourceDescriptorBufferBindings`         | - | 1 | min
| `maxSamplerDescriptorBufferBindings`          | - | 1 | min
| `maxEmbeddedImmutableSamplerBindings`         | - | 1 | min
| `maxEmbeddedImmutableSamplers`                | - | 2032 | min
| `bufferCaptureReplayDescriptorDataSize`       | - | 64 | max
| `imageCaptureReplayDescriptorDataSize`        | - | 64 | max
| `imageViewCaptureReplayDescriptorDataSize`    | - | 64 | max
| `samplerCaptureReplayDescriptorDataSize`      | - | 64 | max
| `accelerationStructureCaptureReplayDescriptorDataSize` | - | 64 | max
| `samplerDescriptorSize`                       | - | 256 | max
| `combinedImageSamplerDescriptorSize`          | - | 256 | max
| `sampledImageDescriptorSize`                  | - | 256 | max
| `storageImageDescriptorSize`                  | - | 256 | max
| `uniformTexelBufferDescriptorSize`            | - | 256 | max
| `robustUniformTexelBufferDescriptorSize`      | - | 256 | max
| `storageTexelBufferDescriptorSize`            | - | 256 | max
| `robustStorageTexelBufferDescriptorSize`      | - | 256 | max
| `uniformBufferDescriptorSize`                 | - | 256 | max
| `robustUniformBufferDescriptorSize`           | - | 256 | max
| `storageBufferDescriptorSize`                 | - | 256 | max
| `robustStorageBufferDescriptorSize`           | - | 256 | max
| `inputAttachmentDescriptorSize`               | - | 256 | max
| `accelerationStructureDescriptorSize`         | - | 256 | max
| `maxSamplerDescriptorBufferRange`             | - | $2^11^ {times} `samplerDescriptorSize`$ | min
| `maxResourceDescriptorBufferRange`            | - | $(2^20^ - 2^15^) {times} `maxResourceDescriptorSize`$ ^12^ | min
| `samplerDescriptorBufferAddressSpaceSize`     | - | 2^27^ | min
| `resourceDescriptorBufferAddressSpaceSize`    | - | 2^27^ | min
| `descriptorBufferAddressSpaceSize`            | - | 2^27^ | min
| `combinedImageSamplerDensityMapDescriptorSize`          | - | 256 | max
| `maxSubpassShadingWorkgroupSizeAspectRatio` |  0   |   1     | min
| `maxMultiDrawCount`               | - | 1024 | min
| `maxCommandBufferNestingLevel`                        | - | 1 | min
| `graphicsPipelineLibraryFastLinking`                  | - | `VK_FALSE` | implementation-dependent
| `graphicsPipelineLibraryIndependentInterpolationDecoration` | - | `VK_FALSE` | implementation-dependent
| `triStripVertexOrderIndependentOfProvokingVertex`     |   -   | `VK_FALSE`   | implementation-dependent
| `maxWeightFilterPhases`           | - | 1024    | min
| `maxWeightFilterDimension`        | - | (64,64) | min
| `maxBlockMatchRegion`             | - | (64,64) | min
| `maxBoxFilterBlockSize`           | - | (64,64) | min
| `dynamicPrimitiveTopologyUnrestricted`   | - | -   | implementation-dependent
| [VkPhysicalDeviceOpacityMicromapPropertiesKHR](VkPhysicalDeviceOpacityMicromapPropertiesKHR.md)::`maxOpacity2StateSubdivisionLevel`      | - | 3      | min
| [VkPhysicalDeviceOpacityMicromapPropertiesKHR](VkPhysicalDeviceOpacityMicromapPropertiesKHR.md)::`maxOpacity4StateSubdivisionLevel`      | - | 3      | min
| [VkPhysicalDeviceOpacityMicromapPropertiesKHR](VkPhysicalDeviceOpacityMicromapPropertiesKHR.md)::`maxOpacityLossy4StateSubdivisionLevel` | - | 3      | min
| [VkPhysicalDeviceOpacityMicromapPropertiesKHR](VkPhysicalDeviceOpacityMicromapPropertiesKHR.md)::`maxMicromapTriangles`                  | - | 2^27^  | min
| `VkPhysicalDeviceOpacityMicromapPropertiesEXT`::`maxOpacity2StateSubdivisionLevel` | - | 3      | min
| `VkPhysicalDeviceOpacityMicromapPropertiesEXT`::`maxOpacity4StateSubdivisionLevel` | - | 3      | min
| `maxDecompressionIndirectCount`    | 1 | 2^16^-1 | min
| `maxWorkGroupCount` | - | (65536,1,1) | min
| `maxWorkGroupSize`  | - | (32,1,1) | min
| `maxOutputClusterCount` | - | 1024 | min
| `indirectBufferOffsetAlignment` | - | - | implementation-dependent
| `maxExecutionGraphDepth`                              |   -   | 32      | min
| `maxExecutionGraphShaderOutputNodes`                  |   -   | 256     | min
| `maxExecutionGraphShaderPayloadSize`                  |   -   | 32768   | min
| `maxExecutionGraphShaderPayloadCount`                 |   -   | 256     | min
| `executionGraphDispatchAddressAlignment`              |   -   | 4       | max
| `maxExecutionGraphWorkgroupCount`                     |   -   | (65535,65535,65535) | min
| `maxExecutionGraphWorkgroups`                         |   -   | 2^24^-1 | min
| `extendedSparseAddressSpaceSize`                      |   0   | `sparseAddressSpaceSize` | min
| `renderPassStripeGranularity`               | - | (64,64) | max
| `maxRenderPassStripes`                      | - | 32 | min
| `minPlacedMemoryMapAlignment`     | - | 65536 | max
| `supportedImageAlignmentMask` | - | 1 | min
| `separateDepthStencilAttachmentAccess` | `VK_FALSE` | - | implementation-dependent
| `cooperativeMatrixWorkgroupScopeMaxWorkgroupSize`                      |   -   | $subgroupSize {times} 2$                 | min
| `cooperativeMatrixFlexibleDimensionsMaxDimension`                      |   -   | 256                                          | min
| `cooperativeMatrixWorkgroupScopeReservedSharedMemory`                  |   -   | $`maxComputeSharedMemorySize` / 2$   | max
| `maxCooperativeVectorComponents`  | - | 128 | min
| `maxVectorComponents`  | - | 1024 | min
| `VkPhysicalDeviceQueuePerfHintPropertiesQCOM`::`supportedQueues` | - | `VK_QUEUE_GRAPHICS_BIT` \| +
                                                                                 `VK_QUEUE_COMPUTE_BIT`
                                                                                    | bitfield
| `maxApronSize`                     | - | 1        | min
| `preferNonCoherent`                | - | -        | implementation-dependent
| `tileGranularity`                  | - | (16,16)  | min
| `maxTileShadingRate`               | - | (8,8)    | min
| `maxShaderWaitQueues`              | - | 2        | min
| `maxTensorDimensionCount`                            | 0 |      4 | min
| `maxTensorElements`                                  | 0 |  65536 | min
| `maxPerDimensionTensorElements`                      | 0 |  65536 | min
| `maxTensorStride`                                    | 0 |  65536 | min
| `maxTensorSize`                                      | 0 |  65536 | min
| `maxTensorShaderAccessArrayLength`                   | 0 |      4 | min
| `maxTensorShaderAccessSize`                          | 0 |      4 | min
| `maxDescriptorSetStorageTensors`                     | 0 |     16 | min
| `maxPerStageDescriptorSetStorageTensors`             | 0 |     16 | min
| `maxDescriptorSetUpdateAfterBindStorageTensors`      | 0 | 500000 ^9^ | min
| `maxPerStageDescriptorUpdateAfterBindStorageTensors` | 0 | 500000 ^9^ | min
| `shaderTensorSupportedStages`                        | 0 | `VK_SHADER_STAGE_COMPUTE_BIT` | bitfield
| `maxShaderBindingTableRecordIndex` | - | 2^28^-1| min
| `resolveSrgbFormatAppliesTransferFunction` | - | - | implementation-dependent
| `resolveSrgbFormatSupportsTransferFunctionControl` | `VK_FALSE` | `VK_FALSE` | min
| `samplerHeapAlignment`                  | - | 65536                                                      | max
| `resourceHeapAlignment`                 | - | 65536                                                      | max
| `maxSamplerHeapSize`                    | - | $max( +
                                                    4000 × `samplerDescriptorSize`
                                                    + `minSamplerHeapReservedRange`, +
                                                    2048 × `samplerDescriptorSize`
                                                    + `minSamplerHeapReservedRangeWithEmbedded`)$          | min
| `maxResourceHeapSize`                   | - | $(2^20^ - 2^15^) × max(`imageDescriptorSize`,
                                                    `bufferDescriptorSize`)
                                                    + `minResourceHeapReservedRange`$                      | min
| `minSamplerHeapReservedRange`              | - | $96 × `samplerDescriptorSize`$                  | max
| `minSamplerHeapReservedRangeWithEmbedded`  | - | $2048 × `samplerDescriptorSize`$                | max
| `minResourceHeapReservedRange`             | - | $2^15^ × max(`imageDescriptorSize`,
                                                       `bufferDescriptorSize`)$                            | max
| `samplerDescriptorSize`                 | - | 32                                                         | max
| `imageDescriptorSize`                   | - | 64                                                         | max
| `bufferDescriptorSize`                  | - | 128                                                        | max
| `samplerDescriptorAlignment`            | - | $min(32, `samplerDescriptorSize`)$                 | max
| `imageDescriptorAlignment`              | - | $min(64, `imageDescriptorSize`)$                   | max
| `bufferDescriptorAlignment`             | - | $min(128, `bufferDescriptorSize`)$                 | max
| `maxPushDataSize`                       | - | 256                                                        | min
| `maxDescriptorHeapEmbeddedSamplers`     | - | 2032                                                       | min
| `samplerYcbcrConversionCount`           | - | 3                                                          | max
| `imageCaptureReplayOpaqueDataSize`      | - | -                                                          | implementation-dependent
| `numMetrics`                            | - | 1                                                          | min
| `perBasicBlockGranularity`              | - | VK_FALSE                                                   | max
| `maxShaderAbortMessageSize`                           | 0 | 65536 | min
| `maxDeviceFaultCount` | 0 | 1 | min
| `maxBufferDeviceAddressAllocationAlignment` | - | 65536 | min
```

1::
    The *Limit Type* column specifies the limit is either the minimum limit
    all implementations must support, the maximum limit all implementations
    must support, or the exact value all implementations must support.
    For bitmasks a minimum limit is the least bits all implementations must
    set, but they may have additional bits set beyond this minimum.

2::
    The `maxPerStageResources` must be at least the smallest of the
    following:
  * the sum of the `maxPerStageDescriptorUniformBuffers`,
    `maxPerStageDescriptorStorageBuffers`,
    `maxPerStageDescriptorSampledImages`,
    `maxPerStageDescriptorStorageImages`,
    `maxPerStageDescriptorInputAttachments`, `maxColorAttachments`
    limits, or
  * 128.
It may not be possible to reach this limit in every stage.

3::
    See [`maxViewportDimensions`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxViewportDimensions) for
    the required: relationship to other limits.

4::
    See [`viewportBoundsRange`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-viewportboundsrange) for the
    required: relationship to other limits.

5::
    The values `minInterpolationOffset` and `maxInterpolationOffset`
    describe the closed interval of supported interpolation offsets:
    [`minInterpolationOffset`, `maxInterpolationOffset`].
    The ULP is determined by `subPixelInterpolationOffsetBits`.
    If `subPixelInterpolationOffsetBits` is 4, this provides increments
    of (1/2^4^) = 0.0625, and thus the range of supported interpolation
    offsets would be $[-0.5, 0.4375]$.

6::
    The point size ULP is determined by `pointSizeGranularity`.
    If the `pointSizeGranularity` is 0.125, the range of supported point
    sizes must be at least [1.0, 63.875].

7::
    The line width ULP is determined by `lineWidthGranularity`.
    If the `lineWidthGranularity` is 0.0625, the range of supported line
    widths must be at least [1.0, 7.9375].

8::
    The minimum `maxDescriptorSet`* limit is _n_ times the corresponding
    _specification_ minimum `maxPerStageDescriptor`* limit, where _n_ is
    the number of shader stages supported by the [VkPhysicalDevice](VkPhysicalDevice.md).
    If all shader stages are supported, _n_ = 6 (vertex, tessellation
    control, tessellation evaluation, geometry, fragment, compute).

9::
    This `UpdateAfterBind` descriptor limit must be greater than or
    equal to the corresponding `non`-UpdateAfterBind limit if the
    corresponding `UpdateAfterBind` feature is supported.
    Otherwise it can be zero.

10::
     If the ``VK_KHR_portability_subset`` extension is enabled, the
     required minimum value of `maxVertexInputBindings` is `8`.

12::
     `maxResourceDescriptorSize` is defined as the maximum value of
     `storageImageDescriptorSize`, `sampledImageDescriptorSize`,
     `robustUniformTexelBufferDescriptorSize`,
     `robustStorageTexelBufferDescriptorSize`,
     `robustUniformBufferDescriptorSize`,
     `robustStorageBufferDescriptorSize`,
     `inputAttachmentDescriptorSize`, and
     `accelerationStructureDescriptorSize`.

13::
    This `UpdateAfterBind` descriptor limit exists and is defined to
    have a non-zero supported limit for historical reasons.
    As `VK_DESCRIPTOR_BINDING_UPDATE_AFTER_BIND_BIT` must not be used
    with the corresponding descriptor type, and descriptors of this type
    must not be included in any descriptor set layout that includes
    bindings created with `VK_DESCRIPTOR_BINDING_UPDATE_AFTER_BIND_BIT`,
    the limit has no practical effect and may be zero.

14::
    As `VK_DESCRIPTOR_BINDING_UPDATE_AFTER_BIND_BIT` must not be used
    with the corresponding descriptor type, this limit only exists to allow
    implementations exposing a higher limit for descriptors of this type in
    a pipeline layout including any descriptor set layouts created with
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` than in
    a pipeline layout not including any descriptor set layouts created with
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` and
    may be zero to indicate that only the corresponding
    `non`-UpdateAfterBind limit applies.

## See Also

No cross-references are available

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-minmax).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md), [VkPhysicalDeviceMeshShaderPropertiesNV](VkPhysicalDeviceMeshShaderPropertiesNV.md), [VkPhysicalDeviceOpacityMicromapPropertiesKHR](VkPhysicalDeviceOpacityMicromapPropertiesKHR.md), [VkPhysicalDeviceRayTracingPipelinePropertiesKHR](VkPhysicalDeviceRayTracingPipelinePropertiesKHR.md), [VkPhysicalDeviceRayTracingPropertiesNV](VkPhysicalDeviceRayTracingPropertiesNV.md), [VkSampleCountFlagBits](VkSampleCountFlagBits.md).
