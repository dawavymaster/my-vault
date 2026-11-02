---
title: "VkDataGraphPipelineBuiltinModelCreateInfoQCOM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_ARM_data_graph/graphs.adoc"
license: "CC-BY-4.0"
---

# VkDataGraphPipelineBuiltinModelCreateInfoQCOM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_ARM_data_graph/graphs.adoc). Copyright 2022-2025 Arm Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDataGraphPipelineBuiltinModelCreateInfoQCOM - Structure specifying a built-in model for the newly created data graph pipeline

## C Specification

The `VkDataGraphPipelineBuiltinModelCreateInfoQCOM` structure is defined
as:

```c
typedef struct VkDataGraphPipelineBuiltinModelCreateInfoQCOM {
    VkStructureType                                        sType;
    const void*                                            pNext;
    const VkPhysicalDeviceDataGraphOperationSupportARM*    pOperation;
} VkDataGraphPipelineBuiltinModelCreateInfoQCOM;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `pOperation` is a `VkPhysicalDeviceDataGraphOperationSupportARM`
    specifying the built-in operation.

## Description

The `pipelineCache` is ignored for the creation of this pipeline.

Applications can specify arguments to the built-in operation named in
`pOperation` with `VkDataGraphPipelineCompilerControlCreateInfoARM`.

Applications should verify that the `pVendorOptions`, `layout`, and
other state included with this pipeline creation are compatible with the
`pOperation`.
Implementations may fail if any state is not compatible and return
`VK_PIPELINE_COMPILE_REQUIRED`.

**NOTE**
Built-in models are defined by the provider of the model, therefore Vulkan
does not define model compatibility.
The application should refer to the provider of the built-in model for
guidance on compatibility.

### Valid Usage
  * 
    All members of `pOperation` must be identical to a
    `VkQueueFamilyDataGraphPropertiesARM`::`operation` retrieved
    from [vkGetPhysicalDeviceQueueFamilyDataGraphPropertiesARM](vkGetPhysicalDeviceQueueFamilyDataGraphPropertiesARM.md) with the
    `physicalDevice` that was used to create `device` and paired in
    the retrieved results with a
    `VkQueueFamilyDataGraphPropertiesARM`::`engine` identical to an
    element of
    `VkDataGraphProcessingEngineCreateInfoARM`::`pProcessingEngines`
    provided in the `pNext` chain

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DATA_GRAPH_PIPELINE_BUILTIN_MODEL_CREATE_INFO_QCOM`
*  `pOperation` must be a valid pointer to a valid `VkPhysicalDeviceDataGraphOperationSupportARM` structure

### Structure Chaining
Extends the structure::
  * [VkDataGraphPipelineCreateInfoARM](VkDataGraphPipelineCreateInfoARM.md)

## See Also

reflink:VK_QCOM_data_graph_model, `VkPhysicalDeviceDataGraphOperationSupportARM`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDataGraphPipelineBuiltinModelCreateInfoQCOM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDataGraphPipelineCreateInfoARM](VkDataGraphPipelineCreateInfoARM.md), [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceQueueFamilyDataGraphPropertiesARM](vkGetPhysicalDeviceQueueFamilyDataGraphPropertiesARM.md).
