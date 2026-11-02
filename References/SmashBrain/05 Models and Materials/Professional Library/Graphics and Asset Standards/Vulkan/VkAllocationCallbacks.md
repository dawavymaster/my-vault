---
title: "VkAllocationCallbacks"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# VkAllocationCallbacks

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkAllocationCallbacks - Structure containing callback function pointers for memory allocation

## C Specification

Allocators are provided by the application as a pointer to a
`VkAllocationCallbacks` structure:

```c
typedef struct VkAllocationCallbacks {
    void*                                   pUserData;
    PFN_vkAllocationFunction                pfnAllocation;
    PFN_vkReallocationFunction              pfnReallocation;
    PFN_vkFreeFunction                      pfnFree;
    PFN_vkInternalAllocationNotification    pfnInternalAllocation;
    PFN_vkInternalFreeNotification          pfnInternalFree;
} VkAllocationCallbacks;
```

## Members

## Description

  * `pUserData` is `NULL` or an application-defined user data pointer to
    be interpreted by the implementation of the callbacks.
    When any of the callbacks in `VkAllocationCallbacks` are called, the
    Vulkan implementation will pass this value as the first parameter to the
    callback.
    This value can vary each time an allocator is passed into a command,
    even when the same object takes an allocator in multiple commands.
  * `pfnAllocation` is a tlink:PFN_vkAllocationFunction pointer to an
    application-defined memory allocation function.
  * `pfnReallocation` is a tlink:PFN_vkReallocationFunction pointer to
    an application-defined memory reallocation function.
  * `pfnFree` is a tlink:PFN_vkFreeFunction pointer to an
    application-defined memory free function.
  * `pfnInternalAllocation` is a
    tlink:PFN_vkInternalAllocationNotification pointer to an
    application-defined function that is called by the implementation when
    the implementation makes internal allocations.
  * `pfnInternalFree` is a tlink:PFN_vkInternalFreeNotification pointer
    to an application-defined function that is called by the implementation
    when the implementation frees internal allocations.

### Valid Usage
  * 
    `pfnAllocation` must be a valid pointer to a valid
    application-defined tlink:PFN_vkAllocationFunction
  * 
    `pfnReallocation` must be a valid pointer to a valid
    application-defined tlink:PFN_vkReallocationFunction
  * 
    `pfnFree` must be a valid pointer to a valid application-defined
    tlink:PFN_vkFreeFunction
  * 
    If either of `pfnInternalAllocation` or `pfnInternalFree` is not
    `NULL`, both must be valid callbacks

## See Also

tlink:PFN_vkAllocationFunction, tlink:PFN_vkFreeFunction, tlink:PFN_vkInternalAllocationNotification, tlink:PFN_vkInternalFreeNotification, tlink:PFN_vkReallocationFunction, reflink:VK_VERSION_1_0, [vkAllocateMemory](vkAllocateMemory.md), [vkCreateAccelerationStructure2KHR](vkCreateAccelerationStructure2KHR.md), [vkCreateAccelerationStructureKHR](vkCreateAccelerationStructureKHR.md), [vkCreateAccelerationStructureNV](vkCreateAccelerationStructureNV.md), [vkCreateAndroidSurfaceKHR](vkCreateAndroidSurfaceKHR.md), [vkCreateBuffer](vkCreateBuffer.md), [vkCreateBufferCollectionFUCHSIA](vkCreateBufferCollectionFUCHSIA.md), [vkCreateBufferView](vkCreateBufferView.md), `vkCreateCommandPool`, [vkCreateComputePipelines](vkCreateComputePipelines.md), `vkCreateCuFunctionNVX`, `vkCreateCuModuleNVX`, `vkCreateCudaFunctionNV`, [vkCreateCudaModuleNV](vkCreateCudaModuleNV.md), `vkCreateDataGraphPipelineSessionARM`, [vkCreateDataGraphPipelinesARM](vkCreateDataGraphPipelinesARM.md), [vkCreateDebugReportCallbackEXT](vkCreateDebugReportCallbackEXT.md), [vkCreateDebugUtilsMessengerEXT](vkCreateDebugUtilsMessengerEXT.md), `vkCreateDeferredOperationKHR`, [vkCreateDescriptorPool](vkCreateDescriptorPool.md), [vkCreateDescriptorSetLayout](vkCreateDescriptorSetLayout.md), [vkCreateDescriptorUpdateTemplate](vkCreateDescriptorUpdateTemplate.md), [vkCreateDescriptorUpdateTemplate](vkCreateDescriptorUpdateTemplate.md), [vkCreateDevice](vkCreateDevice.md), [vkCreateDirectFBSurfaceEXT](vkCreateDirectFBSurfaceEXT.md), [vkCreateDisplayModeKHR](vkCreateDisplayModeKHR.md), [vkCreateDisplayPlaneSurfaceKHR](vkCreateDisplayPlaneSurfaceKHR.md), [vkCreateEvent](vkCreateEvent.md), [vkCreateExecutionGraphPipelinesAMDX](vkCreateExecutionGraphPipelinesAMDX.md), [vkCreateExternalComputeQueueNV](vkCreateExternalComputeQueueNV.md), `vkCreateFence`, `vkCreateFramebuffer`, [vkCreateGpaSessionAMD](vkCreateGpaSessionAMD.md), [vkCreateGraphicsPipelines](vkCreateGraphicsPipelines.md), [vkCreateHeadlessSurfaceEXT](vkCreateHeadlessSurfaceEXT.md), [vkCreateIOSSurfaceMVK](vkCreateIOSSurfaceMVK.md), `vkCreateImage`, [vkCreateImagePipeSurfaceFUCHSIA](vkCreateImagePipeSurfaceFUCHSIA.md), [vkCreateImageView](vkCreateImageView.md), [vkCreateIndirectCommandsLayoutEXT](vkCreateIndirectCommandsLayoutEXT.md), [vkCreateIndirectCommandsLayoutNV](vkCreateIndirectCommandsLayoutNV.md), [vkCreateIndirectExecutionSetEXT](vkCreateIndirectExecutionSetEXT.md), [vkCreateInstance](vkCreateInstance.md), [vkCreateMacOSSurfaceMVK](vkCreateMacOSSurfaceMVK.md), [vkCreateMetalSurfaceEXT](vkCreateMetalSurfaceEXT.md), [vkCreateMicromapEXT](vkCreateMicromapEXT.md), [vkCreateOpticalFlowSessionNV](vkCreateOpticalFlowSessionNV.md), [vkCreatePipelineBinariesKHR](vkCreatePipelineBinariesKHR.md), [vkCreatePipelineCache](vkCreatePipelineCache.md), [vkCreatePipelineLayout](vkCreatePipelineLayout.md), [vkCreatePrivateDataSlot](vkCreatePrivateDataSlot.md), [vkCreatePrivateDataSlot](vkCreatePrivateDataSlot.md), [vkCreateQueryPool](vkCreateQueryPool.md), [vkCreateRayTracingPipelinesKHR](vkCreateRayTracingPipelinesKHR.md), [vkCreateRayTracingPipelinesNV](vkCreateRayTracingPipelinesNV.md), [vkCreateRenderPass](vkCreateRenderPass.md), [vkCreateRenderPass2](vkCreateRenderPass2.md), [vkCreateRenderPass2](vkCreateRenderPass2.md), `vkCreateSampler`, [vkCreateSamplerYcbcrConversion](vkCreateSamplerYcbcrConversion.md), [vkCreateSamplerYcbcrConversion](vkCreateSamplerYcbcrConversion.md), [vkCreateScreenSurfaceQNX](vkCreateScreenSurfaceQNX.md), [vkCreateSemaphore](vkCreateSemaphore.md), [vkCreateShaderInstrumentationARM](vkCreateShaderInstrumentationARM.md), [vkCreateShaderModule](vkCreateShaderModule.md), [vkCreateShadersEXT](vkCreateShadersEXT.md), [vkCreateSharedSwapchainsKHR](vkCreateSharedSwapchainsKHR.md), [vkCreateStreamDescriptorSurfaceGGP](vkCreateStreamDescriptorSurfaceGGP.md), [vkCreateSurfaceOHOS](vkCreateSurfaceOHOS.md), [vkCreateSwapchainKHR](vkCreateSwapchainKHR.md), `vkCreateTensorARM`, [vkCreateTensorViewARM](vkCreateTensorViewARM.md), [vkCreateUbmSurfaceSEC](vkCreateUbmSurfaceSEC.md), [vkCreateValidationCacheEXT](vkCreateValidationCacheEXT.md), [vkCreateViSurfaceNN](vkCreateViSurfaceNN.md), [vkCreateVideoSessionKHR](vkCreateVideoSessionKHR.md), [vkCreateVideoSessionParametersKHR](vkCreateVideoSessionParametersKHR.md), [vkCreateWaylandSurfaceKHR](vkCreateWaylandSurfaceKHR.md), [vkCreateWin32SurfaceKHR](vkCreateWin32SurfaceKHR.md), [vkCreateXcbSurfaceKHR](vkCreateXcbSurfaceKHR.md), [vkCreateXlibSurfaceKHR](vkCreateXlibSurfaceKHR.md), `vkDestroyAccelerationStructureKHR`, `vkDestroyAccelerationStructureNV`, `vkDestroyBuffer`, `vkDestroyBufferCollectionFUCHSIA`, `vkDestroyBufferView`, [vkDestroyCommandPool](vkDestroyCommandPool.md), `vkDestroyCuFunctionNVX`, `vkDestroyCuModuleNVX`, `vkDestroyCudaFunctionNV`, `vkDestroyCudaModuleNV`, `vkDestroyDataGraphPipelineSessionARM`, [vkDestroyDebugReportCallbackEXT](vkDestroyDebugReportCallbackEXT.md), [vkDestroyDebugUtilsMessengerEXT](vkDestroyDebugUtilsMessengerEXT.md), `vkDestroyDeferredOperationKHR`, [vkDestroyDescriptorPool](vkDestroyDescriptorPool.md), `vkDestroyDescriptorSetLayout`, `vkDestroyDescriptorUpdateTemplate`, `vkDestroyDescriptorUpdateTemplate`, [vkDestroyDevice](vkDestroyDevice.md), `vkDestroyEvent`, `vkDestroyExternalComputeQueueNV`, `vkDestroyFence`, `vkDestroyFramebuffer`, `vkDestroyGpaSessionAMD`, `vkDestroyImage`, `vkDestroyImageView`, `vkDestroyIndirectCommandsLayoutEXT`, `vkDestroyIndirectCommandsLayoutNV`, `vkDestroyIndirectExecutionSetEXT`, [vkDestroyInstance](vkDestroyInstance.md), `vkDestroyMicromapEXT`, `vkDestroyOpticalFlowSessionNV`, `vkDestroyPipeline`, `vkDestroyPipelineBinaryKHR`, `vkDestroyPipelineCache`, `vkDestroyPipelineLayout`, `vkDestroyPrivateDataSlot`, `vkDestroyPrivateDataSlot`, `vkDestroyQueryPool`, `vkDestroyRenderPass`, `vkDestroySampler`, `vkDestroySamplerYcbcrConversion`, `vkDestroySamplerYcbcrConversion`, [vkDestroySemaphore](vkDestroySemaphore.md), [vkDestroyShaderEXT](vkDestroyShaderEXT.md), `vkDestroyShaderInstrumentationARM`, `vkDestroyShaderModule`, [vkDestroySurfaceKHR](vkDestroySurfaceKHR.md), [vkDestroySwapchainKHR](vkDestroySwapchainKHR.md), `vkDestroyTensorARM`, `vkDestroyTensorViewARM`, `vkDestroyValidationCacheEXT`, `vkDestroyVideoSessionKHR`, `vkDestroyVideoSessionParametersKHR`, [vkFreeMemory](vkFreeMemory.md), [vkRegisterDeviceEventEXT](vkRegisterDeviceEventEXT.md), [vkRegisterDisplayEventEXT](vkRegisterDisplayEventEXT.md), [vkReleaseCapturedPipelineDataKHR](vkReleaseCapturedPipelineDataKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkAllocationCallbacks).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [vkAllocateMemory](vkAllocateMemory.md), [vkCreateAccelerationStructure2KHR](vkCreateAccelerationStructure2KHR.md), [vkCreateAccelerationStructureKHR](vkCreateAccelerationStructureKHR.md), [vkCreateAccelerationStructureNV](vkCreateAccelerationStructureNV.md), [vkCreateAndroidSurfaceKHR](vkCreateAndroidSurfaceKHR.md), [vkCreateBuffer](vkCreateBuffer.md), [vkCreateBufferCollectionFUCHSIA](vkCreateBufferCollectionFUCHSIA.md), [vkCreateBufferView](vkCreateBufferView.md), [vkCreateComputePipelines](vkCreateComputePipelines.md), [vkCreateCudaModuleNV](vkCreateCudaModuleNV.md), [vkCreateDataGraphPipelinesARM](vkCreateDataGraphPipelinesARM.md), [vkCreateDebugReportCallbackEXT](vkCreateDebugReportCallbackEXT.md), [vkCreateDebugUtilsMessengerEXT](vkCreateDebugUtilsMessengerEXT.md), [vkCreateDescriptorPool](vkCreateDescriptorPool.md), [vkCreateDescriptorSetLayout](vkCreateDescriptorSetLayout.md), [vkCreateDescriptorUpdateTemplate](vkCreateDescriptorUpdateTemplate.md), [vkCreateDevice](vkCreateDevice.md), [vkCreateDirectFBSurfaceEXT](vkCreateDirectFBSurfaceEXT.md), [vkCreateDisplayModeKHR](vkCreateDisplayModeKHR.md), [vkCreateDisplayPlaneSurfaceKHR](vkCreateDisplayPlaneSurfaceKHR.md), [vkCreateEvent](vkCreateEvent.md), [vkCreateExecutionGraphPipelinesAMDX](vkCreateExecutionGraphPipelinesAMDX.md), [vkCreateExternalComputeQueueNV](vkCreateExternalComputeQueueNV.md), [vkCreateGpaSessionAMD](vkCreateGpaSessionAMD.md), [vkCreateGraphicsPipelines](vkCreateGraphicsPipelines.md), [vkCreateHeadlessSurfaceEXT](vkCreateHeadlessSurfaceEXT.md), [vkCreateIOSSurfaceMVK](vkCreateIOSSurfaceMVK.md), [vkCreateImagePipeSurfaceFUCHSIA](vkCreateImagePipeSurfaceFUCHSIA.md), [vkCreateImageView](vkCreateImageView.md), [vkCreateIndirectCommandsLayoutEXT](vkCreateIndirectCommandsLayoutEXT.md).
