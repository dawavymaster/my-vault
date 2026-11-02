---
title: "VkDeviceCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc"
license: "CC-BY-4.0"
---

# VkDeviceCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDeviceCreateInfo - Structure specifying parameters of a newly created device

## C Specification

The `VkDeviceCreateInfo` structure is defined as:

```c
typedef struct VkDeviceCreateInfo {
    VkStructureType                    sType;
    const void*                        pNext;
    VkDeviceCreateFlags                flags;
    uint32_t                           queueCreateInfoCount;
    const VkDeviceQueueCreateInfo*     pQueueCreateInfos;
    // enabledLayerCount is legacy and not used
    uint32_t                           enabledLayerCount;
    // ppEnabledLayerNames is legacy and not used
    const char* const*                 ppEnabledLayerNames;
    uint32_t                           enabledExtensionCount;
    const char* const*                 ppEnabledExtensionNames;
    const VkPhysicalDeviceFeatures*    pEnabledFeatures;
} VkDeviceCreateInfo;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is reserved for future use.
  * `queueCreateInfoCount` is the unsigned integer size of the
    `pQueueCreateInfos` array.
    Refer to the [Queue Creation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-queue-creation) section
    below for further details.
  * `pQueueCreateInfos` is a pointer to an array of
    [VkDeviceQueueCreateInfo](VkDeviceQueueCreateInfo.md) structures describing the queues that are
    requested to be created along with the logical device.
    Refer to the [Queue Creation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-queue-creation) section
    below for further details.
  * `enabledLayerCount` is legacy and not used.
    Implementations must not access this parameter.
    It must be 0.
    See [https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#legacy-devicelayers](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#legacy-devicelayers).
  * `ppEnabledLayerNames` is legacy and not used.
    Implementations must not access this parameter.
    It must be `NULL`.
    See [https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#legacy-devicelayers](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#legacy-devicelayers).
  * `enabledExtensionCount` is the number of device extensions to
    enable.
  * `ppEnabledExtensionNames` is a pointer to an array of
    `enabledExtensionCount` null-terminated UTF-8 strings containing the
    names of extensions to enable for the created device.
    See the [https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#extendingvulkan-extensions](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#extendingvulkan-extensions) section for further details.
  * `pEnabledFeatures` is `NULL` or a pointer to a
    [VkPhysicalDeviceFeatures](VkPhysicalDeviceFeatures.md) structure containing boolean indicators
    of all the features to be enabled.
    Refer to the [Features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features) section for further details.
    This field is legacy.
    See [https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#legacy-gpdp2](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#legacy-gpdp2).

## Description

### Valid Usage
  * 
    The combination of the values in the `queueFamilyIndex` and
    `flags` members of each element of `pQueueCreateInfos` must be
    unique within `pQueueCreateInfos`
  * 
    If multiple elements of `pQueueCreateInfos` share the same
    `queueFamilyIndex`, the sum of their `queueCount` members must
    be less than or equal to the `queueCount` member of the
    [VkQueueFamilyProperties](VkQueueFamilyProperties.md) structure, as returned by
    [vkGetPhysicalDeviceQueueFamilyProperties](vkGetPhysicalDeviceQueueFamilyProperties.md) in the
    `pQueueFamilyProperties`[queueFamilyIndex]
  * 
    If multiple elements of `pQueueCreateInfos` share the same
    `queueFamilyIndex`, then all of such elements must have the same
    global priority level, which can be specified explicitly by including a
    `VkDeviceQueueGlobalPriorityCreateInfo` structure in the `pNext`
    chain, or by the implicit default value
  * 
    If the `pNext` chain includes a [VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md)
    structure, then `pEnabledFeatures` must be `NULL`
  * 
    If [VkPhysicalDeviceProperties](VkPhysicalDeviceProperties.md)::`apiVersion` advertises Vulkan
    1.1 or later, `ppEnabledExtensionNames` must not contain
    ``VK_AMD_negative_viewport_height``
  * 
    `ppEnabledExtensionNames` must not contain both
    ``VK_KHR_maintenance1`` and
    ``VK_AMD_negative_viewport_height``
  * 
    `ppEnabledExtensionNames` must not contain both
    ``VK_KHR_buffer_device_address`` and
    ``VK_EXT_buffer_device_address``
  * 
    If the `pNext` chain includes a
    [VkPhysicalDeviceVulkan12Features](VkPhysicalDeviceVulkan12Features.md) structure and
    [VkPhysicalDeviceVulkan12Features](VkPhysicalDeviceVulkan12Features.md)::`bufferDeviceAddress` is
    `VK_TRUE`, `ppEnabledExtensionNames` must not contain
    ``VK_EXT_buffer_device_address``
  * 
    If the `pNext` chain includes a
    `VkPhysicalDeviceVulkan11Features` structure, then it must not
    include a [VkPhysicalDevice16BitStorageFeatures](VkPhysicalDevice16BitStorageFeatures.md),
    [VkPhysicalDeviceMultiviewFeatures](VkPhysicalDeviceMultiviewFeatures.md),
    [VkPhysicalDeviceVariablePointersFeatures](VkPhysicalDeviceVariablePointersFeatures.md),
    `VkPhysicalDeviceProtectedMemoryFeatures`,
    [VkPhysicalDeviceSamplerYcbcrConversionFeatures](VkPhysicalDeviceSamplerYcbcrConversionFeatures.md), or
    [VkPhysicalDeviceShaderDrawParametersFeatures](VkPhysicalDeviceShaderDrawParametersFeatures.md) structure
  * 
    If the `pNext` chain includes a
    [VkPhysicalDeviceVulkan12Features](VkPhysicalDeviceVulkan12Features.md) structure, then it must not
    include a [VkPhysicalDevice8BitStorageFeatures](VkPhysicalDevice8BitStorageFeatures.md),
    [VkPhysicalDeviceShaderAtomicInt64Features](VkPhysicalDeviceShaderAtomicInt64Features.md),
    [VkPhysicalDeviceShaderFloat16Int8Features](VkPhysicalDeviceShaderFloat16Int8Features.md),
    [VkPhysicalDeviceDescriptorIndexingFeatures](VkPhysicalDeviceDescriptorIndexingFeatures.md),
    `VkPhysicalDeviceScalarBlockLayoutFeatures`,
    `VkPhysicalDeviceImagelessFramebufferFeatures`,
    `VkPhysicalDeviceUniformBufferStandardLayoutFeatures`,
    [VkPhysicalDeviceShaderSubgroupExtendedTypesFeatures](VkPhysicalDeviceShaderSubgroupExtendedTypesFeatures.md),
    [VkPhysicalDeviceSeparateDepthStencilLayoutsFeatures](VkPhysicalDeviceSeparateDepthStencilLayoutsFeatures.md),
    `VkPhysicalDeviceHostQueryResetFeatures`,
    `VkPhysicalDeviceTimelineSemaphoreFeatures`,
    [VkPhysicalDeviceBufferDeviceAddressFeatures](VkPhysicalDeviceBufferDeviceAddressFeatures.md), or
    [VkPhysicalDeviceVulkanMemoryModelFeatures](VkPhysicalDeviceVulkanMemoryModelFeatures.md) structure
  * 
    If `ppEnabledExtensionNames` contains
    `"VK_KHR_shader_draw_parameters"` and the `pNext` chain includes a
    `VkPhysicalDeviceVulkan11Features` structure, then
    `VkPhysicalDeviceVulkan11Features`::`shaderDrawParameters` must
    be `VK_TRUE`
  * 
    If `ppEnabledExtensionNames` contains `"VK_KHR_draw_indirect_count"`
    and the `pNext` chain includes a
    [VkPhysicalDeviceVulkan12Features](VkPhysicalDeviceVulkan12Features.md) structure, then
    [VkPhysicalDeviceVulkan12Features](VkPhysicalDeviceVulkan12Features.md)::`drawIndirectCount` must be
    `VK_TRUE`
  * 
    If `ppEnabledExtensionNames` contains
    `"VK_KHR_sampler_mirror_clamp_to_edge"` and the `pNext` chain
    includes a [VkPhysicalDeviceVulkan12Features](VkPhysicalDeviceVulkan12Features.md) structure, then
    [VkPhysicalDeviceVulkan12Features](VkPhysicalDeviceVulkan12Features.md)::`samplerMirrorClampToEdge`
    must be `VK_TRUE`
  * 
    If `ppEnabledExtensionNames` contains `"VK_EXT_descriptor_indexing"`
    and the `pNext` chain includes a
    [VkPhysicalDeviceVulkan12Features](VkPhysicalDeviceVulkan12Features.md) structure, then
    [VkPhysicalDeviceVulkan12Features](VkPhysicalDeviceVulkan12Features.md)::`descriptorIndexing` must
    be `VK_TRUE`
  * 
    If `ppEnabledExtensionNames` contains
    `"VK_EXT_sampler_filter_minmax"` and the `pNext` chain includes a
    [VkPhysicalDeviceVulkan12Features](VkPhysicalDeviceVulkan12Features.md) structure, then
    [VkPhysicalDeviceVulkan12Features](VkPhysicalDeviceVulkan12Features.md)::`samplerFilterMinmax` must
    be `VK_TRUE`
  * 
    If `ppEnabledExtensionNames` contains
    `"VK_EXT_shader_viewport_index_layer"` and the `pNext` chain
    includes a [VkPhysicalDeviceVulkan12Features](VkPhysicalDeviceVulkan12Features.md) structure, then
    [VkPhysicalDeviceVulkan12Features](VkPhysicalDeviceVulkan12Features.md)::`shaderOutputViewportIndex`
    and [VkPhysicalDeviceVulkan12Features](VkPhysicalDeviceVulkan12Features.md)::`shaderOutputLayer`
    must both be `VK_TRUE`
  * 
    If the `pNext` chain includes a
    `VkPhysicalDeviceVulkan13Features` structure, then it must not
    include a `VkPhysicalDeviceDynamicRenderingFeatures`,
    `VkPhysicalDeviceImageRobustnessFeatures`,
    [VkPhysicalDeviceInlineUniformBlockFeatures](VkPhysicalDeviceInlineUniformBlockFeatures.md),
    [VkPhysicalDeviceMaintenance4Features](VkPhysicalDeviceMaintenance4Features.md),
    [VkPhysicalDevicePipelineCreationCacheControlFeatures](VkPhysicalDevicePipelineCreationCacheControlFeatures.md),
    `VkPhysicalDevicePrivateDataFeatures`,
    `VkPhysicalDeviceShaderDemoteToHelperInvocationFeatures`,
    `VkPhysicalDeviceShaderIntegerDotProductFeatures`,
    `VkPhysicalDeviceShaderTerminateInvocationFeatures`,
    [VkPhysicalDeviceSubgroupSizeControlFeatures](VkPhysicalDeviceSubgroupSizeControlFeatures.md),
    `VkPhysicalDeviceSynchronization2Features`,
    [VkPhysicalDeviceTextureCompressionASTCHDRFeatures](VkPhysicalDeviceTextureCompressionASTCHDRFeatures.md), or
    `VkPhysicalDeviceZeroInitializeWorkgroupMemoryFeatures` structure
  * 
    If the `pNext` chain includes a
    `VkPhysicalDeviceVulkan14Features` structure, then it must not
    include a `VkPhysicalDeviceGlobalPriorityQueryFeatures`,
    `VkPhysicalDeviceShaderSubgroupRotateFeatures`,
    `VkPhysicalDeviceShaderFloatControls2Features`,
    `VkPhysicalDeviceShaderExpectAssumeFeatures`,
    [VkPhysicalDeviceLineRasterizationFeatures](VkPhysicalDeviceLineRasterizationFeatures.md),
    [VkPhysicalDeviceVertexAttributeDivisorFeatures](VkPhysicalDeviceVertexAttributeDivisorFeatures.md),
    `VkPhysicalDeviceIndexTypeUint8Features`,
    `VkPhysicalDeviceDynamicRenderingLocalReadFeatures`,
    [VkPhysicalDeviceMaintenance5Features](VkPhysicalDeviceMaintenance5Features.md),
    [VkPhysicalDeviceMaintenance6Features](VkPhysicalDeviceMaintenance6Features.md),
    `VkPhysicalDevicePipelineProtectedAccessFeatures`,
    [VkPhysicalDevicePipelineRobustnessFeatures](VkPhysicalDevicePipelineRobustnessFeatures.md), or
    [VkPhysicalDeviceHostImageCopyFeatures](VkPhysicalDeviceHostImageCopyFeatures.md) structure
  * 
    If `ppEnabledExtensionNames` contains `"VK_KHR_push_descriptor"` and
    the `pNext` chain includes a `VkPhysicalDeviceVulkan14Features`
    structure, then
    `VkPhysicalDeviceVulkan14Features`::`pushDescriptor` must be
    `VK_TRUE`
  * 
    If the ``VK_KHR_portability_subset`` extension is included in
    `pProperties` of [vkEnumerateDeviceExtensionProperties](vkEnumerateDeviceExtensionProperties.md),
    `ppEnabledExtensionNames` must include
    `"VK_KHR_portability_subset"`
  * 
    If the [`shadingRateImage`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shadingRateImage) feature is
    enabled, the [`pipelineFragmentShadingRate`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-pipelineFragmentShadingRate) feature must not be enabled
  * 
    If the [`shadingRateImage`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shadingRateImage) feature is
    enabled, the [`primitiveFragmentShadingRate`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-primitiveFragmentShadingRate) feature must not be enabled
  * 
    If the [`shadingRateImage`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shadingRateImage) feature is
    enabled, the [`attachmentFragmentShadingRate`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-attachmentFragmentShadingRate) feature must not be enabled
  * 
    If the [`fragmentDensityMap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-fragmentDensityMap) feature
    is enabled, the [`pipelineFragmentShadingRate`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-pipelineFragmentShadingRate) feature must not be enabled
  * 
    If the [`fragmentDensityMap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-fragmentDensityMap) feature
    is enabled, the [`primitiveFragmentShadingRate`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-primitiveFragmentShadingRate) feature must not be enabled
  * 
    If the [`fragmentDensityMap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-fragmentDensityMap) feature
    is enabled, the [`attachmentFragmentShadingRate`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-attachmentFragmentShadingRate) feature must not be enabled
  * 
    If the [`sparseImageInt64Atomics`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-sparseImageInt64Atomics) feature is enabled,
    [`shaderImageInt64Atomics`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderImageInt64Atomics)
    must be enabled
  * 
    If the [`sparseImageFloat32Atomics`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-sparseImageFloat32Atomics) feature is enabled,
    [`shaderImageFloat32Atomics`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderImageFloat32Atomics)
    must be enabled
  * 
    If the [`sparseImageFloat32AtomicAdd`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-sparseImageFloat32AtomicAdd) feature is enabled,
    [`shaderImageFloat32AtomicAdd`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderImageFloat32AtomicAdd) must be enabled
  * 
    If the [`sparseImageFloat32AtomicMinMax`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-sparseImageFloat32AtomicMinMax) feature is enabled,
    [`shaderImageFloat32AtomicMinMax`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderImageFloat32AtomicMinMax) must be enabled
  * 
    If the [`robustBufferAccess`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-robustBufferAccess) feature
    is enabled, and [`robustBufferAccessUpdateAfterBind`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-robustBufferAccessUpdateAfterBind) is `VK_FALSE`, then
    [`descriptorBindingUniformBufferUpdateAfterBind`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorBindingUniformBufferUpdateAfterBind),
    [`descriptorBindingStorageBufferUpdateAfterBind`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorBindingStorageBufferUpdateAfterBind),
    [`descriptorBindingUniformTexelBufferUpdateAfterBind`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorBindingUniformTexelBufferUpdateAfterBind), and
    [`descriptorBindingStorageTexelBufferUpdateAfterBind`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorBindingStorageTexelBufferUpdateAfterBind) must not be
    enabled
  * 
    If the [`descriptorBuffer`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorBuffer) feature is
    enabled, `ppEnabledExtensionNames` must not contain
    ``VK_AMD_shader_fragment_mask``
  * 
    If the `pNext` chain includes a
    [VkDeviceQueueShaderCoreControlCreateInfoARM](VkDeviceQueueShaderCoreControlCreateInfoARM.md) structure, then it
    must not be included in the `pNext` chain of any of the
    [VkDeviceQueueCreateInfo](VkDeviceQueueCreateInfo.md) structures in `pQueueCreateInfos`
  * 
    If the `pNext` chain includes a
    [VkDeviceQueueShaderCoreControlCreateInfoARM](VkDeviceQueueShaderCoreControlCreateInfoARM.md) structure then
    `VkPhysicalDeviceSchedulingControlsPropertiesARM`::`schedulingControlsFlags`
    must contain
    `VK_PHYSICAL_DEVICE_SCHEDULING_CONTROLS_SHADER_CORE_COUNT_ARM`
  * 
    {empty}
    If the [maintenance9](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance9) feature is not supported,
    `queueCreateInfoCount` must be greater than `0`
  * 
    If any element of pQueueCreateInfos specifies a `queueFamilyIndex`
    that supports `VK_QUEUE_DATA_GRAPH_BIT_ARM` and that
    `queueFamilyIndex` enumerates an engine through
    [vkGetPhysicalDeviceQueueFamilyDataGraphPropertiesARM](vkGetPhysicalDeviceQueueFamilyDataGraphPropertiesARM.md) with
    `type`
    `VK_PHYSICAL_DEVICE_DATA_GRAPH_PROCESSING_ENGINE_TYPE_NEURAL_QCOM`
    or
    `VK_PHYSICAL_DEVICE_DATA_GRAPH_PROCESSING_ENGINE_TYPE_COMPUTE_QCOM`,
    a `VkPhysicalDeviceDataGraphModelFeaturesQCOM` structure must be
    included in `pNext` with [dataGraphModel](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-dataGraphModelQCOM) set to `VK_TRUE`
  * 
    `enabledLayerCount` must be 0
  * 
    `ppEnabledLayerNames` must be `NULL`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DEVICE_CREATE_INFO`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkDeviceDeviceMemoryReportCreateInfoEXT](VkDeviceDeviceMemoryReportCreateInfoEXT.md), `VkDeviceDiagnosticsConfigCreateInfoNV`, [VkDeviceGroupDeviceCreateInfo](VkDeviceGroupDeviceCreateInfo.md), `VkDeviceMemoryOverallocationCreateInfoAMD`, `VkDevicePipelineBinaryInternalCacheControlKHR`, `VkDevicePrivateDataCreateInfo`, [VkDeviceQueueShaderCoreControlCreateInfoARM](VkDeviceQueueShaderCoreControlCreateInfoARM.md), `VkExternalComputeQueueDeviceCreateInfoNV`, [VkPhysicalDevice16BitStorageFeatures](VkPhysicalDevice16BitStorageFeatures.md), [VkPhysicalDevice4444FormatsFeaturesEXT](VkPhysicalDevice4444FormatsFeaturesEXT.md), [VkPhysicalDevice8BitStorageFeatures](VkPhysicalDevice8BitStorageFeatures.md), `VkPhysicalDeviceASTCDecodeFeaturesEXT`, [VkPhysicalDeviceAccelerationStructureFeaturesKHR](VkPhysicalDeviceAccelerationStructureFeaturesKHR.md), `VkPhysicalDeviceAddressBindingReportFeaturesEXT`, `VkPhysicalDeviceAmigoProfilingFeaturesSEC`, [VkPhysicalDeviceAntiLagFeaturesAMD](VkPhysicalDeviceAntiLagFeaturesAMD.md), `VkPhysicalDeviceAttachmentFeedbackLoopDynamicStateFeaturesEXT`, `VkPhysicalDeviceAttachmentFeedbackLoopLayoutFeaturesEXT`, [VkPhysicalDeviceBlendOperationAdvancedFeaturesEXT](VkPhysicalDeviceBlendOperationAdvancedFeaturesEXT.md), [VkPhysicalDeviceBorderColorSwizzleFeaturesEXT](VkPhysicalDeviceBorderColorSwizzleFeaturesEXT.md), `VkPhysicalDeviceBufferDeviceAddressAllocationAlignmentFeaturesVALVE`, [VkPhysicalDeviceBufferDeviceAddressFeatures](VkPhysicalDeviceBufferDeviceAddressFeatures.md), [VkPhysicalDeviceBufferDeviceAddressFeaturesEXT](VkPhysicalDeviceBufferDeviceAddressFeaturesEXT.md), `VkPhysicalDeviceClusterAccelerationStructureFeaturesNV`, `VkPhysicalDeviceClusterCullingShaderFeaturesHUAWEI`, `VkPhysicalDeviceCoherentMemoryFeaturesAMD`, `VkPhysicalDeviceColorWriteEnableFeaturesEXT`, `VkPhysicalDeviceCommandBufferInheritanceFeaturesNV`, `VkPhysicalDeviceComputeOccupancyPriorityFeaturesNV`, `VkPhysicalDeviceComputeShaderDerivativesFeaturesKHR`, `VkPhysicalDeviceConditionalRenderingFeaturesEXT`, [VkPhysicalDeviceCooperativeMatrix2FeaturesNV](VkPhysicalDeviceCooperativeMatrix2FeaturesNV.md), `VkPhysicalDeviceCooperativeMatrixConversionFeaturesQCOM`, [VkPhysicalDeviceCooperativeMatrixDecodeVectorFeaturesNV](VkPhysicalDeviceCooperativeMatrixDecodeVectorFeaturesNV.md), `VkPhysicalDeviceCooperativeMatrixFeaturesKHR`, `VkPhysicalDeviceCooperativeMatrixFeaturesNV`, `VkPhysicalDeviceCooperativeMatrixLayoutsFeaturesARM`, [VkPhysicalDeviceCooperativeMatrixMaintenance1FeaturesEXT](VkPhysicalDeviceCooperativeMatrixMaintenance1FeaturesEXT.md), `VkPhysicalDeviceCooperativeVectorFeaturesNV`, `VkPhysicalDeviceCopyMemoryIndirectFeaturesKHR`, `VkPhysicalDeviceCopyMemoryIndirectFeaturesNV`, `VkPhysicalDeviceCornerSampledImageFeaturesNV`, `VkPhysicalDeviceCoverageReductionModeFeaturesNV`, `VkPhysicalDeviceCubicClampFeaturesQCOM`, `VkPhysicalDeviceCubicWeightsFeaturesQCOM`, `VkPhysicalDeviceCudaKernelLaunchFeaturesNV`, [VkPhysicalDeviceCustomBorderColorFeaturesEXT](VkPhysicalDeviceCustomBorderColorFeaturesEXT.md), `VkPhysicalDeviceCustomResolveFeaturesEXT`, [VkPhysicalDeviceDataGraphFeaturesARM](VkPhysicalDeviceDataGraphFeaturesARM.md), `VkPhysicalDeviceDataGraphModelFeaturesQCOM`, `VkPhysicalDeviceDataGraphNeuralAcceleratorStatisticsFeaturesARM`, `VkPhysicalDeviceDataGraphOpticalFlowFeaturesARM`, `VkPhysicalDeviceDedicatedAllocationImageAliasingFeaturesNV`, `VkPhysicalDeviceDenseGeometryFormatFeaturesAMDX`, [VkPhysicalDeviceDepthBiasControlFeaturesEXT](VkPhysicalDeviceDepthBiasControlFeaturesEXT.md), `VkPhysicalDeviceDepthClampControlFeaturesEXT`, `VkPhysicalDeviceDepthClampZeroOneFeaturesKHR`, `VkPhysicalDeviceDepthClipControlFeaturesEXT`, [VkPhysicalDeviceDepthClipEnableFeaturesEXT](VkPhysicalDeviceDepthClipEnableFeaturesEXT.md), [VkPhysicalDeviceDescriptorBufferFeaturesEXT](VkPhysicalDeviceDescriptorBufferFeaturesEXT.md), `VkPhysicalDeviceDescriptorBufferTensorFeaturesARM`, `VkPhysicalDeviceDescriptorHeapFeaturesEXT`, [VkPhysicalDeviceDescriptorIndexingFeatures](VkPhysicalDeviceDescriptorIndexingFeatures.md), `VkPhysicalDeviceDescriptorPoolOverallocationFeaturesNV`, `VkPhysicalDeviceDescriptorSetHostMappingFeaturesVALVE`, `VkPhysicalDeviceDeviceAddressCommandsFeaturesKHR`, [VkPhysicalDeviceDeviceGeneratedCommandsComputeFeaturesNV](VkPhysicalDeviceDeviceGeneratedCommandsComputeFeaturesNV.md), [VkPhysicalDeviceDeviceGeneratedCommandsFeaturesEXT](VkPhysicalDeviceDeviceGeneratedCommandsFeaturesEXT.md), `VkPhysicalDeviceDeviceGeneratedCommandsFeaturesNV`, `VkPhysicalDeviceDeviceMemoryReportFeaturesEXT`, `VkPhysicalDeviceDiagnosticsConfigFeaturesNV`, `VkPhysicalDeviceDisplacementMicromapFeaturesNV`, `VkPhysicalDeviceDynamicRenderingFeatures`, `VkPhysicalDeviceDynamicRenderingLocalReadFeatures`, [VkPhysicalDeviceDynamicRenderingUnusedAttachmentsFeaturesEXT](VkPhysicalDeviceDynamicRenderingUnusedAttachmentsFeaturesEXT.md), `VkPhysicalDeviceElapsedTimerQueryFeaturesQCOM`, `VkPhysicalDeviceExclusiveScissorFeaturesNV`, [VkPhysicalDeviceExtendedDynamicState2FeaturesEXT](VkPhysicalDeviceExtendedDynamicState2FeaturesEXT.md), [VkPhysicalDeviceExtendedDynamicState3FeaturesEXT](VkPhysicalDeviceExtendedDynamicState3FeaturesEXT.md), `VkPhysicalDeviceExtendedDynamicStateFeaturesEXT`, [VkPhysicalDeviceExtendedFlagsFeaturesKHR](VkPhysicalDeviceExtendedFlagsFeaturesKHR.md), `VkPhysicalDeviceExtendedSparseAddressSpaceFeaturesNV`, `VkPhysicalDeviceExternalFormatResolveFeaturesANDROID`, `VkPhysicalDeviceExternalMemoryRDMAFeaturesNV`, [VkPhysicalDeviceExternalMemoryScreenBufferFeaturesQNX](VkPhysicalDeviceExternalMemoryScreenBufferFeaturesQNX.md), `VkPhysicalDeviceFaultFeaturesEXT`, [VkPhysicalDeviceFaultFeaturesKHR](VkPhysicalDeviceFaultFeaturesKHR.md), [VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md), `VkPhysicalDeviceFormatPackFeaturesARM`, [VkPhysicalDeviceFragmentDensityMap2FeaturesEXT](VkPhysicalDeviceFragmentDensityMap2FeaturesEXT.md), [VkPhysicalDeviceFragmentDensityMapFeaturesEXT](VkPhysicalDeviceFragmentDensityMapFeaturesEXT.md), `VkPhysicalDeviceFragmentDensityMapLayeredFeaturesVALVE`, `VkPhysicalDeviceFragmentDensityMapOffsetFeaturesEXT`, [VkPhysicalDeviceFragmentShaderBarycentricFeaturesKHR](VkPhysicalDeviceFragmentShaderBarycentricFeaturesKHR.md), [VkPhysicalDeviceFragmentShaderInterlockFeaturesEXT](VkPhysicalDeviceFragmentShaderInterlockFeaturesEXT.md), [VkPhysicalDeviceFragmentShadingRateEnumsFeaturesNV](VkPhysicalDeviceFragmentShadingRateEnumsFeaturesNV.md), [VkPhysicalDeviceFragmentShadingRateFeaturesKHR](VkPhysicalDeviceFragmentShadingRateFeaturesKHR.md), `VkPhysicalDeviceFrameBoundaryFeaturesEXT`, `VkPhysicalDeviceGlobalPriorityQueryFeatures`, `VkPhysicalDeviceGpaFeaturesAMD`, `VkPhysicalDeviceGraphicsPipelineLibraryFeaturesEXT`, `VkPhysicalDeviceHdrSmpteSt209450FeaturesGOOGLE`, `VkPhysicalDeviceHdrVividFeaturesHUAWEI`, [VkPhysicalDeviceHostImageCopyFeatures](VkPhysicalDeviceHostImageCopyFeatures.md), `VkPhysicalDeviceHostQueryResetFeatures`, [VkPhysicalDeviceImage2DViewOf3DFeaturesEXT](VkPhysicalDeviceImage2DViewOf3DFeaturesEXT.md), `VkPhysicalDeviceImageAlignmentControlFeaturesMESA`, `VkPhysicalDeviceImageCompressionControlFeaturesEXT`, `VkPhysicalDeviceImageCompressionControlSwapchainFeaturesEXT`, `VkPhysicalDeviceImageProcessing2FeaturesQCOM`, [VkPhysicalDeviceImageProcessing3FeaturesQCOM](VkPhysicalDeviceImageProcessing3FeaturesQCOM.md), [VkPhysicalDeviceImageProcessingFeaturesQCOM](VkPhysicalDeviceImageProcessingFeaturesQCOM.md), `VkPhysicalDeviceImageRobustnessFeatures`, `VkPhysicalDeviceImageSlicedViewOf3DFeaturesEXT`, `VkPhysicalDeviceImageTilingControlFeaturesEXT`, [VkPhysicalDeviceImageViewMinLodFeaturesEXT](VkPhysicalDeviceImageViewMinLodFeaturesEXT.md), `VkPhysicalDeviceImagelessFramebufferFeatures`, `VkPhysicalDeviceIndexTypeUint8Features`, [VkPhysicalDeviceInheritedViewportScissorFeaturesNV](VkPhysicalDeviceInheritedViewportScissorFeaturesNV.md), [VkPhysicalDeviceInlineUniformBlockFeatures](VkPhysicalDeviceInlineUniformBlockFeatures.md), `VkPhysicalDeviceInternallySynchronizedQueuesFeaturesKHR`, `VkPhysicalDeviceInvocationMaskFeaturesHUAWEI`, `VkPhysicalDeviceLegacyDitheringFeaturesEXT`, `VkPhysicalDeviceLegacyVertexAttributesFeaturesEXT`, [VkPhysicalDeviceLineRasterizationFeatures](VkPhysicalDeviceLineRasterizationFeatures.md), `VkPhysicalDeviceLinearColorAttachmentFeaturesNV`, [VkPhysicalDeviceMaintenance10FeaturesKHR](VkPhysicalDeviceMaintenance10FeaturesKHR.md), [VkPhysicalDeviceMaintenance11FeaturesKHR](VkPhysicalDeviceMaintenance11FeaturesKHR.md), [VkPhysicalDeviceMaintenance4Features](VkPhysicalDeviceMaintenance4Features.md), [VkPhysicalDeviceMaintenance5Features](VkPhysicalDeviceMaintenance5Features.md), [VkPhysicalDeviceMaintenance6Features](VkPhysicalDeviceMaintenance6Features.md), [VkPhysicalDeviceMaintenance7FeaturesKHR](VkPhysicalDeviceMaintenance7FeaturesKHR.md), [VkPhysicalDeviceMaintenance8FeaturesKHR](VkPhysicalDeviceMaintenance8FeaturesKHR.md), [VkPhysicalDeviceMaintenance9FeaturesKHR](VkPhysicalDeviceMaintenance9FeaturesKHR.md), [VkPhysicalDeviceMapMemoryPlacedFeaturesEXT](VkPhysicalDeviceMapMemoryPlacedFeaturesEXT.md), `VkPhysicalDeviceMemoryDecompressionFeaturesEXT`, `VkPhysicalDeviceMemoryPriorityFeaturesEXT`, [VkPhysicalDeviceMeshShaderFeaturesEXT](VkPhysicalDeviceMeshShaderFeaturesEXT.md), [VkPhysicalDeviceMeshShaderFeaturesNV](VkPhysicalDeviceMeshShaderFeaturesNV.md), `VkPhysicalDeviceMultiDrawFeaturesEXT`, `VkPhysicalDeviceMultisampledRenderToSingleSampledFeaturesEXT`, `VkPhysicalDeviceMultisampledRenderToSwapchainFeaturesEXT`, [VkPhysicalDeviceMultiviewFeatures](VkPhysicalDeviceMultiviewFeatures.md), `VkPhysicalDeviceMultiviewPerViewRenderAreasFeaturesQCOM`, `VkPhysicalDeviceMultiviewPerViewViewportsFeaturesQCOM`, [VkPhysicalDeviceMutableDescriptorTypeFeaturesEXT](VkPhysicalDeviceMutableDescriptorTypeFeaturesEXT.md), [VkPhysicalDeviceNestedCommandBufferFeaturesEXT](VkPhysicalDeviceNestedCommandBufferFeaturesEXT.md), `VkPhysicalDeviceNonSeamlessCubeMapFeaturesEXT`, [VkPhysicalDeviceOpacityMicromapFeaturesEXT](VkPhysicalDeviceOpacityMicromapFeaturesEXT.md), `VkPhysicalDeviceOpacityMicromapFeaturesKHR`, `VkPhysicalDeviceOpticalFlowFeaturesNV`, `VkPhysicalDevicePageableDeviceLocalMemoryFeaturesEXT`, `VkPhysicalDevicePartitionedAccelerationStructureFeaturesNV`, [VkPhysicalDevicePerStageDescriptorSetFeaturesNV](VkPhysicalDevicePerStageDescriptorSetFeaturesNV.md), `VkPhysicalDevicePerformanceCountersByRegionFeaturesARM`, [VkPhysicalDevicePerformanceQueryFeaturesKHR](VkPhysicalDevicePerformanceQueryFeaturesKHR.md), `VkPhysicalDevicePipelineBinaryFeaturesKHR`, `VkPhysicalDevicePipelineCacheIncrementalModeFeaturesSEC`, [VkPhysicalDevicePipelineCreationCacheControlFeatures](VkPhysicalDevicePipelineCreationCacheControlFeatures.md), `VkPhysicalDevicePipelineExecutablePropertiesFeaturesKHR`, `VkPhysicalDevicePipelineLibraryGroupHandlesFeaturesKHR`, `VkPhysicalDevicePipelineOpacityMicromapFeaturesARM`, `VkPhysicalDevicePipelinePropertiesFeaturesEXT`, `VkPhysicalDevicePipelineProtectedAccessFeatures`, [VkPhysicalDevicePipelineRobustnessFeatures](VkPhysicalDevicePipelineRobustnessFeatures.md), [VkPhysicalDevicePortabilitySubsetFeaturesKHR](VkPhysicalDevicePortabilitySubsetFeaturesKHR.md), `VkPhysicalDevicePresentBarrierFeaturesNV`, `VkPhysicalDevicePresentId2FeaturesKHR`, `VkPhysicalDevicePresentIdFeaturesKHR`, `VkPhysicalDevicePresentMeteringFeaturesNV`, `VkPhysicalDevicePresentModeFifoLatestReadyFeaturesKHR`, [VkPhysicalDevicePresentTimingFeaturesEXT](VkPhysicalDevicePresentTimingFeaturesEXT.md), `VkPhysicalDevicePresentWait2FeaturesKHR`, `VkPhysicalDevicePresentWaitFeaturesKHR`, `VkPhysicalDevicePrimitiveRestartIndexFeaturesEXT`, [VkPhysicalDevicePrimitiveTopologyListRestartFeaturesEXT](VkPhysicalDevicePrimitiveTopologyListRestartFeaturesEXT.md), [VkPhysicalDevicePrimitivesGeneratedQueryFeaturesEXT](VkPhysicalDevicePrimitivesGeneratedQueryFeaturesEXT.md), `VkPhysicalDevicePrivateDataBaseHandleFeaturesNV`, `VkPhysicalDevicePrivateDataFeatures`, `VkPhysicalDeviceProtectedMemoryFeatures`, [VkPhysicalDeviceProvokingVertexFeaturesEXT](VkPhysicalDeviceProvokingVertexFeaturesEXT.md), `VkPhysicalDevicePushConstantBankFeaturesNV`, `VkPhysicalDeviceQueuePerfHintFeaturesQCOM`, `VkPhysicalDeviceRGBA10X6FormatsFeaturesEXT`, [VkPhysicalDeviceRasterizationOrderAttachmentAccessFeaturesEXT](VkPhysicalDeviceRasterizationOrderAttachmentAccessFeaturesEXT.md), `VkPhysicalDeviceRawAccessChainsFeaturesNV`, `VkPhysicalDeviceRayQueryFeaturesKHR`, `VkPhysicalDeviceRayTracingInvocationReorderFeaturesEXT`, `VkPhysicalDeviceRayTracingInvocationReorderFeaturesNV`, `VkPhysicalDeviceRayTracingLinearSweptSpheresFeaturesNV`, [VkPhysicalDeviceRayTracingMaintenance1FeaturesKHR](VkPhysicalDeviceRayTracingMaintenance1FeaturesKHR.md), `VkPhysicalDeviceRayTracingMotionBlurFeaturesNV`, [VkPhysicalDeviceRayTracingPipelineFeaturesKHR](VkPhysicalDeviceRayTracingPipelineFeaturesKHR.md), `VkPhysicalDeviceRayTracingPositionFetchFeaturesKHR`, `VkPhysicalDeviceRayTracingValidationFeaturesNV`, `VkPhysicalDeviceRelaxedLineRasterizationFeaturesIMG`, `VkPhysicalDeviceRenderPassStripedFeaturesARM`, `VkPhysicalDeviceRepresentativeFragmentTestFeaturesNV`, [VkPhysicalDeviceRobustness2FeaturesKHR](VkPhysicalDeviceRobustness2FeaturesKHR.md), [VkPhysicalDeviceSamplerYcbcrConversionFeatures](VkPhysicalDeviceSamplerYcbcrConversionFeatures.md), `VkPhysicalDeviceScalarBlockLayoutFeatures`, `VkPhysicalDeviceSchedulingControlsFeaturesARM`, [VkPhysicalDeviceSeparateDepthStencilLayoutsFeatures](VkPhysicalDeviceSeparateDepthStencilLayoutsFeatures.md), `VkPhysicalDeviceShader64BitIndexingFeaturesEXT`, `VkPhysicalDeviceShaderAbortFeaturesKHR`, `VkPhysicalDeviceShaderAtomicFloat16VectorFeaturesNV`, [VkPhysicalDeviceShaderAtomicFloat2FeaturesEXT](VkPhysicalDeviceShaderAtomicFloat2FeaturesEXT.md), [VkPhysicalDeviceShaderAtomicFloatFeaturesEXT](VkPhysicalDeviceShaderAtomicFloatFeaturesEXT.md), [VkPhysicalDeviceShaderAtomicInt64Features](VkPhysicalDeviceShaderAtomicInt64Features.md), `VkPhysicalDeviceShaderBfloat16FeaturesKHR`, `VkPhysicalDeviceShaderClockFeaturesKHR`, `VkPhysicalDeviceShaderConstantDataFeaturesKHR`, `VkPhysicalDeviceShaderCoreBuiltinsFeaturesARM`, `VkPhysicalDeviceShaderDemoteToHelperInvocationFeatures`, [VkPhysicalDeviceShaderDrawParametersFeatures](VkPhysicalDeviceShaderDrawParametersFeatures.md), `VkPhysicalDeviceShaderEarlyAndLateFragmentTestsFeaturesAMD`, `VkPhysicalDeviceShaderEnqueueFeaturesAMDX`, `VkPhysicalDeviceShaderExpectAssumeFeatures`, [VkPhysicalDeviceShaderFloat16Int8Features](VkPhysicalDeviceShaderFloat16Int8Features.md), `VkPhysicalDeviceShaderFloat8FeaturesEXT`, `VkPhysicalDeviceShaderFloatControls2Features`, [VkPhysicalDeviceShaderFmaFeaturesKHR](VkPhysicalDeviceShaderFmaFeaturesKHR.md), `VkPhysicalDeviceShaderImageAtomicInt64FeaturesEXT`, `VkPhysicalDeviceShaderImageFootprintFeaturesNV`, `VkPhysicalDeviceShaderInstrumentationFeaturesARM`, `VkPhysicalDeviceShaderIntegerDotProductFeatures`, `VkPhysicalDeviceShaderIntegerFunctions2FeaturesINTEL`, `VkPhysicalDeviceShaderLongVectorFeaturesEXT`, `VkPhysicalDeviceShaderMaximalReconvergenceFeaturesKHR`, [VkPhysicalDeviceShaderMixedFloatDotProductFeaturesVALVE](VkPhysicalDeviceShaderMixedFloatDotProductFeaturesVALVE.md), `VkPhysicalDeviceShaderModuleIdentifierFeaturesEXT`, `VkPhysicalDeviceShaderMultipleWaitQueuesFeaturesQCOM`, [VkPhysicalDeviceShaderOCPMicroscalingTypesFeaturesEXT](VkPhysicalDeviceShaderOCPMicroscalingTypesFeaturesEXT.md), `VkPhysicalDeviceShaderObjectFeaturesEXT`, `VkPhysicalDeviceShaderQuadControlFeaturesKHR`, `VkPhysicalDeviceShaderRelaxedExtendedInstructionFeaturesKHR`, `VkPhysicalDeviceShaderReplicatedCompositesFeaturesEXT`, `VkPhysicalDeviceShaderSMBuiltinsFeaturesNV`, `VkPhysicalDeviceShaderSplitBarrierFeaturesEXT`, [VkPhysicalDeviceShaderSubgroupExtendedTypesFeatures](VkPhysicalDeviceShaderSubgroupExtendedTypesFeatures.md), `VkPhysicalDeviceShaderSubgroupPartitionedFeaturesEXT`, `VkPhysicalDeviceShaderSubgroupRotateFeatures`, `VkPhysicalDeviceShaderSubgroupUniformControlFlowFeaturesKHR`, `VkPhysicalDeviceShaderTerminateInvocationFeatures`, [VkPhysicalDeviceShaderTileImageFeaturesEXT](VkPhysicalDeviceShaderTileImageFeaturesEXT.md), `VkPhysicalDeviceShaderUniformBufferUnsizedArrayFeaturesEXT`, `VkPhysicalDeviceShaderUntypedPointersFeaturesKHR`, [VkPhysicalDeviceShadingRateImageFeaturesNV](VkPhysicalDeviceShadingRateImageFeaturesNV.md), [VkPhysicalDeviceSubgroupSizeControlFeatures](VkPhysicalDeviceSubgroupSizeControlFeatures.md), `VkPhysicalDeviceSubpassMergeFeedbackFeaturesEXT`, `VkPhysicalDeviceSubpassShadingFeaturesHUAWEI`, [VkPhysicalDeviceSwapchainMaintenance1FeaturesKHR](VkPhysicalDeviceSwapchainMaintenance1FeaturesKHR.md), `VkPhysicalDeviceSynchronization2Features`, [VkPhysicalDeviceTensorFeaturesARM](VkPhysicalDeviceTensorFeaturesARM.md), `VkPhysicalDeviceTexelBufferAlignmentFeaturesEXT`, [VkPhysicalDeviceTextureCompressionASTC3DFeaturesEXT](VkPhysicalDeviceTextureCompressionASTC3DFeaturesEXT.md), [VkPhysicalDeviceTextureCompressionASTCHDRFeatures](VkPhysicalDeviceTextureCompressionASTCHDRFeatures.md), `VkPhysicalDeviceThrottleHintFeaturesSEC`, `VkPhysicalDeviceTileMemoryHeapFeaturesQCOM`, `VkPhysicalDeviceTilePropertiesFeaturesQCOM`, [VkPhysicalDeviceTileShadingFeaturesQCOM](VkPhysicalDeviceTileShadingFeaturesQCOM.md), `VkPhysicalDeviceTimelineSemaphoreFeatures`, `VkPhysicalDeviceTransformFeedbackFeaturesEXT`, [VkPhysicalDeviceUnifiedImageLayoutsFeaturesKHR](VkPhysicalDeviceUnifiedImageLayoutsFeaturesKHR.md), `VkPhysicalDeviceUniformBufferStandardLayoutFeatures`, [VkPhysicalDeviceVariablePointersFeatures](VkPhysicalDeviceVariablePointersFeatures.md), [VkPhysicalDeviceVertexAttributeDivisorFeatures](VkPhysicalDeviceVertexAttributeDivisorFeatures.md), [VkPhysicalDeviceVertexAttributeRobustnessFeaturesEXT](VkPhysicalDeviceVertexAttributeRobustnessFeaturesEXT.md), `VkPhysicalDeviceVertexInputDynamicStateFeaturesEXT`, `VkPhysicalDeviceVideoDecodeVP9FeaturesKHR`, `VkPhysicalDeviceVideoEncodeAV1FeaturesKHR`, [VkPhysicalDeviceVideoEncodeFeedback2FeaturesKHR](VkPhysicalDeviceVideoEncodeFeedback2FeaturesKHR.md), [VkPhysicalDeviceVideoEncodeIntraRefreshFeaturesKHR](VkPhysicalDeviceVideoEncodeIntraRefreshFeaturesKHR.md), [VkPhysicalDeviceVideoEncodeQuantizationMapFeaturesKHR](VkPhysicalDeviceVideoEncodeQuantizationMapFeaturesKHR.md), `VkPhysicalDeviceVideoEncodeRgbConversionFeaturesVALVE`, `VkPhysicalDeviceVideoMaintenance1FeaturesKHR`, [VkPhysicalDeviceVideoMaintenance2FeaturesKHR](VkPhysicalDeviceVideoMaintenance2FeaturesKHR.md), `VkPhysicalDeviceVulkan11Features`, [VkPhysicalDeviceVulkan12Features](VkPhysicalDeviceVulkan12Features.md), `VkPhysicalDeviceVulkan13Features`, `VkPhysicalDeviceVulkan14Features`, [VkPhysicalDeviceVulkanMemoryModelFeatures](VkPhysicalDeviceVulkanMemoryModelFeatures.md), [VkPhysicalDeviceWorkgroupMemoryExplicitLayoutFeaturesKHR](VkPhysicalDeviceWorkgroupMemoryExplicitLayoutFeaturesKHR.md), [VkPhysicalDeviceYcbcr2Plane444FormatsFeaturesEXT](VkPhysicalDeviceYcbcr2Plane444FormatsFeaturesEXT.md), `VkPhysicalDeviceYcbcrDegammaFeaturesQCOM`, `VkPhysicalDeviceYcbcrImageArraysFeaturesEXT`, `VkPhysicalDeviceZeroInitializeDeviceMemoryFeaturesEXT`, or `VkPhysicalDeviceZeroInitializeWorkgroupMemoryFeatures`
*  The `sType` value of each structure in the `pNext` chain must be unique, with the exception of structures of type [VkDeviceDeviceMemoryReportCreateInfoEXT](VkDeviceDeviceMemoryReportCreateInfoEXT.md) or `VkDevicePrivateDataCreateInfo`
*  `flags` must be `0`
*  If `queueCreateInfoCount` is not `0`, `pQueueCreateInfos` must be a valid pointer to an array of `queueCreateInfoCount` valid [VkDeviceQueueCreateInfo](VkDeviceQueueCreateInfo.md) structures
*  If `enabledExtensionCount` is not `0`, `ppEnabledExtensionNames` must be a valid pointer to an array of `enabledExtensionCount` null-terminated UTF-8 strings
*  If `pEnabledFeatures` is not `NULL`, `pEnabledFeatures` must be a valid pointer to a valid [VkPhysicalDeviceFeatures](VkPhysicalDeviceFeatures.md) structure

## See Also

reflink:VK_VERSION_1_0, tlink:VkDeviceCreateFlags, [VkDeviceQueueCreateInfo](VkDeviceQueueCreateInfo.md), [VkPhysicalDeviceFeatures](VkPhysicalDeviceFeatures.md), [VkStructureType](VkStructureType.md), [vkCreateDevice](vkCreateDevice.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDeviceCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDeviceDeviceMemoryReportCreateInfoEXT](VkDeviceDeviceMemoryReportCreateInfoEXT.md), [VkDeviceGroupDeviceCreateInfo](VkDeviceGroupDeviceCreateInfo.md), [VkDeviceQueueCreateInfo](VkDeviceQueueCreateInfo.md), [VkDeviceQueueShaderCoreControlCreateInfoARM](VkDeviceQueueShaderCoreControlCreateInfoARM.md), [VkPhysicalDevice16BitStorageFeatures](VkPhysicalDevice16BitStorageFeatures.md), [VkPhysicalDevice4444FormatsFeaturesEXT](VkPhysicalDevice4444FormatsFeaturesEXT.md), [VkPhysicalDevice8BitStorageFeatures](VkPhysicalDevice8BitStorageFeatures.md), [VkPhysicalDeviceAccelerationStructureFeaturesKHR](VkPhysicalDeviceAccelerationStructureFeaturesKHR.md), [VkPhysicalDeviceAntiLagFeaturesAMD](VkPhysicalDeviceAntiLagFeaturesAMD.md), [VkPhysicalDeviceBlendOperationAdvancedFeaturesEXT](VkPhysicalDeviceBlendOperationAdvancedFeaturesEXT.md), [VkPhysicalDeviceBorderColorSwizzleFeaturesEXT](VkPhysicalDeviceBorderColorSwizzleFeaturesEXT.md), [VkPhysicalDeviceBufferDeviceAddressFeatures](VkPhysicalDeviceBufferDeviceAddressFeatures.md), [VkPhysicalDeviceBufferDeviceAddressFeaturesEXT](VkPhysicalDeviceBufferDeviceAddressFeaturesEXT.md), [VkPhysicalDeviceCooperativeMatrix2FeaturesNV](VkPhysicalDeviceCooperativeMatrix2FeaturesNV.md), [VkPhysicalDeviceCooperativeMatrixDecodeVectorFeaturesNV](VkPhysicalDeviceCooperativeMatrixDecodeVectorFeaturesNV.md), [VkPhysicalDeviceCooperativeMatrixMaintenance1FeaturesEXT](VkPhysicalDeviceCooperativeMatrixMaintenance1FeaturesEXT.md), [VkPhysicalDeviceCustomBorderColorFeaturesEXT](VkPhysicalDeviceCustomBorderColorFeaturesEXT.md), [VkPhysicalDeviceDataGraphFeaturesARM](VkPhysicalDeviceDataGraphFeaturesARM.md), [VkPhysicalDeviceDepthBiasControlFeaturesEXT](VkPhysicalDeviceDepthBiasControlFeaturesEXT.md), [VkPhysicalDeviceDepthClipEnableFeaturesEXT](VkPhysicalDeviceDepthClipEnableFeaturesEXT.md), [VkPhysicalDeviceDescriptorBufferFeaturesEXT](VkPhysicalDeviceDescriptorBufferFeaturesEXT.md), [VkPhysicalDeviceDescriptorIndexingFeatures](VkPhysicalDeviceDescriptorIndexingFeatures.md), [VkPhysicalDeviceDeviceGeneratedCommandsComputeFeaturesNV](VkPhysicalDeviceDeviceGeneratedCommandsComputeFeaturesNV.md), [VkPhysicalDeviceDeviceGeneratedCommandsFeaturesEXT](VkPhysicalDeviceDeviceGeneratedCommandsFeaturesEXT.md), [VkPhysicalDeviceDynamicRenderingUnusedAttachmentsFeaturesEXT](VkPhysicalDeviceDynamicRenderingUnusedAttachmentsFeaturesEXT.md), [VkPhysicalDeviceExtendedDynamicState2FeaturesEXT](VkPhysicalDeviceExtendedDynamicState2FeaturesEXT.md), [VkPhysicalDeviceExtendedDynamicState3FeaturesEXT](VkPhysicalDeviceExtendedDynamicState3FeaturesEXT.md), [VkPhysicalDeviceExtendedFlagsFeaturesKHR](VkPhysicalDeviceExtendedFlagsFeaturesKHR.md), [VkPhysicalDeviceExternalMemoryScreenBufferFeaturesQNX](VkPhysicalDeviceExternalMemoryScreenBufferFeaturesQNX.md), [VkPhysicalDeviceFaultFeaturesKHR](VkPhysicalDeviceFaultFeaturesKHR.md).
