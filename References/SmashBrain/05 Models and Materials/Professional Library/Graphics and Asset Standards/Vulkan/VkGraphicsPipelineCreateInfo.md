---
title: "VkGraphicsPipelineCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# VkGraphicsPipelineCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkGraphicsPipelineCreateInfo - Structure specifying parameters of a newly created graphics pipeline

## C Specification

The `VkGraphicsPipelineCreateInfo` structure is defined as:

```c
typedef struct VkGraphicsPipelineCreateInfo {
    VkStructureType                                  sType;
    const void*                                      pNext;
    VkPipelineCreateFlags                            flags;
    uint32_t                                         stageCount;
    const VkPipelineShaderStageCreateInfo*           pStages;
    const VkPipelineVertexInputStateCreateInfo*      pVertexInputState;
    const VkPipelineInputAssemblyStateCreateInfo*    pInputAssemblyState;
    const VkPipelineTessellationStateCreateInfo*     pTessellationState;
    const VkPipelineViewportStateCreateInfo*         pViewportState;
    const VkPipelineRasterizationStateCreateInfo*    pRasterizationState;
    const VkPipelineMultisampleStateCreateInfo*      pMultisampleState;
    const VkPipelineDepthStencilStateCreateInfo*     pDepthStencilState;
    const VkPipelineColorBlendStateCreateInfo*       pColorBlendState;
    const VkPipelineDynamicStateCreateInfo*          pDynamicState;
    VkPipelineLayout                                 layout;
    VkRenderPass                                     renderPass;
    uint32_t                                         subpass;
    VkPipeline                                       basePipelineHandle;
    int32_t                                          basePipelineIndex;
} VkGraphicsPipelineCreateInfo;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of [VkPipelineCreateFlagBits](VkPipelineCreateFlagBits.md) specifying
    how the pipeline will be generated.
  * `stageCount` is the number of entries in the `pStages` array.
  * `pStages` is a pointer to an array of `stageCount`
    [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md) structures describing the set of
    the shader stages to be included in the graphics pipeline.
  * `pVertexInputState` is a pointer to a
    [VkPipelineVertexInputStateCreateInfo](VkPipelineVertexInputStateCreateInfo.md) structure.
    It is ignored if the pipeline includes a mesh shader stage.
    It can be `NULL` if the pipeline is created with the
    `VK_DYNAMIC_STATE_VERTEX_INPUT_EXT` dynamic state set.
  * `pInputAssemblyState` is a pointer to a
    [VkPipelineInputAssemblyStateCreateInfo](VkPipelineInputAssemblyStateCreateInfo.md) structure which determines
    input assembly behavior for vertex shading, as described in [Drawing Commands](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#drawing).
     If the
    ``VK_EXT_extended_dynamic_state3`` extension is enabled, it can be
    `NULL` if the pipeline is created with both
    `VK_DYNAMIC_STATE_PRIMITIVE_RESTART_ENABLE`, and
    `VK_DYNAMIC_STATE_PRIMITIVE_TOPOLOGY` dynamic states set and
    [`dynamicPrimitiveTopologyUnrestricted`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-dynamicPrimitiveTopologyUnrestricted) is `VK_TRUE`.
    It is ignored if the pipeline includes a mesh shader stage.
  * `pTessellationState` is a pointer to a
    `VkPipelineTessellationStateCreateInfo` structure defining
    tessellation state used by tessellation shaders.
    It can be `NULL` if the pipeline is created with the
    `VK_DYNAMIC_STATE_PATCH_CONTROL_POINTS_EXT` dynamic state set.
  * `pViewportState` is a pointer to a
    [VkPipelineViewportStateCreateInfo](VkPipelineViewportStateCreateInfo.md) structure defining viewport
    state used when rasterization is enabled.
     If the
    ``VK_EXT_extended_dynamic_state3`` extension is enabled, it can be
    `NULL` if the pipeline is created with both
    `VK_DYNAMIC_STATE_VIEWPORT_WITH_COUNT`, and
    `VK_DYNAMIC_STATE_SCISSOR_WITH_COUNT` dynamic states set.
  * `pRasterizationState` is a pointer to a
    [VkPipelineRasterizationStateCreateInfo](VkPipelineRasterizationStateCreateInfo.md) structure defining
    rasterization state.
     If the
    ``VK_EXT_extended_dynamic_state3`` extension is enabled, it can be
    `NULL` if the pipeline is created with all of
    `VK_DYNAMIC_STATE_DEPTH_CLAMP_ENABLE_EXT`,
    `VK_DYNAMIC_STATE_RASTERIZER_DISCARD_ENABLE`,
    `VK_DYNAMIC_STATE_POLYGON_MODE_EXT`,
    `VK_DYNAMIC_STATE_CULL_MODE`, `VK_DYNAMIC_STATE_FRONT_FACE`,
    `VK_DYNAMIC_STATE_DEPTH_BIAS_ENABLE`,
    `VK_DYNAMIC_STATE_DEPTH_BIAS`, and `VK_DYNAMIC_STATE_LINE_WIDTH`
    dynamic states set.
  * `pMultisampleState` is a pointer to a
    [VkPipelineMultisampleStateCreateInfo](VkPipelineMultisampleStateCreateInfo.md) structure defining
    multisample state used when rasterization is enabled.
     If the
    ``VK_EXT_extended_dynamic_state3`` extension is enabled, it can be
    `NULL` if the pipeline is created with all of
    `VK_DYNAMIC_STATE_RASTERIZATION_SAMPLES_EXT`,
    `VK_DYNAMIC_STATE_SAMPLE_MASK_EXT`, and
    `VK_DYNAMIC_STATE_ALPHA_TO_COVERAGE_ENABLE_EXT` dynamic states set,
    and either the [alphaToOne](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-alphaToOne) feature is not
    enabled or `VK_DYNAMIC_STATE_ALPHA_TO_ONE_ENABLE_EXT` is set, in
    which case
    [VkPipelineMultisampleStateCreateInfo](VkPipelineMultisampleStateCreateInfo.md)::`sampleShadingEnable` is
    assumed to be `VK_FALSE`.
  * `pDepthStencilState` is a pointer to a
    [VkPipelineDepthStencilStateCreateInfo](VkPipelineDepthStencilStateCreateInfo.md) structure defining
    depth/stencil state used when rasterization is enabled for depth or
    stencil attachments accessed during rendering.
     If the
    ``VK_EXT_extended_dynamic_state3`` extension is enabled, it can be
    `NULL` if the pipeline is created with all of
    `VK_DYNAMIC_STATE_DEPTH_TEST_ENABLE`,
    `VK_DYNAMIC_STATE_DEPTH_WRITE_ENABLE`,
    `VK_DYNAMIC_STATE_DEPTH_COMPARE_OP`,
    `VK_DYNAMIC_STATE_DEPTH_BOUNDS_TEST_ENABLE`,
    `VK_DYNAMIC_STATE_STENCIL_TEST_ENABLE`,
    `VK_DYNAMIC_STATE_STENCIL_OP`, and
    `VK_DYNAMIC_STATE_DEPTH_BOUNDS` dynamic states set.
  * `pColorBlendState` is a pointer to a
    [VkPipelineColorBlendStateCreateInfo](VkPipelineColorBlendStateCreateInfo.md) structure defining color blend
    state used when rasterization is enabled for any color attachments
    accessed during rendering.
     If the
    ``VK_EXT_extended_dynamic_state3`` extension is enabled, it can be
    `NULL` if the pipeline is created with all of
    `VK_DYNAMIC_STATE_LOGIC_OP_ENABLE_EXT`,
    `VK_DYNAMIC_STATE_LOGIC_OP_EXT`,
    `VK_DYNAMIC_STATE_COLOR_BLEND_ENABLE_EXT`,
    `VK_DYNAMIC_STATE_COLOR_BLEND_EQUATION_EXT`,
    `VK_DYNAMIC_STATE_COLOR_WRITE_MASK_EXT`, and
    `VK_DYNAMIC_STATE_BLEND_CONSTANTS` dynamic states set.
  * `pDynamicState` is a pointer to a
    [VkPipelineDynamicStateCreateInfo](VkPipelineDynamicStateCreateInfo.md) structure defining which
    properties of the pipeline state object are dynamic and can be changed
    independently of the pipeline state.
    This can be `NULL`, which means no state in the pipeline is considered
    dynamic.
  * `layout` is the description of binding locations used by both the
    pipeline and descriptor sets used with the pipeline.
    If
    [VkPhysicalDeviceProperties](VkPhysicalDeviceProperties.md)::`apiVersion` is greater than or
    equal to Vulkan 1.3
or
    `VK_KHR_maintenance4` is enabled
    `layout` must not be accessed by the implementation outside of the
    duration of the command this structure is passed to.
  * `renderPass` is a handle to a render pass object describing the
    environment in which the pipeline will be used.
    The pipeline must only be used with a render pass instance compatible
    with the one provided.
    See [Render Pass Compatibility](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-compatibility) for more
    information.
    The implementation must not access this object outside of the duration
    of the command this structure is passed to.
  * `subpass` is the index of the subpass in the render pass where this
    pipeline will be used.
  * `basePipelineHandle` is a pipeline to derive from.
  * `basePipelineIndex` is an index into the `pCreateInfos`
    parameter to use as a pipeline to derive from.

## Description

The parameters `basePipelineHandle` and `basePipelineIndex` are
described in more detail in [Pipeline
Derivatives](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-pipeline-derivatives).

If any shader stage fails to compile,
the compile log will be reported back to the application, and
`VK_ERROR_INVALID_SHADER_NV` will be generated.

**NOTE**
With ``VK_EXT_extended_dynamic_state3``, it is possible that many of
the `VkGraphicsPipelineCreateInfo` members above can be `NULL` because
all their state is dynamic and therefore ignored.
This is optional so the application can still use a valid pointer if it
needs to set the `pNext` or `flags` fields to specify state for
other extensions.

The state required for a graphics pipeline is divided into
[vertex input state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-vertex-input),
[pre-rasterization shader
state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), [fragment shader
state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader), and [fragment output
state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output).

### Vertex Input State

Vertex input state is defined by:

  * [VkPipelineVertexInputStateCreateInfo](VkPipelineVertexInputStateCreateInfo.md)
  * [VkPipelineInputAssemblyStateCreateInfo](VkPipelineInputAssemblyStateCreateInfo.md)

If
this pipeline specifies
[pre-rasterization state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization)
either directly or by including it as a pipeline library and its
`pStages` includes a vertex shader, this state must be specified to
create a [complete graphics pipeline](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-complete).

If a pipeline includes
`VK_GRAPHICS_PIPELINE_LIBRARY_VERTEX_INPUT_INTERFACE_BIT_EXT` in
[VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md)::`flags` either explicitly
or as a default, and either the conditions requiring this state for a
[complete graphics pipeline](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-complete) are met
or this pipeline does not specify
[pre-rasterization state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) in
any way, that pipeline must specify this state directly.

### Pre-Rasterization Shader State

Pre-rasterization shader state is defined by:

  * [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md) entries for:
    * Vertex shaders
    * Tessellation control shaders
    * Tessellation evaluation shaders
    * Geometry shaders
    * Task shaders
    * Mesh shaders
  * Within the [VkPipelineLayout](VkPipelineLayout.md), all descriptor sets with
    pre-rasterization shader bindings if
    `VK_PIPELINE_LAYOUT_CREATE_INDEPENDENT_SETS_BIT_EXT` was specified.
    * If `VK_PIPELINE_LAYOUT_CREATE_INDEPENDENT_SETS_BIT_EXT` was not
     specified, the full pipeline layout must be specified.
  * [VkPipelineViewportStateCreateInfo](VkPipelineViewportStateCreateInfo.md)
  * [VkPipelineRasterizationStateCreateInfo](VkPipelineRasterizationStateCreateInfo.md)
  * `VkPipelineTessellationStateCreateInfo`
  * `VkRenderPass` and `subpass` parameter
  * The `viewMask` parameter of [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)
    (formats are ignored)
  * [VkPipelineDiscardRectangleStateCreateInfoEXT](VkPipelineDiscardRectangleStateCreateInfoEXT.md)
  * [VkPipelineFragmentShadingRateStateCreateInfoKHR](VkPipelineFragmentShadingRateStateCreateInfoKHR.md)
  * Inclusion/omission of the
    `VK_PIPELINE_CREATE_2_PER_LAYER_FRAGMENT_DENSITY_BIT_VALVE` flag

This state must be specified to create a
[complete graphics pipeline](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-complete).

If either the `pNext` chain includes a
[VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md) structure with
`VK_GRAPHICS_PIPELINE_LIBRARY_PRE_RASTERIZATION_SHADERS_BIT_EXT`
included in `flags`, or it is not specified and would default to include
that value, this state must be specified in the pipeline.

### Fragment Shader State

Fragment shader state is defined by:

  * A [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md) entry for the fragment shader
  * Within the [VkPipelineLayout](VkPipelineLayout.md), all descriptor sets with fragment
    shader bindings if
    `VK_PIPELINE_LAYOUT_CREATE_INDEPENDENT_SETS_BIT_EXT` was specified.
    * If `VK_PIPELINE_LAYOUT_CREATE_INDEPENDENT_SETS_BIT_EXT` was not
     specified, the full pipeline layout must be specified.
  * [VkPipelineMultisampleStateCreateInfo](VkPipelineMultisampleStateCreateInfo.md)
    if [sample shading](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-sampleshading) is enabled or
    `renderpass` is not dlink:VK_NULL_HANDLE
  * [VkPipelineDepthStencilStateCreateInfo](VkPipelineDepthStencilStateCreateInfo.md)
  * `VkRenderPass` and `subpass` parameter
  * The `viewMask` parameter of [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)
    (formats are ignored)
  * [VkPipelineFragmentShadingRateStateCreateInfoKHR](VkPipelineFragmentShadingRateStateCreateInfoKHR.md)
  * [VkPipelineFragmentShadingRateEnumStateCreateInfoNV](VkPipelineFragmentShadingRateEnumStateCreateInfoNV.md)
  * [VkPipelineRepresentativeFragmentTestStateCreateInfoNV](VkPipelineRepresentativeFragmentTestStateCreateInfoNV.md)
  * Inclusion/omission of the
    `VK_PIPELINE_RASTERIZATION_STATE_CREATE_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR`
    flag
  * Inclusion/omission of the
    `VK_PIPELINE_RASTERIZATION_STATE_CREATE_FRAGMENT_DENSITY_MAP_ATTACHMENT_BIT_EXT`
    flag
  * [VkRenderingInputAttachmentIndexInfo](VkRenderingInputAttachmentIndexInfo.md)
  * Inclusion/omission of the
    `VK_PIPELINE_CREATE_2_PER_LAYER_FRAGMENT_DENSITY_BIT_VALVE` flag
  * The `customResolve` parameter of [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md).
    Formats are ignored, and not including the structure behaves identically
    to setting `customResolve` to `VK_FALSE`, unlike in
    [fragment output interface
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output).

If
a pipeline specifies
[pre-rasterization state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization)
either directly or by including it as a pipeline library and
`rasterizerDiscardEnable` is `VK_FALSE`
or `VK_DYNAMIC_STATE_RASTERIZER_DISCARD_ENABLE` is used,
this state must be specified to create a
[complete graphics pipeline](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-complete).

If a pipeline includes
`VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT` in
[VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md)::`flags` either explicitly
or as a default, and either the conditions requiring this state for a
[complete graphics pipeline](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-complete) are met
or this pipeline does not specify
[pre-rasterization state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) in
any way, that pipeline must specify this state directly.

### Fragment Output State

Fragment output state is defined by:

  * [VkPipelineColorBlendStateCreateInfo](VkPipelineColorBlendStateCreateInfo.md)
  * `VkRenderPass` and `subpass` parameter
  * [VkPipelineMultisampleStateCreateInfo](VkPipelineMultisampleStateCreateInfo.md)
  * The format parameters of [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)
    (`viewMask` is ignored)
  * [VkAttachmentSampleCountInfoAMD](VkAttachmentSampleCountInfoAMD.md)
  * `VkAttachmentSampleCountInfoNV`
  * [VkExternalFormatANDROID](VkExternalFormatANDROID.md)
  * [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md)
  * Inclusion/omission of the
    `VK_PIPELINE_CREATE_COLOR_ATTACHMENT_FEEDBACK_LOOP_BIT_EXT` and
    `VK_PIPELINE_CREATE_DEPTH_STENCIL_ATTACHMENT_FEEDBACK_LOOP_BIT_EXT`
    flags
  * Inclusion/omission of the
    `VK_PIPELINE_CREATE_2_ENABLE_LEGACY_DITHERING_BIT_EXT` flag
  * [VkRenderingAttachmentLocationInfo](VkRenderingAttachmentLocationInfo.md)

If
a pipeline specifies
[pre-rasterization state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization)
either directly or by including it as a pipeline library and
`rasterizerDiscardEnable` is `VK_FALSE`
or `VK_DYNAMIC_STATE_RASTERIZER_DISCARD_ENABLE` is used,
this state must be specified to create a
[complete graphics pipeline](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-complete).

If a pipeline includes
`VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_OUTPUT_INTERFACE_BIT_EXT` in
[VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md)::`flags` either explicitly
or as a default, and either the conditions requiring this state for a
[complete graphics pipeline](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-complete) are met
or this pipeline does not specify
[pre-rasterization state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) in
any way, that pipeline must specify this state directly.

### Dynamic State

Dynamic state values set via `pDynamicState` must be ignored if the
state they correspond to is not otherwise statically set by one of the state
subsets used to create the pipeline.
Additionally, setting dynamic state values must not modify whether state in
a linked library is static or dynamic; this is set and unchangeable when the
library is created.
For example, if a pipeline only included
[pre-rasterization shader
state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), then any dynamic state value corresponding to depth or stencil
testing has no effect.
Any linked library that has dynamic state enabled that same dynamic state
must also be enabled in all the other linked libraries to which that
dynamic state applies.

#### Complete Graphics Pipelines

A complete graphics pipeline always includes
[pre-rasterization shader
state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), with other subsets included depending on that state as specified in
the above sections.

#### Graphics Pipeline Library Layouts

If different subsets are linked together with pipeline layouts created with
`VK_PIPELINE_LAYOUT_CREATE_INDEPENDENT_SETS_BIT_EXT`, the final
effective pipeline layout is effectively the union of the linked pipeline
layouts.
When binding descriptor sets for this pipeline, the pipeline layout used
must be compatible with this union.
This pipeline layout can be overridden when linking with
`VK_PIPELINE_CREATE_LINK_TIME_OPTIMIZATION_BIT_EXT` by providing a
[VkPipelineLayout](VkPipelineLayout.md) that is [compatible](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-compatibility) with
this union other than
`VK_PIPELINE_LAYOUT_CREATE_INDEPENDENT_SETS_BIT_EXT`, or when linking
without `VK_PIPELINE_CREATE_LINK_TIME_OPTIMIZATION_BIT_EXT` by providing
a [VkPipelineLayout](VkPipelineLayout.md) that is fully
[compatible](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-compatibility) with this union.

If the `pNext` chain includes a [VkPipelineCreateFlags2CreateInfo](VkPipelineCreateFlags2CreateInfo.md)
structure, [VkPipelineCreateFlags2CreateInfo](VkPipelineCreateFlags2CreateInfo.md)::`flags` from that
structure is used instead of `flags` from this structure.

### Valid Usage

  * 
    {empty}
    If the `pNext` chain does not include a
    [VkPipelineCreateFlags2CreateInfo](VkPipelineCreateFlags2CreateInfo.md) structure,
    `flags` must be a valid combination of
    [VkPipelineCreateFlagBits](VkPipelineCreateFlagBits.md) values
  * 
    If `flags` contains the `VK_PIPELINE_CREATE_DERIVATIVE_BIT`
    flag, and `basePipelineIndex` is -1, `basePipelineHandle` must
    be a valid graphics `VkPipeline` handle
  * 
    If `flags` contains the `VK_PIPELINE_CREATE_DERIVATIVE_BIT`
    flag, and `basePipelineHandle` is dlink:VK_NULL_HANDLE,
    `basePipelineIndex` must be a valid index into the calling
    command's `pCreateInfos` parameter
  * 
    If `flags` contains the `VK_PIPELINE_CREATE_DERIVATIVE_BIT`
    flag, `basePipelineIndex` must be -1 or `basePipelineHandle`
    must be dlink:VK_NULL_HANDLE
  * 
    If a push constant block is declared in a shader and `layout` is not
    dlink:VK_NULL_HANDLE, a push constant range in `layout` must match
    the shader stage
  * 
    If a push constant block is declared in a shader and `layout` is not
    dlink:VK_NULL_HANDLE, the block must be contained inside the push
    constant range in `layout` that matches the stage
  * 
    If a resource variable is declared in a shader
    and `layout` is not dlink:VK_NULL_HANDLE, the corresponding
    descriptor set in `layout` must match the shader stage
  * 
    If a resource variable is declared in a shader,
    `layout` is not dlink:VK_NULL_HANDLE,
    and the descriptor type is not `VK_DESCRIPTOR_TYPE_MUTABLE_EXT`,
    the corresponding descriptor set in `layout` must match the
    descriptor type
  * 
    If a resource variable is declared in a shader
    as an array and `layout` is not dlink:VK_NULL_HANDLE, the
    corresponding descriptor binding used to create `layout` must have
    a `descriptorCount` that is greater than or equal to the length of
    the array
  * 
    If a resource variable is declared in a shader
    as an array of descriptors, then the descriptor type of that variable
    must not be `VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK`
  * 
    If the shader64BitIndexing feature is
    not enabled, `flags` must not contain
    `VK_PIPELINE_CREATE_2_64_BIT_INDEXING_BIT_EXT`
  * 
    If the `pipelineCreationCacheControl` feature is not enabled, `flags`
    must not include
    `VK_PIPELINE_CREATE_FAIL_ON_PIPELINE_COMPILE_REQUIRED_BIT` nor
    `VK_PIPELINE_CREATE_EARLY_RETURN_ON_FAILURE_BIT`
  * 
    If the `pipelineProtectedAccess` feature is not enabled, `flags`
    must not include `VK_PIPELINE_CREATE_NO_PROTECTED_ACCESS_BIT` nor
    `VK_PIPELINE_CREATE_PROTECTED_ACCESS_ONLY_BIT`
  * 
    `flags` must not include both
    `VK_PIPELINE_CREATE_NO_PROTECTED_ACCESS_BIT` and
    `VK_PIPELINE_CREATE_PROTECTED_ACCESS_ONLY_BIT`
  * 
    If `VkPipelineCreateFlags2CreateInfoKHR`::`flags` includes
    `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT`, `layout` must
    be dlink:VK_NULL_HANDLE
  * 
    If `VkPipelineCreateFlags2CreateInfoKHR`::`flags` includes
    `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT`, all shader variables
    in the shader resource interface with a
    `DescriptorSet` and `Binding` decoration must have a mapping
    declared in
    [VkShaderDescriptorSetAndBindingMappingInfoEXT](VkShaderDescriptorSetAndBindingMappingInfoEXT.md)::`pMappings`
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) the `stage` member of one element
    of `pStages` must be `VK_SHADER_STAGE_VERTEX_BIT`
    or `VK_SHADER_STAGE_MESH_BIT_EXT`
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) the geometric shader stages provided in
    `pStages` must be either from the mesh shading pipeline
    (`stage` is `VK_SHADER_STAGE_TASK_BIT_EXT` or
    `VK_SHADER_STAGE_MESH_BIT_EXT`) or from the primitive shading
    pipeline (`stage` is `VK_SHADER_STAGE_VERTEX_BIT`,
    `VK_SHADER_STAGE_TESSELLATION_CONTROL_BIT`,
    `VK_SHADER_STAGE_TESSELLATION_EVALUATION_BIT`, or
    `VK_SHADER_STAGE_GEOMETRY_BIT`)
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) and `pStages` contains both
    `VK_SHADER_STAGE_TASK_BIT_EXT` and
    `VK_SHADER_STAGE_MESH_BIT_EXT`, then the mesh shader's entry point
    must not declare a variable with a `DrawIndex` `BuiltIn`
    decoration
  * 
    The shader stages for `VK_SHADER_STAGE_TASK_BIT_EXT` or
    `VK_SHADER_STAGE_MESH_BIT_EXT` must use either the `TaskNV` and
    `MeshNV` {ExecutionModel} or the `TaskEXT` and `MeshEXT`
    {ExecutionModel}, but must not use both
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) and `pStages` includes a
    tessellation control shader stage, it must include a tessellation
    evaluation shader stage
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) and `pStages` includes a
    tessellation evaluation shader stage, it must include a tessellation
    control shader stage
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) and `pStages` includes a
    tessellation control shader stage,
    and the ``VK_EXT_extended_dynamic_state3`` extension is not enabled
    or the `VK_DYNAMIC_STATE_PATCH_CONTROL_POINTS_EXT` dynamic state is
    not set,
    `pTessellationState` must be a valid pointer to a valid
    `VkPipelineTessellationStateCreateInfo` structure
  * 
    If `pTessellationState` is not `NULL` it must be a pointer to a
    valid `VkPipelineTessellationStateCreateInfo` structure
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) and `pStages` includes tessellation
    shader stages, the shader code of at least one stage must contain an
    `OpExecutionMode` instruction specifying the type of subdivision in
    the pipeline
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) and `pStages` includes tessellation
    shader stages, and the shader code of both stages contain an
    `OpExecutionMode` instruction specifying the type of subdivision in
    the pipeline, they must both specify the same subdivision mode
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) and `pStages` includes tessellation
    shader stages, the shader code of at least one stage must contain an
    `OpExecutionMode` instruction specifying the output patch size in the
    pipeline
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) and `pStages` includes tessellation
    shader stages, and the shader code of both contain an
    `OpExecutionMode` instruction specifying the output patch size in the
    pipeline, they must both specify the same patch size
  * 
    If the pipeline is being created with
    [pre-rasterization shader
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) and [vertex input
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-vertex-input) and `pStages` includes tessellation shader stages,
    and either `VK_DYNAMIC_STATE_PRIMITIVE_TOPOLOGY` dynamic state is
    not enabled or
    [`dynamicPrimitiveTopologyUnrestricted`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-dynamicPrimitiveTopologyUnrestricted)
    is `VK_FALSE`,
    the `topology` member of `pInputAssemblyState` must be
    `VK_PRIMITIVE_TOPOLOGY_PATCH_LIST`
  * 
    If the pipeline is being created with
    [pre-rasterization shader
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) and [vertex input
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-vertex-input) and the `topology` member of `pInputAssemblyState` is
    `VK_PRIMITIVE_TOPOLOGY_PATCH_LIST`,
    and either `VK_DYNAMIC_STATE_PRIMITIVE_TOPOLOGY` dynamic state is
    not enabled or
    [`dynamicPrimitiveTopologyUnrestricted`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-dynamicPrimitiveTopologyUnrestricted)
    is `VK_FALSE`,
    then `pStages` must include tessellation shader stages
  * 
    If the pipeline is being created with a `TessellationEvaluation`
    {ExecutionModel}, no `Geometry` {ExecutionModel}, uses the
    `PointMode` {ExecutionMode}, and the
    [`shaderTessellationAndGeometryPointSize`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderTessellationAndGeometryPointSize) feature is enabled, a
    `PointSize` decorated variable must be written to
    if the [`maintenance5`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance5) feature is not
    enabled
  * 
    If the pipeline is being created with a `Vertex` {ExecutionModel} and
    no `TessellationEvaluation` or `Geometry` {ExecutionModel}, and
    the `topology` member of `pInputAssemblyState` is
    `VK_PRIMITIVE_TOPOLOGY_POINT_LIST`,
    and either `VK_DYNAMIC_STATE_PRIMITIVE_TOPOLOGY` dynamic state is
    not enabled or
    [`dynamicPrimitiveTopologyUnrestricted`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-dynamicPrimitiveTopologyUnrestricted)
    is `VK_FALSE`,
    a `PointSize` decorated variable must be written to
    if the [`maintenance5`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance5) feature is not
    enabled
  * 
    If the pipeline is being created with a `TessellationEvaluation`
    {ExecutionModel}, no `Geometry` {ExecutionModel}, uses the
    `PointMode` {ExecutionMode}, and the
    [`shaderTessellationAndGeometryPointSize`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderTessellationAndGeometryPointSize) feature is not enabled, a
    `PointSize` decorated variable must not be written to
  * 
    If the pipeline is being created with a `Geometry` {ExecutionModel},
    uses the `OutputPoints` {ExecutionMode}, and the
    [`shaderTessellationAndGeometryPointSize`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderTessellationAndGeometryPointSize) feature is enabled, a
    `PointSize` decorated variable must be written to for every vertex
    emitted
    if the [`maintenance5`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance5) feature is not
    enabled
  * 
    If the pipeline is being created with a `Geometry` {ExecutionModel},
    uses the `OutputPoints` {ExecutionMode}, and the
    [`shaderTessellationAndGeometryPointSize`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderTessellationAndGeometryPointSize) feature is not enabled, a
    `PointSize` decorated variable must not be written to
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) and `pStages` includes a geometry
    shader stage, and does not include any tessellation shader stages, its
    shader code must contain an `OpExecutionMode` instruction specifying
    an input primitive type that is [compatible](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#shaders-geometry-execution) with the primitive topology specified in
    `pInputAssembly`
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) and `pStages` includes a geometry
    shader stage, and also includes tessellation shader stages, its shader
    code must contain an `OpExecutionMode` instruction specifying an
    input primitive type that is [compatible](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#shaders-geometry-execution)
    with the primitive topology that is output by the tessellation stages
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) and
    [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader),
    it includes both a fragment shader and a geometry shader, and the
    fragment shader code reads from an input variable that is decorated with
    `PrimitiveId`, then the geometry shader code must write to a
    matching output variable, decorated with `PrimitiveId`, in all
    execution paths
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), it includes a mesh shader and the
    fragment shader code reads from an input variable that is decorated with
    `PrimitiveId`, then the mesh shader code must write to a matching
    output variable, decorated with `PrimitiveId`, in all execution paths
  * 
    If `renderPass` is not dlink:VK_NULL_HANDLE and the pipeline is
    being created with [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader) the fragment shader must not read from any
    input attachment that is defined as `VK_ATTACHMENT_UNUSED` in
    `subpass`
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) and multiple pre-rasterization shader
    stages are included in `pStages`, the shader code for the entry
    points identified by those `pStages` and the rest of the state
    identified by this structure must adhere to the pipeline linking rules
    described in the [Shader Interfaces](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#interfaces) chapter
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) and
    [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader),
    the fragment shader and last
    [pre-rasterization shader
    stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) and any relevant state must adhere to the pipeline linking
    rules described in the [Shader Interfaces](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#interfaces) chapter
  * 
    If `renderPass` is not dlink:VK_NULL_HANDLE, and the pipeline is
    being created with [fragment output interface state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), then for each color attachment in the
    subpass, if the [potential format features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#potential-format-features)
    of the format of the corresponding attachment description do not contain
    `VK_FORMAT_FEATURE_COLOR_ATTACHMENT_BLEND_BIT`, then the
    `blendEnable` member of the corresponding element of the
    `pAttachments` member of `pColorBlendState` must be
    `VK_FALSE`
  * 
    If `renderPass` is not dlink:VK_NULL_HANDLE, the pipeline is being
    created with [fragment
    output interface state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), the `pColorBlendState` pointer is not
    `NULL`, the `attachmentCount` member of `pColorBlendState` is
    not ignored, and the subpass uses color attachments, the
    `attachmentCount` member of `pColorBlendState` must be equal to
    the `colorAttachmentCount` used to create `subpass`
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), and `pViewportState`->pViewports
    is not dynamic, then `pViewportState`->pViewports must be a valid
    pointer to an array of `pViewportState`->viewportCount valid
    [VkViewport](VkViewport.md) structures
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), and `pViewportState`->pScissors is
    not dynamic, then `pViewportState`->pScissors must be a valid
    pointer to an array of `pViewportState`->scissorCount `VkRect2D`
    structures
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), and the [`wideLines`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-wideLines) feature is not enabled, and no element of the
    `pDynamicStates` member of `pDynamicState` is
    `VK_DYNAMIC_STATE_LINE_WIDTH`, the `lineWidth` member of
    `pRasterizationState` must be `1.0`
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), and
    the `VK_DYNAMIC_STATE_RASTERIZER_DISCARD_ENABLE` dynamic state is
    enabled or
    the `rasterizerDiscardEnable` member of `pRasterizationState` is
    `VK_FALSE`,
    and [related dynamic state is not set](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-pViewportState-null),
    `pViewportState` must be a valid pointer to a valid
    [VkPipelineViewportStateCreateInfo](VkPipelineViewportStateCreateInfo.md) structure
  * 
    If `pViewportState` is not `NULL` it must be a valid pointer to a
    valid [VkPipelineViewportStateCreateInfo](VkPipelineViewportStateCreateInfo.md) structure
  * 
    If the pipeline requires [fragment output interface state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output),
    and the ``VK_EXT_extended_dynamic_state3`` extension is not enabled
    or any of the `VK_DYNAMIC_STATE_RASTERIZATION_SAMPLES_EXT`,
    `VK_DYNAMIC_STATE_SAMPLE_MASK_EXT`, or
    `VK_DYNAMIC_STATE_ALPHA_TO_COVERAGE_ENABLE_EXT` dynamic states is
    not set, or the [alphaToOne](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-alphaToOne) feature is enabled
    and `VK_DYNAMIC_STATE_ALPHA_TO_ONE_ENABLE_EXT` is not set,
    `pMultisampleState` must be a valid pointer to a valid
    [VkPipelineMultisampleStateCreateInfo](VkPipelineMultisampleStateCreateInfo.md) structure
  * 
    If `pMultisampleState` is not `NULL` it must be a valid pointer to
    a valid [VkPipelineMultisampleStateCreateInfo](VkPipelineMultisampleStateCreateInfo.md) structure
  * 
    If the pipeline is being created with
    [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader),
    the
    [VkPipelineMultisampleStateCreateInfo](VkPipelineMultisampleStateCreateInfo.md)::`alphaToCoverageEnable`
    is not ignored and is `VK_TRUE`, then the
    [Fragment Output Interface](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#interfaces-fragmentoutput) must contain a
    variable for the alpha `Component` word in `Location` 0 at
    `Index` 0
  * 
    If `renderPass` is not dlink:VK_NULL_HANDLE, the pipeline is being
    created with [fragment
    shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader), and `subpass` uses a depth/stencil attachment,
    and [related dynamic state is not
    set](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-pDepthStencilState-null),
    `pDepthStencilState` must be a valid pointer to a valid
    [VkPipelineDepthStencilStateCreateInfo](VkPipelineDepthStencilStateCreateInfo.md) structure
  * 
    If `pDepthStencilState` is not `NULL` it must be a valid pointer to
    a valid [VkPipelineDepthStencilStateCreateInfo](VkPipelineDepthStencilStateCreateInfo.md) structure
  * 
    If `renderPass` is not dlink:VK_NULL_HANDLE, the pipeline is being
    created with [fragment
    output interface state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), and `subpass` uses color attachments,
    and [related dynamic state is not
    set](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-pColorBlendState-null),
    `pColorBlendState` must be a valid pointer to a valid
    [VkPipelineColorBlendStateCreateInfo](VkPipelineColorBlendStateCreateInfo.md) structure
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), the [`depthBiasClamp`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-depthBiasClamp) feature is not enabled, no element of the
    `pDynamicStates` member of `pDynamicState` is
    `VK_DYNAMIC_STATE_DEPTH_BIAS`, and the `depthBiasEnable` member
    of `pRasterizationState` is `VK_TRUE`, the `depthBiasClamp`
    member of `pRasterizationState` must be `0.0`
  * 
    If the pipeline requires [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader),
    the ``VK_EXT_depth_range_unrestricted`` extension is not enabled
    and no element of the `pDynamicStates` member of `pDynamicState`
    is `VK_DYNAMIC_STATE_DEPTH_BOUNDS`, and the
    `depthBoundsTestEnable` member of `pDepthStencilState` is
    `VK_TRUE`, the `minDepthBounds` and `maxDepthBounds` members
    of `pDepthStencilState` must be between `0.0` and `1.0`, inclusive
  * 
    If the pipeline requires [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader), no element of the `pDynamicStates` member
    of `pDynamicState` is `VK_DYNAMIC_STATE_DEPTH_BOUNDS`, and
    `pDynamicStates` includes
    `VK_DYNAMIC_STATE_DEPTH_BOUNDS_TEST_ENABLE` or
    the `depthBoundsTestEnable` member of `pDepthStencilState` is
    `VK_TRUE`, `minDepthBounds` must be less than or equal to
    `maxDepthBounds`
  * 
    If the pipeline requires [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader) or [fragment output interface state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), and `rasterizationSamples` and
    `sampleLocationsInfo` are not dynamic, and
    [VkPipelineSampleLocationsStateCreateInfoEXT](VkPipelineSampleLocationsStateCreateInfoEXT.md)::`sampleLocationsEnable`
    included in the `pNext` chain of `pMultisampleState` is
    `VK_TRUE`, `sampleLocationsInfo`.sampleLocationGridSize.width
    must evenly divide
    `VkMultisamplePropertiesEXT`::`maxSampleLocationGridSize`.width
    as returned by `vkGetPhysicalDeviceMultisamplePropertiesEXT` with a
    `samples` parameter equaling `rasterizationSamples`
  * 
    If the pipeline requires [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader) or [fragment output interface state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), and `rasterizationSamples` and
    `sampleLocationsInfo` are not dynamic, and
    [VkPipelineSampleLocationsStateCreateInfoEXT](VkPipelineSampleLocationsStateCreateInfoEXT.md)::`sampleLocationsEnable`
    included in the `pNext` chain of `pMultisampleState` is
    `VK_TRUE` or `VK_DYNAMIC_STATE_SAMPLE_LOCATIONS_ENABLE_EXT` is
    used, `sampleLocationsInfo`.sampleLocationGridSize.height must
    evenly divide
    `VkMultisamplePropertiesEXT`::`maxSampleLocationGridSize`.height
    as returned by `vkGetPhysicalDeviceMultisamplePropertiesEXT` with a
    `samples` parameter equaling `rasterizationSamples`
  * 
    If the pipeline requires [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader) or [fragment output interface state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), and `rasterizationSamples` and
    `sampleLocationsInfo` are not dynamic, and
    [VkPipelineSampleLocationsStateCreateInfoEXT](VkPipelineSampleLocationsStateCreateInfoEXT.md)::`sampleLocationsEnable`
    included in the `pNext` chain of `pMultisampleState` is
    `VK_TRUE` or `VK_DYNAMIC_STATE_SAMPLE_LOCATIONS_ENABLE_EXT` is
    used, `sampleLocationsInfo`.sampleLocationsPerPixel must equal
    `rasterizationSamples`
  * 
    If the pipeline requires [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader), and the `sampleLocationsEnable` member of a
    [VkPipelineSampleLocationsStateCreateInfoEXT](VkPipelineSampleLocationsStateCreateInfoEXT.md) structure included in
    the `pNext` chain of `pMultisampleState` is `VK_TRUE`, the
    fragment shader code must not statically use the extended instruction
    `InterpolateAtSample`
  * 
    If the pipeline requires [fragment output interface state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output),
    the [`multisampledRenderToSingleSampled`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-multisampledRenderToSingleSampled) feature is not enabled,
    the ``VK_AMD_mixed_attachment_samples`` extension is not enabled,
    the ``VK_NV_framebuffer_mixed_samples`` extension is not enabled,
    `rasterizationSamples` is not dynamic, and `subpass` uses color
    and/or depth/stencil attachments, then the `rasterizationSamples`
    member of `pMultisampleState` must be the same as the sample count
    for those subpass attachments
  * 
    If the pipeline requires [fragment output interface state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), and the
    ``VK_AMD_mixed_attachment_samples`` extension is enabled,
    `rasterizationSamples` is not dynamic, and if `subpass` uses
    color and/or depth/stencil attachments, then the
    `rasterizationSamples` member of `pMultisampleState` must equal
    the maximum of the sample counts of those subpass attachments
  * 
    If `renderPass` is not dlink:VK_NULL_HANDLE, the
    [`multisampledRenderToSingleSampled`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-multisampledRenderToSingleSampled) feature is not enabled,
    `rasterizationSamples` is not dynamic, and `subpass` has a
    [VkMultisampledRenderToSingleSampledInfoEXT](VkMultisampledRenderToSingleSampledInfoEXT.md) structure included in
    the [VkSubpassDescription2](VkSubpassDescription2.md)::`pNext` chain with
    `multisampledRenderToSingleSampledEnable` equal to `VK_TRUE`,
    then the `rasterizationSamples` member of `pMultisampleState`
    must be equal to
    [VkMultisampledRenderToSingleSampledInfoEXT](VkMultisampledRenderToSingleSampledInfoEXT.md)::`rasterizationSamples`
  * 
    If the pipeline requires [fragment output interface state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), the
    ``VK_NV_framebuffer_mixed_samples`` extension is enabled,
    `rasterizationSamples` is not dynamic, and if `subpass` has a
    depth/stencil attachment and depth test, stencil test, or depth bounds
    test are enabled, then the `rasterizationSamples` member of
    `pMultisampleState` must be the same as the sample count of the
    depth/stencil attachment
  * 
    If the pipeline requires [fragment output interface state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), the
    ``VK_NV_framebuffer_mixed_samples`` extension is enabled,
    `rasterizationSamples` is not dynamic, and if `subpass` has any
    color attachments, then the `rasterizationSamples` member of
    `pMultisampleState` must be greater than or equal to the sample
    count for those subpass attachments
  * 
    If the pipeline requires [fragment output interface state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), the [`coverageReductionMode`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-coverageReductionMode) feature is enabled, and
    `rasterizationSamples` is not dynamic, the coverage reduction mode
    specified by
    [VkPipelineCoverageReductionStateCreateInfoNV](VkPipelineCoverageReductionStateCreateInfoNV.md)::`coverageReductionMode`,
    the `rasterizationSamples` member of `pMultisampleState` and the
    sample counts for the color and depth/stencil attachments (if the
    subpass has them) must be a valid combination returned by
    [vkGetPhysicalDeviceSupportedFramebufferMixedSamplesCombinationsNV](vkGetPhysicalDeviceSupportedFramebufferMixedSamplesCombinationsNV.md)
  * 
    If the pipeline requires [fragment output interface state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), `rasterizationSamples` is not
    dynamic, and `subpass` does not use any color and/or depth/stencil
    attachments, then the `rasterizationSamples` member of
    `pMultisampleState` must follow the rules for a
    [zero-attachment subpass](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-noattachments)
  * 
    If `renderPass` is not dlink:VK_NULL_HANDLE, `subpass` must be
    a valid subpass within `renderPass`
  * 
    If `renderPass` is not dlink:VK_NULL_HANDLE, the pipeline is being
    created with [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), `subpass` viewMask is not `0`, and
    `multiviewTessellationShader` is not enabled, then `pStages`
    must not include tessellation shaders
  * 
    If `renderPass` is not dlink:VK_NULL_HANDLE, the pipeline is being
    created with [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), `subpass` viewMask is not `0`, and
    `multiviewGeometryShader` is not enabled, then `pStages` must
    not include a geometry shader
  * 
    If `renderPass` is not dlink:VK_NULL_HANDLE and the pipeline is
    being created with [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), and `subpass` viewMask is not `0`,
    then all of the shaders in the pipeline must not include variables
    decorated with the `Layer` built-in decoration in their interfaces
  * 
    If `renderPass` is not dlink:VK_NULL_HANDLE, the pipeline is being
    created with [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), `subpass` viewMask is not `0`, and
    `multiviewMeshShader` is not enabled, then `pStages` must not
    include a mesh shader
  * 
    If `renderPass` is not dlink:VK_NULL_HANDLE, the pipeline is being
    created with [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), `pStages` includes a mesh shader,
    and `subpass` viewMask is not `0`, then the index of the most
    significant bit in `viewMask` must be less than
    [`maxMeshMultiviewViewCount`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxMeshMultiviewViewCount)
  * 
    `flags` must not contain the
    `VK_PIPELINE_CREATE_DISPATCH_BASE_BIT` flag
  * 
    If the pipeline requires [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader) and an input attachment was referenced by an
    `aspectMask` at `renderPass` creation time, the fragment shader
    must only read from the aspects that were specified for that input
    attachment
  * 
    The number of resources in `layout` accessible to each shader stage
    that is used by the pipeline must be less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxPerStageResources`
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), and no element of the
    `pDynamicStates` member of `pDynamicState` is
    `VK_DYNAMIC_STATE_VIEWPORT_W_SCALING_NV`, and the
    `viewportWScalingEnable` member of a
    [VkPipelineViewportWScalingStateCreateInfoNV](VkPipelineViewportWScalingStateCreateInfoNV.md) structure, included in
    the `pNext` chain of `pViewportState`, is `VK_TRUE`, the
    `pViewportWScalings` member of the
    [VkPipelineViewportWScalingStateCreateInfoNV](VkPipelineViewportWScalingStateCreateInfoNV.md) must be a pointer to
    an array of
    [VkPipelineViewportWScalingStateCreateInfoNV](VkPipelineViewportWScalingStateCreateInfoNV.md)::`viewportCount`
    valid `VkViewportWScalingNV` structures
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), and no element of the
    `pDynamicStates` member of `pDynamicState` is
    `VK_DYNAMIC_STATE_EXCLUSIVE_SCISSOR_NV`, and if
    `pViewportState`->pNext chain includes a
    [VkPipelineViewportExclusiveScissorStateCreateInfoNV](VkPipelineViewportExclusiveScissorStateCreateInfoNV.md) structure, and
    if its `exclusiveScissorCount` member is not `0`, then its
    `pExclusiveScissors` member must be a valid pointer to an array of
    `exclusiveScissorCount` `VkRect2D` structures
  * 
    If `VK_DYNAMIC_STATE_EXCLUSIVE_SCISSOR_ENABLE_NV` is included in the
    `pDynamicStates` array then the implementation must support at
    least `specVersion` `2` of the ``VK_NV_scissor_exclusive``
    extension
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), and no element of the
    `pDynamicStates` member of `pDynamicState` is
    `VK_DYNAMIC_STATE_VIEWPORT_SHADING_RATE_PALETTE_NV`, and if
    `pViewportState`->pNext chain includes a
    [VkPipelineViewportShadingRateImageStateCreateInfoNV](VkPipelineViewportShadingRateImageStateCreateInfoNV.md) structure,
    then its `pShadingRatePalettes` member must be a valid pointer to
    an array of `viewportCount` valid `VkShadingRatePaletteNV`
    structures
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), and no element of the
    `pDynamicStates` member of `pDynamicState` is
    `VK_DYNAMIC_STATE_DISCARD_RECTANGLE_EXT`, and if `pNext` chain
    includes a [VkPipelineDiscardRectangleStateCreateInfoEXT](VkPipelineDiscardRectangleStateCreateInfoEXT.md) structure,
    and if its `discardRectangleCount` member is not `0`, then its
    `pDiscardRectangles` member must be a valid pointer to an array of
    `discardRectangleCount` `VkRect2D` structures
  * 
    If `VK_DYNAMIC_STATE_DISCARD_RECTANGLE_ENABLE_EXT` is included in
    the `pDynamicStates` array then the implementation must support at
    least `specVersion` `2` of the ``VK_EXT_discard_rectangles``
    extension
  * 
    If `VK_DYNAMIC_STATE_DISCARD_RECTANGLE_MODE_EXT` is included in the
    `pDynamicStates` array then the implementation must support at
    least `specVersion` `2` of the ``VK_EXT_discard_rectangles``
    extension
  * 
    If the pipeline requires [vertex input state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-vertex-input), and `pVertexInputState` is not dynamic, then
    `pVertexInputState` must be a valid pointer to a valid
    [VkPipelineVertexInputStateCreateInfo](VkPipelineVertexInputStateCreateInfo.md) structure
  * 
    If
    the [`vertexAttributeRobustness`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-vertexAttributeRobustness) feature is not enabled, and
    the [`maintenance9`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance9) feature is not
    enabled, and
    the pipeline is being created with
    [vertex input state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-vertex-input) and
    `pVertexInputState` is not dynamic, then all variables with the
    `Input` storage class decorated with `Location` in the `Vertex`
    {ExecutionModel} `OpEntryPoint` must contain a location in
    [VkVertexInputAttributeDescription](VkVertexInputAttributeDescription.md)::`location`
  * 
    If the pipeline requires [vertex input state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-vertex-input) and `pVertexInputState` is not dynamic, then
    the numeric type associated with all `Input` variables of the
    corresponding `Location` in the `Vertex` {ExecutionModel}
    `OpEntryPoint` must be the same as
    [VkVertexInputAttributeDescription](VkVertexInputAttributeDescription.md)::`format`
  * 
    If the pipeline is being created with
    [vertex input state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-vertex-input) and
    `pVertexInputState` is not dynamic, and
    [VkVertexInputAttributeDescription](VkVertexInputAttributeDescription.md)::`format` has a 64-bit
    component, then the scalar width associated with all `Input`
    variables of the corresponding `Location` in the `Vertex`
    {ExecutionModel} `OpEntryPoint` must be 64-bit
  * 
    If the pipeline is being created with
    [vertex input state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-vertex-input) and
    `pVertexInputState` is not dynamic, and the scalar width associated
    with a `Location` decorated `Input` variable in the `Vertex`
    {ExecutionModel} `OpEntryPoint` is 64-bit, then the corresponding
    [VkVertexInputAttributeDescription](VkVertexInputAttributeDescription.md)::`format` must have a
    64-bit component
  * 
    If the pipeline is being created with
    [vertex input state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-vertex-input) and
    `pVertexInputState` is not dynamic, and
    [VkVertexInputAttributeDescription](VkVertexInputAttributeDescription.md)::`format` has a 64-bit
    component, then all `Input` variables at the corresponding
    `Location` in the `Vertex` {ExecutionModel} `OpEntryPoint`
    must not use components that are not present in the format
  * 
    If the pipeline requires [vertex input state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-vertex-input),
    and [related dynamic state is not
    set](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-pInputAssemblyState-null),
    `pInputAssemblyState` must be a valid pointer to a valid
    [VkPipelineInputAssemblyStateCreateInfo](VkPipelineInputAssemblyStateCreateInfo.md) structure
  * 
    If `pInputAssemblyState` is not `NULL` it must be a valid pointer
    to a valid [VkPipelineInputAssemblyStateCreateInfo](VkPipelineInputAssemblyStateCreateInfo.md) structure
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), the `Xfb` execution mode can be
    specified by no more than one shader stage in `pStages`
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), and any shader stage in `pStages`
    specifies `Xfb` execution mode it must be the last
    [pre-rasterization shader
    stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization)
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), and a
    [VkPipelineRasterizationStateStreamCreateInfoEXT](VkPipelineRasterizationStateStreamCreateInfoEXT.md)::`rasterizationStream`
    value other than zero is specified, all variables in the output
    interface of the entry point being compiled decorated with
    `Position`, `PointSize`, `ClipDistance`, or `CullDistance`
    must be decorated with identical `Stream` values that match the
    `rasterizationStream`
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), and
    [VkPipelineRasterizationStateStreamCreateInfoEXT](VkPipelineRasterizationStateStreamCreateInfoEXT.md)::`rasterizationStream`
    is zero, or not specified, all variables in the output interface of the
    entry point being compiled decorated with `Position`, `PointSize`,
    `ClipDistance`, or `CullDistance` must be decorated with a
    `Stream` value of zero, or must not specify the `Stream`
    decoration
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), and the last
    [pre-rasterization shader
    stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) is a geometry shader, and that geometry shader uses the
    `GeometryStreams` capability, then
    `VkPhysicalDeviceTransformFeedbackFeaturesEXT`::`geometryStreams`
    feature must be enabled
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), and there are any mesh shader stages
    in the pipeline there must not be any shader stage in the pipeline with
    a `Xfb` execution mode
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) and at least one of
    [fragment output interface
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output) or [fragment shader
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader), and `pMultisampleState` is not `NULL`, the
    `lineRasterizationMode` member of a
    [VkPipelineRasterizationLineStateCreateInfo](VkPipelineRasterizationLineStateCreateInfo.md) structure included in
    the `pNext` chain of `pRasterizationState` is
    `VK_LINE_RASTERIZATION_MODE_BRESENHAM` or
    `VK_LINE_RASTERIZATION_MODE_RECTANGULAR_SMOOTH`, then the
    `alphaToCoverageEnable`, `alphaToOneEnable`, and
    `sampleShadingEnable` members of `pMultisampleState` must all
    be `VK_FALSE`
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), the `stippledLineEnable` member of
    [VkPipelineRasterizationLineStateCreateInfo](VkPipelineRasterizationLineStateCreateInfo.md) is `VK_TRUE`, and
    no element of the `pDynamicStates` member of `pDynamicState` is
    `VK_DYNAMIC_STATE_LINE_STIPPLE`, then the `lineStippleFactor`
    member of [VkPipelineRasterizationLineStateCreateInfo](VkPipelineRasterizationLineStateCreateInfo.md) must be in
    the range $[1,256]$
  * 
    If the [`shaderMeshEnqueue`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderMeshEnqueue) feature is
    not enabled, shaders specified by `pStages` must not declare the
    `ShaderEnqueueAMDX` capability
  * 
    If `flags` does not include
    `VK_PIPELINE_CREATE_LIBRARY_BIT_KHR`, shaders specified by
    `pStages` must not declare the `ShaderEnqueueAMDX` capability
  * 
    If any shader stages in `pStages` declare the `ShaderEnqueueAMDX`
    capability, `VK_PIPELINE_CREATE_2_EXECUTION_GRAPH_BIT_AMDX` and
    `VK_PIPELINE_CREATE_2_LIBRARY_BIT_KHR` must be included in
    `flags`
  * 
    If `VK_PIPELINE_CREATE_2_EXECUTION_GRAPH_BIT_AMDX` is included in
    `flags`, and the pipeline requires
    [pre-rasterization shader
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), there must not be a task or vertex shader specified in
    `pStages`
  * 
    If `VK_PIPELINE_CREATE_2_EXECUTION_GRAPH_BIT_AMDX` is included in
    `flags`, all elements of
    `VkPipelineLibraryCreateInfoKHR`::`pLibraries` must have been
    created with `VK_PIPELINE_CREATE_2_EXECUTION_GRAPH_BIT_AMDX`
  * 
    `flags` must not include
    `VK_PIPELINE_CREATE_RAY_TRACING_NO_NULL_ANY_HIT_SHADERS_BIT_KHR`
  * 
    `flags` must not include
    `VK_PIPELINE_CREATE_RAY_TRACING_NO_NULL_CLOSEST_HIT_SHADERS_BIT_KHR`
  * 
    `flags` must not include
    `VK_PIPELINE_CREATE_RAY_TRACING_NO_NULL_MISS_SHADERS_BIT_KHR`
  * 
    `flags` must not include
    `VK_PIPELINE_CREATE_RAY_TRACING_NO_NULL_INTERSECTION_SHADERS_BIT_KHR`
  * 
    `flags` must not include
    `VK_PIPELINE_CREATE_RAY_TRACING_SKIP_TRIANGLES_BIT_KHR`
  * 
    `flags` must not include
    `VK_PIPELINE_CREATE_RAY_TRACING_SKIP_AABBS_BIT_KHR`
  * 
    `flags` must not include
    `VK_PIPELINE_CREATE_RAY_TRACING_SHADER_GROUP_HANDLE_CAPTURE_REPLAY_BIT_KHR`
  * 
    `flags` must not include
    `VK_PIPELINE_CREATE_RAY_TRACING_ALLOW_MOTION_BIT_NV`
  * 
    If
    the [`extendedDynamicState`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-extendedDynamicState)
    feature is not enabled,
and
    the minimum value of [VkApplicationInfo](VkApplicationInfo.md)::`apiVersion` used to
    create the `VkInstance` and `apiVersion` supported by the
    physical device is less than Version 1.3
    there must be no element of the `pDynamicStates` member of
    `pDynamicState` set to `VK_DYNAMIC_STATE_CULL_MODE`,
    `VK_DYNAMIC_STATE_FRONT_FACE`,
    `VK_DYNAMIC_STATE_PRIMITIVE_TOPOLOGY`,
    `VK_DYNAMIC_STATE_VIEWPORT_WITH_COUNT`,
    `VK_DYNAMIC_STATE_SCISSOR_WITH_COUNT`,
    `VK_DYNAMIC_STATE_VERTEX_INPUT_BINDING_STRIDE`,
    `VK_DYNAMIC_STATE_DEPTH_TEST_ENABLE`,
    `VK_DYNAMIC_STATE_DEPTH_WRITE_ENABLE`,
    `VK_DYNAMIC_STATE_DEPTH_COMPARE_OP`,
    `VK_DYNAMIC_STATE_DEPTH_BOUNDS_TEST_ENABLE`,
    `VK_DYNAMIC_STATE_STENCIL_TEST_ENABLE`, or
    `VK_DYNAMIC_STATE_STENCIL_OP`
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), and
    `VK_DYNAMIC_STATE_VIEWPORT_WITH_COUNT` is included in the
    `pDynamicStates` array then `viewportCount` must be zero
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), and
    `VK_DYNAMIC_STATE_SCISSOR_WITH_COUNT` is included in the
    `pDynamicStates` array then `scissorCount` must be zero
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), and
    `VK_DYNAMIC_STATE_VIEWPORT_WITH_COUNT` is included in the
    `pDynamicStates` array then `VK_DYNAMIC_STATE_VIEWPORT` must
    not be present
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), and
    `VK_DYNAMIC_STATE_SCISSOR_WITH_COUNT` is included in the
    `pDynamicStates` array then `VK_DYNAMIC_STATE_SCISSOR` must not
    be present
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), and includes a mesh shader, there
    must be no element of the `pDynamicStates` member of
    `pDynamicState` set to `VK_DYNAMIC_STATE_PRIMITIVE_TOPOLOGY`, or
    `VK_DYNAMIC_STATE_VERTEX_INPUT_BINDING_STRIDE`
  * 
    If
    the [`extendedDynamicState2`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-extendedDynamicState2)
    feature is not enabled,
and
    the minimum value of [VkApplicationInfo](VkApplicationInfo.md)::`apiVersion` used to
    create the `VkInstance` and `apiVersion` supported by the
    physical device is less than Version 1.3
    there must be no element of the `pDynamicStates` member of
    `pDynamicState` set to `VK_DYNAMIC_STATE_DEPTH_BIAS_ENABLE`,
    `VK_DYNAMIC_STATE_PRIMITIVE_RESTART_ENABLE`, or
    `VK_DYNAMIC_STATE_RASTERIZER_DISCARD_ENABLE`
  * 
    If the [`extendedDynamicState2LogicOp`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-extendedDynamicState2LogicOp) feature is not enabled, there must
    be no element of the `pDynamicStates` member of `pDynamicState`
    set to `VK_DYNAMIC_STATE_LOGIC_OP_EXT`
  * 
    If the [`extendedDynamicState2PatchControlPoints`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-extendedDynamicState2PatchControlPoints) feature is not enabled,
    there must be no element of the `pDynamicStates` member of
    `pDynamicState` set to
    `VK_DYNAMIC_STATE_PATCH_CONTROL_POINTS_EXT`
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), and includes a mesh shader, there
    must be no element of the `pDynamicStates` member of
    `pDynamicState` set to
    `VK_DYNAMIC_STATE_PRIMITIVE_RESTART_ENABLE`, or
    `VK_DYNAMIC_STATE_PATCH_CONTROL_POINTS_EXT`
  * 
    If `flags` includes
    `VK_PIPELINE_CREATE_INDIRECT_BINDABLE_BIT_NV`, then the
    [`VkPhysicalDeviceDeviceGeneratedCommandsFeaturesNV`::`deviceGeneratedCommands`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-deviceGeneratedCommandsNV)
    feature must be enabled
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) and `flags` includes
    `VK_PIPELINE_CREATE_INDIRECT_BINDABLE_BIT_NV`, then all stages must
    not specify `Xfb` execution mode
  * 
    If the pipeline is not created with a
    [complete set of state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-complete),
    or `VkPipelineLibraryCreateInfoKHR`::`libraryCount` is not `0`,
    [VkGraphicsPipelineShaderGroupsCreateInfoNV](VkGraphicsPipelineShaderGroupsCreateInfoNV.md)::`groupCount` and
    [VkGraphicsPipelineShaderGroupsCreateInfoNV](VkGraphicsPipelineShaderGroupsCreateInfoNV.md)::`pipelineCount`
    must be `0`
  * 
    If the pipeline is created with a [complete set of state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-complete),
    and `VkPipelineLibraryCreateInfoKHR`::`libraryCount` is `0`,
    and the `pNext` chain includes an instance of
    [VkGraphicsPipelineShaderGroupsCreateInfoNV](VkGraphicsPipelineShaderGroupsCreateInfoNV.md),
    [VkGraphicsPipelineShaderGroupsCreateInfoNV](VkGraphicsPipelineShaderGroupsCreateInfoNV.md)::`groupCount` must
    be greater than `0`
  * 
    If `flags` includes
    `VK_PIPELINE_CREATE_2_INDIRECT_BINDABLE_BIT_EXT`, then the
    [[VkPhysicalDeviceDeviceGeneratedCommandsFeaturesEXT](VkPhysicalDeviceDeviceGeneratedCommandsFeaturesEXT.md)::`deviceGeneratedCommands`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-deviceGeneratedCommands)
    feature must be enabled
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) and `flags` includes
    `VK_PIPELINE_CREATE_2_INDIRECT_BINDABLE_BIT_EXT`, then all stages
    must not specify `Xfb` execution mode
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) or
    [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader)
    and `VK_DYNAMIC_STATE_FRAGMENT_SHADING_RATE_KHR` is not included in
    `pDynamicState`->pDynamicStates,
    [VkPipelineFragmentShadingRateStateCreateInfoKHR](VkPipelineFragmentShadingRateStateCreateInfoKHR.md)::`fragmentSize`.width
    must be greater than or equal to `1`
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) or
    [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader)
    and `VK_DYNAMIC_STATE_FRAGMENT_SHADING_RATE_KHR` is not included in
    `pDynamicState`->pDynamicStates,
    [VkPipelineFragmentShadingRateStateCreateInfoKHR](VkPipelineFragmentShadingRateStateCreateInfoKHR.md)::`fragmentSize`.height
    must be greater than or equal to `1`
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) or
    [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader)
    and `VK_DYNAMIC_STATE_FRAGMENT_SHADING_RATE_KHR` is not included in
    `pDynamicState`->pDynamicStates,
    [VkPipelineFragmentShadingRateStateCreateInfoKHR](VkPipelineFragmentShadingRateStateCreateInfoKHR.md)::`fragmentSize`.width
    must be a power-of-two value
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) or
    [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader)
    and `VK_DYNAMIC_STATE_FRAGMENT_SHADING_RATE_KHR` is not included in
    `pDynamicState`->pDynamicStates,
    [VkPipelineFragmentShadingRateStateCreateInfoKHR](VkPipelineFragmentShadingRateStateCreateInfoKHR.md)::`fragmentSize`.height
    must be a power-of-two value
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) or
    [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader)
    and `VK_DYNAMIC_STATE_FRAGMENT_SHADING_RATE_KHR` is not included in
    `pDynamicState`->pDynamicStates,
    [VkPipelineFragmentShadingRateStateCreateInfoKHR](VkPipelineFragmentShadingRateStateCreateInfoKHR.md)::`fragmentSize`.width
    must be less than or equal to `4`
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) or
    [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader)
    and `VK_DYNAMIC_STATE_FRAGMENT_SHADING_RATE_KHR` is not included in
    `pDynamicState`->pDynamicStates,
    [VkPipelineFragmentShadingRateStateCreateInfoKHR](VkPipelineFragmentShadingRateStateCreateInfoKHR.md)::`fragmentSize`.height
    must be less than or equal to `4`
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) or
    [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader)
    and `VK_DYNAMIC_STATE_FRAGMENT_SHADING_RATE_KHR` is not included in
    `pDynamicState`->pDynamicStates, and the
    [`pipelineFragmentShadingRate`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-pipelineFragmentShadingRate) feature is not enabled,
    [VkPipelineFragmentShadingRateStateCreateInfoKHR](VkPipelineFragmentShadingRateStateCreateInfoKHR.md)::`fragmentSize`.width
    and
    [VkPipelineFragmentShadingRateStateCreateInfoKHR](VkPipelineFragmentShadingRateStateCreateInfoKHR.md)::`fragmentSize`.height
    must both be equal to `1`
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) or
    [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader)
    and `VK_DYNAMIC_STATE_FRAGMENT_SHADING_RATE_KHR` is not included in
    `pDynamicState`->pDynamicStates,
    [VkPipelineFragmentShadingRateStateCreateInfoKHR](VkPipelineFragmentShadingRateStateCreateInfoKHR.md)::`combinerOps`[0]
    must be a valid [VkFragmentShadingRateCombinerOpKHR](VkFragmentShadingRateCombinerOpKHR.md) value
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) or
    [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader)
    and `VK_DYNAMIC_STATE_FRAGMENT_SHADING_RATE_KHR` is not included in
    `pDynamicState`->pDynamicStates,
    [VkPipelineFragmentShadingRateStateCreateInfoKHR](VkPipelineFragmentShadingRateStateCreateInfoKHR.md)::`combinerOps`[1]
    must be a valid [VkFragmentShadingRateCombinerOpKHR](VkFragmentShadingRateCombinerOpKHR.md) value
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) or
    [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader)
    and `VK_DYNAMIC_STATE_FRAGMENT_SHADING_RATE_KHR` is not included in
    `pDynamicState`->pDynamicStates, and the
    [`primitiveFragmentShadingRate`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-primitiveFragmentShadingRate) feature is not enabled,
    [VkPipelineFragmentShadingRateStateCreateInfoKHR](VkPipelineFragmentShadingRateStateCreateInfoKHR.md)::`combinerOps`[0]
    must be `VK_FRAGMENT_SHADING_RATE_COMBINER_OP_KEEP_KHR`
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) or
    [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader)
    and `VK_DYNAMIC_STATE_FRAGMENT_SHADING_RATE_KHR` is not included in
    `pDynamicState`->pDynamicStates, and the
    [`attachmentFragmentShadingRate`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-attachmentFragmentShadingRate) feature is not enabled,
    [VkPipelineFragmentShadingRateStateCreateInfoKHR](VkPipelineFragmentShadingRateStateCreateInfoKHR.md)::`combinerOps`[1]
    must be `VK_FRAGMENT_SHADING_RATE_COMBINER_OP_KEEP_KHR`
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) and the
    [`primitiveFragmentShadingRateWithMultipleViewports`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-primitiveFragmentShadingRateWithMultipleViewports) limit is not
    supported, `VK_DYNAMIC_STATE_VIEWPORT_WITH_COUNT` is not included in
    `pDynamicState`->pDynamicStates, and
    [VkPipelineViewportStateCreateInfo](VkPipelineViewportStateCreateInfo.md)::`viewportCount` is greater
    than `1`, entry points specified in `pStages` must not write to the
    `PrimitiveShadingRateKHR` built-in
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) and the
    [`primitiveFragmentShadingRateWithMultipleViewports`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-primitiveFragmentShadingRateWithMultipleViewports) limit is not
    supported, and entry points specified in `pStages` write to the
    `ViewportIndex` built-in, they must not also write to the
    `PrimitiveShadingRateKHR` built-in
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) and the
    [`primitiveFragmentShadingRateWithMultipleViewports`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-primitiveFragmentShadingRateWithMultipleViewports) limit is not
    supported, and entry points specified in `pStages` write to the
    `ViewportMaskNV` built-in, they must not also write to the
    `PrimitiveShadingRateKHR` built-in
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) or
    [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader),
    the [`fragmentShadingRateNonTrivialCombinerOps`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-fragmentShadingRateNonTrivialCombinerOps) limit is not supported,
    and `VK_DYNAMIC_STATE_FRAGMENT_SHADING_RATE_KHR` is not included in
    `pDynamicState`->pDynamicStates, elements of
    [VkPipelineFragmentShadingRateStateCreateInfoKHR](VkPipelineFragmentShadingRateStateCreateInfoKHR.md)::`combinerOps`
    must be `VK_FRAGMENT_SHADING_RATE_COMBINER_OP_KEEP_KHR` or
    `VK_FRAGMENT_SHADING_RATE_COMBINER_OP_REPLACE_KHR`
  * 
     If the pipeline requires [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader)
    and `VK_DYNAMIC_STATE_FRAGMENT_SHADING_RATE_KHR` is not included in
    `pDynamicState`->pDynamicStates,
    [VkPipelineFragmentShadingRateEnumStateCreateInfoNV](VkPipelineFragmentShadingRateEnumStateCreateInfoNV.md)::`shadingRateType`
    must be a valid `VkFragmentShadingRateTypeNV` value
  * 
    If the pipeline requires [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader) and
    `VK_DYNAMIC_STATE_FRAGMENT_SHADING_RATE_KHR` is not included in
    `pDynamicState`->pDynamicStates,
    [VkPipelineFragmentShadingRateEnumStateCreateInfoNV](VkPipelineFragmentShadingRateEnumStateCreateInfoNV.md)::`shadingRate`
    must be a valid [VkFragmentShadingRateNV](VkFragmentShadingRateNV.md) value
  * 
    If the pipeline requires [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader) and
    `VK_DYNAMIC_STATE_FRAGMENT_SHADING_RATE_KHR` is not included in
    `pDynamicState`->pDynamicStates,
    [VkPipelineFragmentShadingRateEnumStateCreateInfoNV](VkPipelineFragmentShadingRateEnumStateCreateInfoNV.md)::`combinerOps`[0]
    must be a valid [VkFragmentShadingRateCombinerOpKHR](VkFragmentShadingRateCombinerOpKHR.md) value
  * 
    If the pipeline requires [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader) and
    `VK_DYNAMIC_STATE_FRAGMENT_SHADING_RATE_KHR` is not included in
    `pDynamicState`->pDynamicStates,
    [VkPipelineFragmentShadingRateEnumStateCreateInfoNV](VkPipelineFragmentShadingRateEnumStateCreateInfoNV.md)::`combinerOps`[1]
    must be a valid [VkFragmentShadingRateCombinerOpKHR](VkFragmentShadingRateCombinerOpKHR.md) value
  * 
    If the pipeline requires [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader) and
    `VK_DYNAMIC_STATE_FRAGMENT_SHADING_RATE_KHR` is not included in
    `pDynamicState`->pDynamicStates, and the
    [`fragmentShadingRateEnums`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-fragmentShadingRateEnums)
    feature is not enabled,
    [VkPipelineFragmentShadingRateEnumStateCreateInfoNV](VkPipelineFragmentShadingRateEnumStateCreateInfoNV.md)::`shadingRateType`
    must be equal to `VK_FRAGMENT_SHADING_RATE_TYPE_FRAGMENT_SIZE_NV`
  * 
    If the pipeline requires [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader) and
    `VK_DYNAMIC_STATE_FRAGMENT_SHADING_RATE_KHR` is not included in
    `pDynamicState`->pDynamicStates, and the
    [`pipelineFragmentShadingRate`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-pipelineFragmentShadingRate) feature is not enabled,
    [VkPipelineFragmentShadingRateEnumStateCreateInfoNV](VkPipelineFragmentShadingRateEnumStateCreateInfoNV.md)::`shadingRate`
    must be equal to
    `VK_FRAGMENT_SHADING_RATE_1_INVOCATION_PER_PIXEL_NV`
  * 
    If the pipeline requires [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader) and
    `VK_DYNAMIC_STATE_FRAGMENT_SHADING_RATE_KHR` is not included in
    `pDynamicState`->pDynamicStates, and the
    [`primitiveFragmentShadingRate`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-primitiveFragmentShadingRate) feature is not enabled,
    [VkPipelineFragmentShadingRateEnumStateCreateInfoNV](VkPipelineFragmentShadingRateEnumStateCreateInfoNV.md)::`combinerOps`[0]
    must be `VK_FRAGMENT_SHADING_RATE_COMBINER_OP_KEEP_KHR`
  * 
    If the pipeline requires [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader) and
    `VK_DYNAMIC_STATE_FRAGMENT_SHADING_RATE_KHR` is not included in
    `pDynamicState`->pDynamicStates, and the
    [`attachmentFragmentShadingRate`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-attachmentFragmentShadingRate) feature is not enabled,
    [VkPipelineFragmentShadingRateEnumStateCreateInfoNV](VkPipelineFragmentShadingRateEnumStateCreateInfoNV.md)::`combinerOps`[1]
    must be `VK_FRAGMENT_SHADING_RATE_COMBINER_OP_KEEP_KHR`
  * 
    If the pipeline requires [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader), and the
    [`fragmentShadingRateNonTrivialCombinerOps`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-fragmentShadingRateNonTrivialCombinerOps) limit is not supported
    and `VK_DYNAMIC_STATE_FRAGMENT_SHADING_RATE_KHR` is not included in
    `pDynamicState`->pDynamicStates, elements of
    [VkPipelineFragmentShadingRateEnumStateCreateInfoNV](VkPipelineFragmentShadingRateEnumStateCreateInfoNV.md)::`combinerOps`
    must be `VK_FRAGMENT_SHADING_RATE_COMBINER_OP_KEEP_KHR` or
    `VK_FRAGMENT_SHADING_RATE_COMBINER_OP_REPLACE_KHR`
  * 
    If the pipeline requires [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader), and the
    [`supersampleFragmentShadingRates`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-supersampleFragmentShadingRates) feature is not enabled,
    [VkPipelineFragmentShadingRateEnumStateCreateInfoNV](VkPipelineFragmentShadingRateEnumStateCreateInfoNV.md)::`shadingRate`
    must not be equal to
    `VK_FRAGMENT_SHADING_RATE_2_INVOCATIONS_PER_PIXEL_NV`,
    `VK_FRAGMENT_SHADING_RATE_4_INVOCATIONS_PER_PIXEL_NV`,
    `VK_FRAGMENT_SHADING_RATE_8_INVOCATIONS_PER_PIXEL_NV`, or
    `VK_FRAGMENT_SHADING_RATE_16_INVOCATIONS_PER_PIXEL_NV`
  * 
    If the pipeline requires [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader), and the
    [`noInvocationFragmentShadingRates`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-noInvocationFragmentShadingRates) feature is not enabled,
    [VkPipelineFragmentShadingRateEnumStateCreateInfoNV](VkPipelineFragmentShadingRateEnumStateCreateInfoNV.md)::`shadingRate`
    must not be equal to `VK_FRAGMENT_SHADING_RATE_NO_INVOCATIONS_NV`
  * 
    All elements of the `pDynamicStates` member of `pDynamicState`
    must not be `VK_DYNAMIC_STATE_RAY_TRACING_PIPELINE_STACK_SIZE_KHR`
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) and the
    [`vertexInputDynamicState`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-vertexInputDynamicState)
    feature is not enabled, there must be no element of the
    `pDynamicStates` member of `pDynamicState` set to
    `VK_DYNAMIC_STATE_VERTEX_INPUT_EXT`
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), and includes a mesh shader, there
    must be no element of the `pDynamicStates` member of
    `pDynamicState` set to `VK_DYNAMIC_STATE_VERTEX_INPUT_EXT`
  * 
    If the [`colorWriteEnable`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-colorWriteEnable) feature is
    not enabled, there must be no element of the `pDynamicStates`
    member of `pDynamicState` set to
    `VK_DYNAMIC_STATE_COLOR_WRITE_ENABLE_EXT`
  * 
    If the pipeline requires [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader), and
    the ``VK_QCOM_render_pass_shader_resolve`` extension
or
    the [`customResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-customResolve) feature
    is enabled, `rasterizationSamples` is not dynamic, and if subpass
    has any input attachments, and if the subpass description contains
    `VK_SUBPASS_DESCRIPTION_FRAGMENT_REGION_BIT_EXT`, then the sample
    count of the input attachments must equal `rasterizationSamples`
  * 
    If the pipeline requires [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader), and
    the ``VK_QCOM_render_pass_shader_resolve`` extension
or
    the [`customResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-customResolve) feature
    is enabled, and if the subpass description contains
    `VK_SUBPASS_DESCRIPTION_FRAGMENT_REGION_BIT_EXT`, then
    `sampleShadingEnable` must be false
  * 
    If the [`dynamicRendering`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-dynamicRendering) feature is
    not enabled and the pipeline requires
    [pre-rasterization shader
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), [fragment shader
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader), or [fragment
    output interface state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), `renderPass` must not be
    dlink:VK_NULL_HANDLE
  * 
    If [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md) is included in the `pNext`
    chain, then `renderPass` must be dlink:VK_NULL_HANDLE
  * 
    If the [`multiview`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-multiview) feature is not enabled,
    the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) or
    [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader),
    and `renderPass` is dlink:VK_NULL_HANDLE,
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`viewMask` must be `0`
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) or
    [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader),
    and `renderPass` is dlink:VK_NULL_HANDLE, the index of the most
    significant bit in [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`viewMask`
    must be less than [`maxMultiviewViewCount`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxMultiviewViewCount)
  * 
    If the pipeline requires [fragment output interface state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), and `renderPass` is
    dlink:VK_NULL_HANDLE, and
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`colorAttachmentCount` is not
    0, [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`pColorAttachmentFormats`
    must be a valid pointer to an array of `colorAttachmentCount` valid
    [VkFormat](VkFormat.md) values
  * 
    If the pipeline requires [fragment output interface state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), and `renderPass` is
    dlink:VK_NULL_HANDLE, each element of
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`pColorAttachmentFormats` must
    be a valid [VkFormat](VkFormat.md) value
  * 
    If the pipeline requires [fragment output interface state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), `renderPass` is
    dlink:VK_NULL_HANDLE, and any element of
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`pColorAttachmentFormats` is
    not `VK_FORMAT_UNDEFINED`, that format must be a format with
    [potential format features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#potential-format-features) that include
    `VK_FORMAT_FEATURE_COLOR_ATTACHMENT_BIT`
    or `VK_FORMAT_FEATURE_2_LINEAR_COLOR_ATTACHMENT_BIT_NV`
  * 
    If the pipeline requires [fragment output interface state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), and `renderPass` is
    dlink:VK_NULL_HANDLE,
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`depthAttachmentFormat` must
    be a valid [VkFormat](VkFormat.md) value
  * 
    If the pipeline requires [fragment output interface state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), and `renderPass` is
    dlink:VK_NULL_HANDLE,
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`stencilAttachmentFormat` must
    be a valid [VkFormat](VkFormat.md) value
  * 
    If the pipeline requires [fragment output interface state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), `renderPass` is
    dlink:VK_NULL_HANDLE, and
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`depthAttachmentFormat` is not
    `VK_FORMAT_UNDEFINED`, it must be a format with
    [potential format features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#potential-format-features) that include
    `VK_FORMAT_FEATURE_DEPTH_STENCIL_ATTACHMENT_BIT`
  * 
    If the pipeline requires [fragment output interface state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), `renderPass` is
    dlink:VK_NULL_HANDLE, and
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`stencilAttachmentFormat` is
    not `VK_FORMAT_UNDEFINED`, it must be a format with
    [potential format features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#potential-format-features) that include
    `VK_FORMAT_FEATURE_DEPTH_STENCIL_ATTACHMENT_BIT`
  * 
    If the pipeline requires [fragment output interface state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), `renderPass` is
    dlink:VK_NULL_HANDLE, and
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`depthAttachmentFormat` is not
    `VK_FORMAT_UNDEFINED`, it must be a format that includes a depth
    component
  * 
    If the pipeline requires [fragment output interface state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), `renderPass` is
    dlink:VK_NULL_HANDLE, and
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`stencilAttachmentFormat` is
    not `VK_FORMAT_UNDEFINED`, it must be a format that includes a
    stencil component
  * 
    If the pipeline requires [fragment output interface state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), `renderPass` is
    dlink:VK_NULL_HANDLE,
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`depthAttachmentFormat` is not
    `VK_FORMAT_UNDEFINED`, and
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`stencilAttachmentFormat` is
    not `VK_FORMAT_UNDEFINED`, `depthAttachmentFormat` must equal
    `stencilAttachmentFormat`
  * 
    If `renderPass` is dlink:VK_NULL_HANDLE, the pipeline is being
    created with [fragment
    shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader) and [fragment output interface state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), and either of
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`depthAttachmentFormat` or
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`stencilAttachmentFormat` are
    not `VK_FORMAT_UNDEFINED`,
    and the ``VK_EXT_extended_dynamic_state3`` extension is not enabled
    or any of the `VK_DYNAMIC_STATE_DEPTH_TEST_ENABLE`,
    `VK_DYNAMIC_STATE_DEPTH_WRITE_ENABLE`,
    `VK_DYNAMIC_STATE_DEPTH_COMPARE_OP`,
    `VK_DYNAMIC_STATE_DEPTH_BOUNDS_TEST_ENABLE`,
    `VK_DYNAMIC_STATE_STENCIL_TEST_ENABLE`,
    `VK_DYNAMIC_STATE_STENCIL_OP`, or
    `VK_DYNAMIC_STATE_DEPTH_BOUNDS` dynamic states are not set,
    `pDepthStencilState` must be a valid pointer to a valid
    [VkPipelineDepthStencilStateCreateInfo](VkPipelineDepthStencilStateCreateInfo.md) structure
  * 
    If `pDepthStencilState` is not `NULL` it must be a valid pointer to
    a valid [VkPipelineDepthStencilStateCreateInfo](VkPipelineDepthStencilStateCreateInfo.md) structure
  * 
    If `renderPass` is dlink:VK_NULL_HANDLE and the pipeline is being
    created with [fragment
    shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader) but not [fragment output interface state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output),
    and the ``VK_EXT_extended_dynamic_state3`` extension is not
    enabled, or any of the `VK_DYNAMIC_STATE_DEPTH_TEST_ENABLE`,
    `VK_DYNAMIC_STATE_DEPTH_WRITE_ENABLE`,
    `VK_DYNAMIC_STATE_DEPTH_COMPARE_OP`,
    `VK_DYNAMIC_STATE_DEPTH_BOUNDS_TEST_ENABLE`,
    `VK_DYNAMIC_STATE_STENCIL_TEST_ENABLE`,
    `VK_DYNAMIC_STATE_STENCIL_OP`, or
    `VK_DYNAMIC_STATE_DEPTH_BOUNDS` dynamic states are not set,
    `pDepthStencilState` must be a valid pointer to a valid
    [VkPipelineDepthStencilStateCreateInfo](VkPipelineDepthStencilStateCreateInfo.md) structure
  * 
    If `pDepthStencilState` is not `NULL` it must be a valid pointer to
    a valid [VkPipelineDepthStencilStateCreateInfo](VkPipelineDepthStencilStateCreateInfo.md) structure
  * 
    If `renderPass` is dlink:VK_NULL_HANDLE, the pipeline is being
    created with [fragment
    output interface state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), and any element of
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`pColorAttachmentFormats` is
    not `VK_FORMAT_UNDEFINED`,
    and the ``VK_EXT_extended_dynamic_state3`` extension is not
    enabled, or any of the `VK_DYNAMIC_STATE_LOGIC_OP_ENABLE_EXT`,
    `VK_DYNAMIC_STATE_LOGIC_OP_EXT`,
    `VK_DYNAMIC_STATE_COLOR_BLEND_ENABLE_EXT`,
    `VK_DYNAMIC_STATE_COLOR_BLEND_EQUATION_EXT`,
    `VK_DYNAMIC_STATE_COLOR_WRITE_MASK_EXT`, or
    `VK_DYNAMIC_STATE_BLEND_CONSTANTS` dynamic states are not set,
    `pColorBlendState` must be a valid pointer to a valid
    [VkPipelineColorBlendStateCreateInfo](VkPipelineColorBlendStateCreateInfo.md) structure
  * 
    If `pColorBlendState` is not `NULL` it must be a valid pointer to a
    valid [VkPipelineColorBlendStateCreateInfo](VkPipelineColorBlendStateCreateInfo.md) structure
  * 
    If `renderPass` is dlink:VK_NULL_HANDLE, the `attachmentCount`
    member of `pColorBlendState` is not ignored, and the pipeline is
    being created with [fragment output interface state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output),
    `pColorBlendState`->attachmentCount must be equal to
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`colorAttachmentCount`
  * 
    If `renderPass` is dlink:VK_NULL_HANDLE, a
    [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md) structure is in the `pNext`
    chain, and the pipeline is being created with
    [fragment output interface
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`colorAttachmentCount`
    must be equal to
    [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md)::`colorAttachmentCount`
  * 
    If `renderPass` is dlink:VK_NULL_HANDLE, the pipeline is being
    created with [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization),
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`viewMask` is not `0`, and the
    [`multiviewTessellationShader`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-multiview-tess) feature
    is not enabled, then `pStages` must not include tessellation
    shaders
  * 
    If `renderPass` is dlink:VK_NULL_HANDLE, the pipeline is being
    created with [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization),
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`viewMask` is not `0`, and the
    [`multiviewGeometryShader`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-multiview-gs) feature is not
    enabled, then `pStages` must not include a geometry shader
  * 
    If `renderPass` is dlink:VK_NULL_HANDLE, the pipeline is being
    created with [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), and
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`viewMask` is not `0`, all of
    the shaders in the pipeline must not include variables decorated with
    the `Layer` built-in decoration in their interfaces
  * 
    If `renderPass` is dlink:VK_NULL_HANDLE, the pipeline is being
    created with [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), and
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`viewMask` is not `0`, and
    `multiviewMeshShader` is not enabled, then `pStages` must not
    include a mesh shader
  * 
    If `renderPass` is dlink:VK_NULL_HANDLE, the pipeline is being
    created with [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), `pStages` includes a mesh shader,
    and [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`viewMask` is not `0`, then
    the index of the most significant bit in `viewMask` must be less
    than [`maxMeshMultiviewViewCount`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxMeshMultiviewViewCount)
  * 
    If
    the [`dynamicRenderingLocalRead`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-dynamicRenderingLocalRead) feature is not enabled,
    the pipeline requires [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader), and `renderPass` is dlink:VK_NULL_HANDLE,
    fragment shaders in `pStages` must not include the
    `InputAttachment` capability
  * 
    If the pipeline requires [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader) and `renderPass` is not
    dlink:VK_NULL_HANDLE, fragment shaders in `pStages` must not
    include any of the `TileImageColorReadAccessEXT`,
    `TileImageDepthReadAccessEXT`, or `TileImageStencilReadAccessEXT`
    capabilities
  * 
    If the pipeline requires [fragment output interface state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output) and `renderPass` is
    dlink:VK_NULL_HANDLE, for each color attachment format defined by the
    `pColorAttachmentFormats` member of
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md), if its
    [potential format features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#potential-format-features) do not contain
    `VK_FORMAT_FEATURE_COLOR_ATTACHMENT_BLEND_BIT`, then the
    `blendEnable` member of the corresponding element of the
    `pAttachments` member of `pColorBlendState` must be
    `VK_FALSE`
  * 
    If the pipeline requires [fragment output interface state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output) and `renderPass` is
    dlink:VK_NULL_HANDLE, if the `pNext` chain includes
    [VkAttachmentSampleCountInfoAMD](VkAttachmentSampleCountInfoAMD.md) or
    `VkAttachmentSampleCountInfoNV`, the `colorAttachmentCount`
    member of that structure must be equal to the value of
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`colorAttachmentCount`
  * 
    If `pStages` includes a fragment shader stage, and the fragment
    shader declares the `EarlyFragmentTests` execution mode, the
    `flags` member of [VkPipelineDepthStencilStateCreateInfo](VkPipelineDepthStencilStateCreateInfo.md) must
    not include
    `VK_PIPELINE_DEPTH_STENCIL_STATE_CREATE_RASTERIZATION_ORDER_ATTACHMENT_DEPTH_ACCESS_BIT_EXT`
    or
    `VK_PIPELINE_DEPTH_STENCIL_STATE_CREATE_RASTERIZATION_ORDER_ATTACHMENT_STENCIL_ACCESS_BIT_EXT`
  * 
    If
    the [`dynamicRenderingLocalRead`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-dynamicRenderingLocalRead) feature is not enabled,
    the pipeline requires [fragment output interface state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), and the `flags` member of
    [VkPipelineColorBlendStateCreateInfo](VkPipelineColorBlendStateCreateInfo.md) includes
    `VK_PIPELINE_COLOR_BLEND_STATE_CREATE_RASTERIZATION_ORDER_ATTACHMENT_ACCESS_BIT_EXT`,
    `renderPass` must not be dlink:VK_NULL_HANDLE
  * 
    If
    the [`dynamicRenderingLocalRead`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-dynamicRenderingLocalRead) feature is not enabled,
    the pipeline requires [fragment output interface state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), and the `flags` member of
    [VkPipelineDepthStencilStateCreateInfo](VkPipelineDepthStencilStateCreateInfo.md) includes
    `VK_PIPELINE_DEPTH_STENCIL_STATE_CREATE_RASTERIZATION_ORDER_ATTACHMENT_DEPTH_ACCESS_BIT_EXT`
    or
    `VK_PIPELINE_DEPTH_STENCIL_STATE_CREATE_RASTERIZATION_ORDER_ATTACHMENT_STENCIL_ACCESS_BIT_EXT`,
    `renderPass` must not be dlink:VK_NULL_HANDLE
  * 
    If the [fragment output
    interface state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), elements of the `pColorAttachmentSamples` member
    of [VkAttachmentSampleCountInfoAMD](VkAttachmentSampleCountInfoAMD.md) or
    `VkAttachmentSampleCountInfoNV` must be valid
    [VkSampleCountFlagBits](VkSampleCountFlagBits.md) values
  * 
    If the [fragment output
    interface state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output) and the `depthStencilAttachmentSamples` member of
    [VkAttachmentSampleCountInfoAMD](VkAttachmentSampleCountInfoAMD.md) or
    `VkAttachmentSampleCountInfoNV` is not 0, it must be a valid
    [VkSampleCountFlagBits](VkSampleCountFlagBits.md) value
  * 
    If the pipeline requires [fragment output interface state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), `renderPass` is not
    dlink:VK_NULL_HANDLE, and the `flags` member of
    [VkPipelineColorBlendStateCreateInfo](VkPipelineColorBlendStateCreateInfo.md) includes
    `VK_PIPELINE_COLOR_BLEND_STATE_CREATE_RASTERIZATION_ORDER_ATTACHMENT_ACCESS_BIT_EXT`
    `subpass` must have been created with
    `VK_SUBPASS_DESCRIPTION_RASTERIZATION_ORDER_ATTACHMENT_COLOR_ACCESS_BIT_EXT`
  * 
    If the pipeline requires [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader), `renderPass` is not dlink:VK_NULL_HANDLE,
    and the `flags` member of
    [VkPipelineDepthStencilStateCreateInfo](VkPipelineDepthStencilStateCreateInfo.md) includes
    `VK_PIPELINE_DEPTH_STENCIL_STATE_CREATE_RASTERIZATION_ORDER_ATTACHMENT_DEPTH_ACCESS_BIT_EXT`,
    `subpass` must have been created with
    `VK_SUBPASS_DESCRIPTION_RASTERIZATION_ORDER_ATTACHMENT_DEPTH_ACCESS_BIT_EXT`
  * 
    If the pipeline requires [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader), `renderPass` is not dlink:VK_NULL_HANDLE,
    and the `flags` member of
    [VkPipelineDepthStencilStateCreateInfo](VkPipelineDepthStencilStateCreateInfo.md) includes
    `VK_PIPELINE_DEPTH_STENCIL_STATE_CREATE_RASTERIZATION_ORDER_ATTACHMENT_STENCIL_ACCESS_BIT_EXT`,
    `subpass` must have been created with
    `VK_SUBPASS_DESCRIPTION_RASTERIZATION_ORDER_ATTACHMENT_STENCIL_ACCESS_BIT_EXT`
  * 
    If
    [VkPipelineCreationFeedbackCreateInfo](VkPipelineCreationFeedbackCreateInfo.md)::`pipelineStageCreationFeedbackCount`
    is not `0`, it must be equal to `stageCount`
  * 
    If `renderPass` is dlink:VK_NULL_HANDLE, the pipeline is being
    created with [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) or
    [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader),
    and
    [VkMultiviewPerViewAttributesInfoNVX](VkMultiviewPerViewAttributesInfoNVX.md)::`perViewAttributesPositionXOnly`
    is `VK_TRUE` then
    [VkMultiviewPerViewAttributesInfoNVX](VkMultiviewPerViewAttributesInfoNVX.md)::`perViewAttributes` must
    also be `VK_TRUE`
  * 
    If [VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md)::`flags` includes
    only one of
    `VK_GRAPHICS_PIPELINE_LIBRARY_PRE_RASTERIZATION_SHADERS_BIT_EXT` or
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`, and an
    element of `VkPipelineLibraryCreateInfoKHR`::`pLibraries`
    includes the other flag, the value of
    [VkMultiviewPerViewAttributesInfoNVX](VkMultiviewPerViewAttributesInfoNVX.md)::`perViewAttributes`
    specified in both this pipeline and the library must be equal
  * 
    If one element of `VkPipelineLibraryCreateInfoKHR`::`pLibraries`
    includes
    `VK_GRAPHICS_PIPELINE_LIBRARY_PRE_RASTERIZATION_SHADERS_BIT_EXT` and
    another element includes
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`, the value of
    [VkMultiviewPerViewAttributesInfoNVX](VkMultiviewPerViewAttributesInfoNVX.md)::`perViewAttributes`
    specified in both libraries must be equal
  * 
    If [VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md)::`flags` includes
    only one of
    `VK_GRAPHICS_PIPELINE_LIBRARY_PRE_RASTERIZATION_SHADERS_BIT_EXT` or
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`, and an
    element of `VkPipelineLibraryCreateInfoKHR`::`pLibraries`
    includes the other flag, the value of
    [VkMultiviewPerViewAttributesInfoNVX](VkMultiviewPerViewAttributesInfoNVX.md)::`perViewAttributesPositionXOnly`
    specified in both this pipeline and the library must be equal
  * 
    If one element of `VkPipelineLibraryCreateInfoKHR`::`pLibraries`
    includes
    `VK_GRAPHICS_PIPELINE_LIBRARY_PRE_RASTERIZATION_SHADERS_BIT_EXT` and
    another element includes
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`, the value of
    [VkMultiviewPerViewAttributesInfoNVX](VkMultiviewPerViewAttributesInfoNVX.md)::`perViewAttributesPositionXOnly`
    specified in both libraries must be equal
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) or
    [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader),
    `pStages` must be a valid pointer to an array of `stageCount`
    valid [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md) structures
  * 
    If the pipeline does not require
    [pre-rasterization shader
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) or [fragment shader
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader), `stageCount` must be zero
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization),
    and [related dynamic state is not
    set](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-pRasterizationState-null),
    `pRasterizationState` must be a valid pointer to a valid
    [VkPipelineRasterizationStateCreateInfo](VkPipelineRasterizationStateCreateInfo.md) structure
  * 
    If
    [VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md)::`flags` includes
    `VK_GRAPHICS_PIPELINE_LIBRARY_PRE_RASTERIZATION_SHADERS_BIT_EXT`,
    and
    [related dynamic state is not set](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-pMultisampleState-null),
    then `pMultisampleState` must be a valid pointer to a valid
    [VkPipelineMultisampleStateCreateInfo](VkPipelineMultisampleStateCreateInfo.md) structure
  * 
    If `pRasterizationState` is not `NULL` it must be a valid pointer
    to a valid [VkPipelineRasterizationStateCreateInfo](VkPipelineRasterizationStateCreateInfo.md) structure
  * 
    If the pipeline requires [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader) or
    [pre-rasterization shader
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization),
    and `VkPipelineCreateFlags2CreateInfoKHR`::`flags` does not
    include `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT`,
    `layout` must be a valid [VkPipelineLayout](VkPipelineLayout.md) handle
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization),
    [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader),
    or [fragment output
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output),
    and `renderPass` is not dlink:VK_NULL_HANDLE,
    `renderPass` must be a valid `VkRenderPass` handle
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), `stageCount` must be greater than
    `0`
  * 
    If the [`graphicsPipelineLibrary`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-graphicsPipelineLibrary) feature is not enabled,
and if
    the [`shaderMeshEnqueue`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderMeshEnqueue) feature is
    not enabled,
    `flags` must not include `VK_PIPELINE_CREATE_LIBRARY_BIT_KHR`
  * 
    {empty}
    If the [`shaderMeshEnqueue`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderMeshEnqueue) feature is
    not enabled, and
    the pipeline is being created with
    [all possible state subsets](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-complete),
    `flags` must not include `VK_PIPELINE_CREATE_LIBRARY_BIT_KHR`
  * 
    If `flags` includes
    `VK_PIPELINE_CREATE_LINK_TIME_OPTIMIZATION_BIT_EXT`, pipeline
    libraries included via `VkPipelineLibraryCreateInfoKHR` must have
    been created with
    `VK_PIPELINE_CREATE_RETAIN_LINK_TIME_OPTIMIZATION_INFO_BIT_EXT`
  * 
    If `flags` includes
    `VK_PIPELINE_CREATE_RETAIN_LINK_TIME_OPTIMIZATION_INFO_BIT_EXT`,
    `flags` must also include `VK_PIPELINE_CREATE_LIBRARY_BIT_KHR`
  * 
    If `flags` includes
    `VK_PIPELINE_CREATE_RETAIN_LINK_TIME_OPTIMIZATION_INFO_BIT_EXT`,
    pipeline libraries included via `VkPipelineLibraryCreateInfoKHR`
    must have been created with
    `VK_PIPELINE_CREATE_RETAIN_LINK_TIME_OPTIMIZATION_INFO_BIT_EXT`
  * 
    Any pipeline libraries included via
    `VkPipelineLibraryCreateInfoKHR`::`pLibraries` must not include
    any [state subset](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets) already defined by this
    structure or defined by any other pipeline library in
    `VkPipelineLibraryCreateInfoKHR`::`pLibraries`
  * 
    If
    `VkPipelineCreateFlags2CreateInfoKHR`::`flags` does not include
    `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT`,
    [VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md)::`flags` includes only
    one of
    `VK_GRAPHICS_PIPELINE_LIBRARY_PRE_RASTERIZATION_SHADERS_BIT_EXT` or
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`, and an
    element of `VkPipelineLibraryCreateInfoKHR`::`pLibraries`
    includes the other flag, and `layout` was not created with
    `VK_PIPELINE_LAYOUT_CREATE_INDEPENDENT_SETS_BIT_EXT`, then the
    `layout` used by this pipeline and the library must be _identically
    defined_
  * 
    If
    `VkPipelineCreateFlags2CreateInfoKHR`::`flags` does not include
    `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT`,
    one element of `VkPipelineLibraryCreateInfoKHR`::`pLibraries`
    includes
    `VK_GRAPHICS_PIPELINE_LIBRARY_PRE_RASTERIZATION_SHADERS_BIT_EXT` and
    another element includes
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`, and the
    `layout` specified by either library was not created with
    `VK_PIPELINE_LAYOUT_CREATE_INDEPENDENT_SETS_BIT_EXT`, then the
    `layout` used by each library must be
    [identically defined](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#glossary-identically-defined)
  * 
    If
    `VkPipelineCreateFlags2CreateInfoKHR`::`flags` does not include
    `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT`,
    [VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md)::`flags` includes only
    one of
    `VK_GRAPHICS_PIPELINE_LIBRARY_PRE_RASTERIZATION_SHADERS_BIT_EXT` or
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`, an element
    of `VkPipelineLibraryCreateInfoKHR`::`pLibraries` includes the
    other subset, and `layout` was created with
    `VK_PIPELINE_LAYOUT_CREATE_INDEPENDENT_SETS_BIT_EXT`, then the
    `layout` used by the library must also have been created with
    `VK_PIPELINE_LAYOUT_CREATE_INDEPENDENT_SETS_BIT_EXT`
  * 
    If
    `VkPipelineCreateFlags2CreateInfoKHR`::`flags` does not include
    `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT`,
    one element of `VkPipelineLibraryCreateInfoKHR`::`pLibraries`
    includes
    `VK_GRAPHICS_PIPELINE_LIBRARY_PRE_RASTERIZATION_SHADERS_BIT_EXT` and
    another element includes
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`, and the
    `layout` specified by either library was created with
    `VK_PIPELINE_LAYOUT_CREATE_INDEPENDENT_SETS_BIT_EXT`, then the
    `layout` used by both libraries must have been created with
    `VK_PIPELINE_LAYOUT_CREATE_INDEPENDENT_SETS_BIT_EXT`
  * 
    If
    `VkPipelineCreateFlags2CreateInfoKHR`::`flags` does not include
    `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT`,
    [VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md)::`flags` includes only
    one of
    `VK_GRAPHICS_PIPELINE_LIBRARY_PRE_RASTERIZATION_SHADERS_BIT_EXT` or
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`, an element
    of `VkPipelineLibraryCreateInfoKHR`::`pLibraries` includes the
    other subset, and `layout` was created with
    `VK_PIPELINE_LAYOUT_CREATE_INDEPENDENT_SETS_BIT_EXT`, elements of
    the `pSetLayouts` array which `layout` was created with that are
    not dlink:VK_NULL_HANDLE must be
    [identically defined](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#glossary-identically-defined) to the element at
    the same index of `pSetLayouts` used to create the library's
    `layout`
  * 
    If
    `VkPipelineCreateFlags2CreateInfoKHR`::`flags` does not include
    `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT`,
    one element of `VkPipelineLibraryCreateInfoKHR`::`pLibraries`
    includes
    `VK_GRAPHICS_PIPELINE_LIBRARY_PRE_RASTERIZATION_SHADERS_BIT_EXT` and
    another element includes
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`, and the
    `layout` specified by either library was created with
    `VK_PIPELINE_LAYOUT_CREATE_INDEPENDENT_SETS_BIT_EXT`, elements of
    the `pSetLayouts` array which either `layout` was created with
    that are not dlink:VK_NULL_HANDLE must be
    [identically defined](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#glossary-identically-defined) to the element at
    the same index of `pSetLayouts` used to create the other library's
    `layout`
  * 
    If
    `VkPipelineCreateFlags2CreateInfoKHR`::`flags` does not include
    `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT`,
    [VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md)::`flags` includes only
    one of
    `VK_GRAPHICS_PIPELINE_LIBRARY_PRE_RASTERIZATION_SHADERS_BIT_EXT` or
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`, and an
    element of `VkPipelineLibraryCreateInfoKHR`::`pLibraries`
    includes the other flag, any descriptor set layout _N_ specified by
    `layout` in both this pipeline and the library which include
    bindings accessed by shader stages in each must be _identically
    defined_
  * 
    If
    `VkPipelineCreateFlags2CreateInfoKHR`::`flags` does not include
    `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT`,
    one element of `VkPipelineLibraryCreateInfoKHR`::`pLibraries`
    includes
    `VK_GRAPHICS_PIPELINE_LIBRARY_PRE_RASTERIZATION_SHADERS_BIT_EXT` and
    another element includes
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`, any
    descriptor set layout _N_ specified by `layout` in both libraries
    which include bindings accessed by shader stages in each must be
    [identically defined](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#glossary-identically-defined)
  * 
    If
    `VkPipelineCreateFlags2CreateInfoKHR`::`flags` does not include
    `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT`,
    [VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md)::`flags` includes only
    one of
    `VK_GRAPHICS_PIPELINE_LIBRARY_PRE_RASTERIZATION_SHADERS_BIT_EXT` or
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`, and an
    element of `VkPipelineLibraryCreateInfoKHR`::`pLibraries`
    includes the other flag, push constants specified in `layout` in
    both this pipeline and the library which are available to shader stages
    in each must be [identically defined](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#glossary-identically-defined)
  * 
    If
    `VkPipelineCreateFlags2CreateInfoKHR`::`flags` does not include
    `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT`, and
    one element of `VkPipelineLibraryCreateInfoKHR`::`pLibraries`
    includes
    `VK_GRAPHICS_PIPELINE_LIBRARY_PRE_RASTERIZATION_SHADERS_BIT_EXT` and
    another element includes
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`, push
    constants specified in `layout` in both this pipeline and the
    library which are available to shader stages in each must be
    [identically defined](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#glossary-identically-defined)
  * 
    If
    `VkPipelineCreateFlags2CreateInfoKHR`::`flags` does not include
    `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT`, and
    [VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md)::`flags` includes only
    one of
    `VK_GRAPHICS_PIPELINE_LIBRARY_PRE_RASTERIZATION_SHADERS_BIT_EXT` or
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`, an element
    of `VkPipelineLibraryCreateInfoKHR`::`pLibraries` includes the
    other subset, `VK_PIPELINE_LAYOUT_CREATE_INDEPENDENT_SETS_BIT_EXT`
    was not used, and any element of the `pSetLayouts` array when
    `layout` was created and the corresponding element of the
    `pSetLayouts` array used to create the library's `layout` must
    not both be dlink:VK_NULL_HANDLE
  * 
    If
    `VkPipelineCreateFlags2CreateInfoKHR`::`flags` does not include
    `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT`,
    one element of `VkPipelineLibraryCreateInfoKHR`::`pLibraries`
    includes
    `VK_GRAPHICS_PIPELINE_LIBRARY_PRE_RASTERIZATION_SHADERS_BIT_EXT` and
    another element includes
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`,
    `VK_PIPELINE_LAYOUT_CREATE_INDEPENDENT_SETS_BIT_EXT` was not used,
    and any element of the `pSetLayouts` array used to create each
    library's `layout` was dlink:VK_NULL_HANDLE, then the corresponding
    element of the `pSetLayouts` array used to create the other
    library's `layout` must not be dlink:VK_NULL_HANDLE
  * 
    If
    `VkPipelineCreateFlags2CreateInfoKHR`::`flags` does not include
    `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT`,
    [VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md)::`flags` includes only
    one of
    `VK_GRAPHICS_PIPELINE_LIBRARY_PRE_RASTERIZATION_SHADERS_BIT_EXT` or
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`, an element
    of `VkPipelineLibraryCreateInfoKHR`::`pLibraries` includes the
    other subset, and any element of the `pSetLayouts` array which
    `layout` was created with was dlink:VK_NULL_HANDLE, then the
    corresponding element of the `pSetLayouts` array used to create the
    library's `layout` must not have shader bindings for shaders in the
    other subset
  * 
    If
    `VkPipelineCreateFlags2CreateInfoKHR`::`flags` does not include
    `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT`,
    [VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md)::`flags` includes only
    one of
    `VK_GRAPHICS_PIPELINE_LIBRARY_PRE_RASTERIZATION_SHADERS_BIT_EXT` or
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`, an element
    of `VkPipelineLibraryCreateInfoKHR`::`pLibraries` includes the
    other subset, and any element of the `pSetLayouts` array used to
    create the library's `layout` was dlink:VK_NULL_HANDLE, then the
    corresponding element of the `pSetLayouts` array used to create this
    pipeline's `layout` must not have shader bindings for shaders in
    the other subset
  * 
    If
    `VkPipelineCreateFlags2CreateInfoKHR`::`flags` does not include
    `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT`,
    one element of `VkPipelineLibraryCreateInfoKHR`::`pLibraries`
    includes
    `VK_GRAPHICS_PIPELINE_LIBRARY_PRE_RASTERIZATION_SHADERS_BIT_EXT` and
    another element includes
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`, and any
    element of the `pSetLayouts` array used to create each library's
    `layout` was dlink:VK_NULL_HANDLE, then the corresponding element of
    the `pSetLayouts` array used to create the other library's
    `layout` must not have shader bindings for shaders in the other
    subset
  * 
    If
    `VkPipelineCreateFlags2CreateInfoKHR`::`flags` does not include
    `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT`, and
    [VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md)::`flags` includes both
    `VK_GRAPHICS_PIPELINE_LIBRARY_PRE_RASTERIZATION_SHADERS_BIT_EXT` and
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`, `layout`
    must have been created with no elements of the `pSetLayouts` array
    set to dlink:VK_NULL_HANDLE
  * 
    If
    `VkPipelineCreateFlags2CreateInfoKHR`::`flags` does not include
    `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT`,
    [VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md)::`flags` includes
    `VK_GRAPHICS_PIPELINE_LIBRARY_PRE_RASTERIZATION_SHADERS_BIT_EXT`,
    and `pRasterizationState`->rasterizerDiscardEnable is `VK_TRUE`,
    `layout` must have been created with no elements of the
    `pSetLayouts` array set to dlink:VK_NULL_HANDLE
  * 
    If [VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md)::`flags` includes at
    least one of and no more than two of
    `VK_GRAPHICS_PIPELINE_LIBRARY_PRE_RASTERIZATION_SHADERS_BIT_EXT`,
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`, or
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_OUTPUT_INTERFACE_BIT_EXT`,
    and an element of `VkPipelineLibraryCreateInfoKHR`::`pLibraries`
    includes one of the other flags, the value of `subpass` must be
    equal to that used to create the library
  * 
    If one element of `VkPipelineLibraryCreateInfoKHR`::`pLibraries`
    includes at least one of and no more than two of
    `VK_GRAPHICS_PIPELINE_LIBRARY_PRE_RASTERIZATION_SHADERS_BIT_EXT`,
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`, or
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_OUTPUT_INTERFACE_BIT_EXT`,
    and another element of
    `VkPipelineLibraryCreateInfoKHR`::`pLibraries` includes one of
    the other flags, the value of `subpass` used to create each library
    must be identical
  * 
    If `renderpass` is not dlink:VK_NULL_HANDLE,
    [VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md)::`flags` includes at
    least one of and no more than two of
    `VK_GRAPHICS_PIPELINE_LIBRARY_PRE_RASTERIZATION_SHADERS_BIT_EXT`,
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`, or
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_OUTPUT_INTERFACE_BIT_EXT`,
    and an element of `VkPipelineLibraryCreateInfoKHR`::`pLibraries`
    includes one of the other flags, `renderPass` must be compatible
    with that used to create the library
  * 
    If `renderpass` is dlink:VK_NULL_HANDLE,
    [VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md)::`flags` includes at
    least one of and no more than two of
    `VK_GRAPHICS_PIPELINE_LIBRARY_PRE_RASTERIZATION_SHADERS_BIT_EXT`,
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`, or
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_OUTPUT_INTERFACE_BIT_EXT`,
    and an element of `VkPipelineLibraryCreateInfoKHR`::`pLibraries`
    includes one of the other flags, the value of `renderPass` used to
    create that library must also be dlink:VK_NULL_HANDLE
  * 
    If [VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md)::`flags` includes
    either
    `VK_GRAPHICS_PIPELINE_LIBRARY_PRE_RASTERIZATION_SHADERS_BIT_EXT` or
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`, and the
    other element is included in
    `VkPipelineLibraryCreateInfoKHR`::`pLibraries`, and
    `renderPass` is dlink:VK_NULL_HANDLE, the value of
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`viewMask` used by this
    pipeline and that specified by the library must be identical
  * 
    If `VK_GRAPHICS_PIPELINE_LIBRARY_PRE_RASTERIZATION_SHADERS_BIT_EXT`
    and `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT` are
    included in two elements of
    `VkPipelineLibraryCreateInfoKHR`::`pLibraries`, and
    `renderPass` was dlink:VK_NULL_HANDLE for both libraries, the value
    of [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`viewMask` set by each
    library must be identical
  * 
    If one element of `VkPipelineLibraryCreateInfoKHR`::`pLibraries`
    includes at least one of and no more than two of
    `VK_GRAPHICS_PIPELINE_LIBRARY_PRE_RASTERIZATION_SHADERS_BIT_EXT`,
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`, or
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_OUTPUT_INTERFACE_BIT_EXT`,
    and another element of
    `VkPipelineLibraryCreateInfoKHR`::`pLibraries` includes one of
    the other flags, the `renderPass` objects used to create each
    library must be compatible or all equal to dlink:VK_NULL_HANDLE
  * 
    If `renderPass` is not dlink:VK_NULL_HANDLE, the pipeline requires
    [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader),
    and the ``VK_EXT_extended_dynamic_state3`` extension is not enabled
    or any of the `VK_DYNAMIC_STATE_RASTERIZATION_SAMPLES_EXT`,
    `VK_DYNAMIC_STATE_SAMPLE_MASK_EXT`, or
    `VK_DYNAMIC_STATE_ALPHA_TO_COVERAGE_ENABLE_EXT` dynamic states is
    not set, or the [alphaToOne](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-alphaToOne) feature is enabled
    and `VK_DYNAMIC_STATE_ALPHA_TO_ONE_ENABLE_EXT` is not set,
    then `pMultisampleState` must be a valid pointer to a valid
    [VkPipelineMultisampleStateCreateInfo](VkPipelineMultisampleStateCreateInfo.md) structure
  * 
    If the pipeline requires [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader) with a fragment shader that either enables
    [sample shading](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-sampleshading) or decorates any variable in
    the `Input` storage class with `Sample`,
    and the ``VK_EXT_extended_dynamic_state3`` extension is not enabled
    or any of the `VK_DYNAMIC_STATE_RASTERIZATION_SAMPLES_EXT`,
    `VK_DYNAMIC_STATE_SAMPLE_MASK_EXT`, or
    `VK_DYNAMIC_STATE_ALPHA_TO_COVERAGE_ENABLE_EXT` dynamic states is
    not set, or the [alphaToOne](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-alphaToOne) feature is enabled
    and `VK_DYNAMIC_STATE_ALPHA_TO_ONE_ENABLE_EXT` is not set,
    then `pMultisampleState` must be a valid pointer to a valid
    [VkPipelineMultisampleStateCreateInfo](VkPipelineMultisampleStateCreateInfo.md) structure
  * 
    If [VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md)::`flags` includes
    either
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_OUTPUT_INTERFACE_BIT_EXT` or
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`,
    [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md) is included and
    [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md)::`customResolve` is
    `VK_TRUE`, and an element of
    `VkPipelineLibraryCreateInfoKHR`::`pLibraries` also includes
    either
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_OUTPUT_INTERFACE_BIT_EXT` or
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`, the library
    must also include [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md) and the
    [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md)::`customResolve` specified by the
    library must be `VK_TRUE`
  * 
    If [VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md)::`flags` includes
    either
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_OUTPUT_INTERFACE_BIT_EXT` or
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`,
    [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md) is not included or
    [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md)::`customResolve` is
    `VK_FALSE`, and an element of
    `VkPipelineLibraryCreateInfoKHR`::`pLibraries` also includes
    either
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_OUTPUT_INTERFACE_BIT_EXT` or
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`, either the
    library must not include [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md) or the
    [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md)::`customResolve` specified by the
    library must be `VK_FALSE`
  * 
    If one element of `VkPipelineLibraryCreateInfoKHR` includes either
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_OUTPUT_INTERFACE_BIT_EXT` or
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`,
    [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md) is included and
    [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md)::`customResolve` is
    `VK_TRUE`, and another element of
    `VkPipelineLibraryCreateInfoKHR`::`pLibraries` also includes
    either
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_OUTPUT_INTERFACE_BIT_EXT` or
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`, the other
    library must also include [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md) and the
    [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md)::`customResolve` specified by the
    library must be `VK_TRUE`
  * 
    If one element of `VkPipelineLibraryCreateInfoKHR` includes either
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_OUTPUT_INTERFACE_BIT_EXT` or
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`,
    [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md) is not included or
    [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md)::`customResolve` is
    `VK_FALSE`, and another element of
    `VkPipelineLibraryCreateInfoKHR`::`pLibraries` also includes
    either
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_OUTPUT_INTERFACE_BIT_EXT` or
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`, either the
    other library must not include [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md) or
    the [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md)::`customResolve` specified by
    the library must be `VK_FALSE`
  * 
    If [VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md)::`flags` includes
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT` with a
    `pMultisampleState` that was not `NULL`, and an element of
    `VkPipelineLibraryCreateInfoKHR`::`pLibraries` was created with
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_OUTPUT_INTERFACE_BIT_EXT`,
    `pMultisampleState` must be
    [identically defined](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#glossary-identically-defined) to that used to
    create the library
  * 
    If an element of `VkPipelineLibraryCreateInfoKHR`::`pLibraries`
    was created with
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT` with a
    `pMultisampleState` that was not `NULL`, and if
    [VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md)::`flags` includes
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_OUTPUT_INTERFACE_BIT_EXT`,
    `pMultisampleState` must be
    [identically defined](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#glossary-identically-defined) to that used to
    create the library
  * 
    If one element of `VkPipelineLibraryCreateInfoKHR`::`pLibraries`
    was created with
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT` with a
    `pMultisampleState` that was not `NULL`, and if a different element
    of `VkPipelineLibraryCreateInfoKHR`::`pLibraries` was created
    with
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_OUTPUT_INTERFACE_BIT_EXT`,
    the `pMultisampleState` used to create each library must be
    [identically defined](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#glossary-identically-defined)
  * 
    If one element of `VkPipelineLibraryCreateInfoKHR`::`pLibraries`
    was created with
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_OUTPUT_INTERFACE_BIT_EXT` and
    a value of `pMultisampleState`->sampleShadingEnable equal to
    `VK_TRUE`, and if a different element of
    `VkPipelineLibraryCreateInfoKHR`::`pLibraries` was created with
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`, the
    `pMultisampleState` used to create each library must be
    [identically defined](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#glossary-identically-defined)
  * 
    If [VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md)::`flags` includes
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_OUTPUT_INTERFACE_BIT_EXT`,
    `pMultisampleState`->sampleShadingEnable is `VK_TRUE`, and an
    element of `VkPipelineLibraryCreateInfoKHR`::`pLibraries` was
    created with `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`,
    `pMultisampleState` must be
    [identically defined](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#glossary-identically-defined) to that used to
    create the library
  * 
    If one element of `VkPipelineLibraryCreateInfoKHR`::`pLibraries`
    was created with
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_OUTPUT_INTERFACE_BIT_EXT` and
    a value of `pMultisampleState`->sampleShadingEnable equal to
    `VK_TRUE`, and if
    [VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md)::`flags` includes
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`,
    `pMultisampleState` must be
    [identically defined](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#glossary-identically-defined) to that used to
    create the library
  * 
    If [VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md)::`flags` includes
    only one of
    `VK_GRAPHICS_PIPELINE_LIBRARY_PRE_RASTERIZATION_SHADERS_BIT_EXT` or
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`, and an
    element of `VkPipelineLibraryCreateInfoKHR`::`pLibraries`
    includes the other flag, values specified in
    [VkPipelineFragmentShadingRateStateCreateInfoKHR](VkPipelineFragmentShadingRateStateCreateInfoKHR.md) for both this
    pipeline and that library must be identical
  * 
    If one element of `VkPipelineLibraryCreateInfoKHR`::`pLibraries`
    includes
    `VK_GRAPHICS_PIPELINE_LIBRARY_PRE_RASTERIZATION_SHADERS_BIT_EXT` and
    another element includes
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`, values
    specified in [VkPipelineFragmentShadingRateStateCreateInfoKHR](VkPipelineFragmentShadingRateStateCreateInfoKHR.md) for
    both this pipeline and that library must be identical
  * 
    If [VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md)::`flags` includes
    `VK_GRAPHICS_PIPELINE_LIBRARY_PRE_RASTERIZATION_SHADERS_BIT_EXT` or
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`,
    `pStages` must be a valid pointer to an array of `stageCount`
    valid [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md) structures
  * 
    If
    `VkPipelineCreateFlags2CreateInfoKHR`::`flags` does not include
    `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT`,
    [VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md)::`flags` includes
    `VK_GRAPHICS_PIPELINE_LIBRARY_PRE_RASTERIZATION_SHADERS_BIT_EXT` or
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`, `layout`
    must be a valid [VkPipelineLayout](VkPipelineLayout.md) handle
  * 
    If [VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md)::`flags` includes
    `VK_GRAPHICS_PIPELINE_LIBRARY_PRE_RASTERIZATION_SHADERS_BIT_EXT`,
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`, or
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_OUTPUT_INTERFACE_BIT_EXT`,
    and `renderPass` is not dlink:VK_NULL_HANDLE, `renderPass` must
    be a valid `VkRenderPass` handle
  * 
    If [VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md)::`flags` includes
    `VK_GRAPHICS_PIPELINE_LIBRARY_PRE_RASTERIZATION_SHADERS_BIT_EXT` or
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`,
    `stageCount` must be greater than `0`
  * 
    If [VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md)::`flags` is
    non-zero, if `flags` includes
    `VK_PIPELINE_CREATE_CAPTURE_INTERNAL_REPRESENTATIONS_BIT_KHR`, any
    libraries must have also been created with
    `VK_PIPELINE_CREATE_CAPTURE_INTERNAL_REPRESENTATIONS_BIT_KHR`
  * 
    If `VkPipelineLibraryCreateInfoKHR`::`pLibraries` includes more
    than one library, and any library was created with
    `VK_PIPELINE_CREATE_CAPTURE_INTERNAL_REPRESENTATIONS_BIT_KHR`, all
    libraries must have also been created with
    `VK_PIPELINE_CREATE_CAPTURE_INTERNAL_REPRESENTATIONS_BIT_KHR`
  * 
    If `VkPipelineLibraryCreateInfoKHR`::`pLibraries` includes at
    least one library,
    [VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md)::`flags` is non-zero,
    and any library was created with
    `VK_PIPELINE_CREATE_CAPTURE_INTERNAL_REPRESENTATIONS_BIT_KHR`,
    `flags` must include
    `VK_PIPELINE_CREATE_CAPTURE_INTERNAL_REPRESENTATIONS_BIT_KHR`
  * 
    If
    `VkPipelineCreateFlags2CreateInfoKHR`::`flags` does not include
    `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT`,
    the pipeline includes a [complete
    set of state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-complete), and there are no libraries included in
    `VkPipelineLibraryCreateInfoKHR`::`pLibraries`, then
    [VkPipelineLayout](VkPipelineLayout.md) must be a valid pipeline layout
  * 
    If
    `VkPipelineCreateFlags2CreateInfoKHR`::`flags` does not include
    `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT`,
    the pipeline includes a [complete
    set of state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-complete) specified entirely by libraries, and each library was
    created with a [VkPipelineLayout](VkPipelineLayout.md) created without
    `VK_PIPELINE_LAYOUT_CREATE_INDEPENDENT_SETS_BIT_EXT`, then
    `layout` must be [compatible](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-compatibility) with the
    layouts in those libraries
  * 
    If
    `VkPipelineCreateFlags2CreateInfoKHR`::`flags` does not include
    `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT`,
    `flags` includes
    `VK_PIPELINE_CREATE_LINK_TIME_OPTIMIZATION_BIT_EXT`, the pipeline
    includes a [complete set of
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-complete) specified entirely by libraries, and each library was created
    with a [VkPipelineLayout](VkPipelineLayout.md) created with
    `VK_PIPELINE_LAYOUT_CREATE_INDEPENDENT_SETS_BIT_EXT`, then
    `layout` must be [compatible](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-compatibility) with the
    union of the libraries' pipeline layouts other than the
    inclusion/exclusion of
    `VK_PIPELINE_LAYOUT_CREATE_INDEPENDENT_SETS_BIT_EXT`
  * 
    If
    `VkPipelineCreateFlags2CreateInfoKHR`::`flags` does not include
    `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT`,
    `flags` does not include
    `VK_PIPELINE_CREATE_LINK_TIME_OPTIMIZATION_BIT_EXT`, the pipeline
    includes a [complete set of
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-complete) specified entirely by libraries, and each library was created
    with a [VkPipelineLayout](VkPipelineLayout.md) created with
    `VK_PIPELINE_LAYOUT_CREATE_INDEPENDENT_SETS_BIT_EXT`, then
    `layout` must be [compatible](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-compatibility) with the
    union of the libraries' pipeline layouts
  * 
    If [`conservativePointAndLineRasterization`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-conservativePointAndLineRasterization) is not supported and the
    [effective rasterization input
    topology](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#drawing-rasterization-input-topology) is in line or point topology class, then
    [VkPipelineRasterizationConservativeStateCreateInfoEXT](VkPipelineRasterizationConservativeStateCreateInfoEXT.md)::`conservativeRasterizationMode`
    must be `VK_CONSERVATIVE_RASTERIZATION_MODE_DISABLED_EXT`
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) but not
    [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader),
    elements of `pStages` must not have `stage` set to
    `VK_SHADER_STAGE_FRAGMENT_BIT`
  * 
    If the pipeline requires [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader) but not
    [pre-rasterization shader
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), elements of `pStages` must not have `stage` set to a
    shader stage which participates in pre-rasterization
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), all elements of `pStages` must
    have a `stage` set to a shader stage which participates in
    [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader) or
    [pre-rasterization shader
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization)
  * 
    If the pipeline requires [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader) and/or
    [pre-rasterization shader
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), any value of `stage` must not be set in more than one
    element of `pStages`
  * 
    If the [`extendedDynamicState3TessellationDomainOrigin`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-extendedDynamicState3TessellationDomainOrigin) feature is not
    enabled, there must be no element of the `pDynamicStates` member of
    `pDynamicState` set to
    `VK_DYNAMIC_STATE_TESSELLATION_DOMAIN_ORIGIN_EXT`
  * 
    If the [`extendedDynamicState3DepthClampEnable`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-extendedDynamicState3DepthClampEnable) feature is not enabled,
    there must be no element of the `pDynamicStates` member of
    `pDynamicState` set to `VK_DYNAMIC_STATE_DEPTH_CLAMP_ENABLE_EXT`
  * 
    If the [`extendedDynamicState3PolygonMode`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-extendedDynamicState3PolygonMode) feature is not enabled, there
    must be no element of the `pDynamicStates` member of
    `pDynamicState` set to `VK_DYNAMIC_STATE_POLYGON_MODE_EXT`
  * 
    If the [`extendedDynamicState3RasterizationSamples`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-extendedDynamicState3RasterizationSamples) feature is not
    enabled, there must be no element of the `pDynamicStates` member of
    `pDynamicState` set to
    `VK_DYNAMIC_STATE_RASTERIZATION_SAMPLES_EXT`
  * 
    If the [`extendedDynamicState3SampleMask`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-extendedDynamicState3SampleMask) feature is not enabled, there
    must be no element of the `pDynamicStates` member of
    `pDynamicState` set to `VK_DYNAMIC_STATE_SAMPLE_MASK_EXT`
  * 
    If the [`extendedDynamicState3AlphaToCoverageEnable`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-extendedDynamicState3AlphaToCoverageEnable) feature is not
    enabled, there must be no element of the `pDynamicStates` member of
    `pDynamicState` set to
    `VK_DYNAMIC_STATE_ALPHA_TO_COVERAGE_ENABLE_EXT`
  * 
    If the [`extendedDynamicState3AlphaToOneEnable`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-extendedDynamicState3AlphaToOneEnable) feature is not enabled,
    there must be no element of the `pDynamicStates` member of
    `pDynamicState` set to
    `VK_DYNAMIC_STATE_ALPHA_TO_ONE_ENABLE_EXT`
  * 
    If the [`extendedDynamicState3LogicOpEnable`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-extendedDynamicState3LogicOpEnable) feature is not enabled, there
    must be no element of the `pDynamicStates` member of
    `pDynamicState` set to `VK_DYNAMIC_STATE_LOGIC_OP_ENABLE_EXT`
  * 
    If the [`extendedDynamicState3ColorBlendEnable`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-extendedDynamicState3ColorBlendEnable) feature is not enabled,
    there must be no element of the `pDynamicStates` member of
    `pDynamicState` set to `VK_DYNAMIC_STATE_COLOR_BLEND_ENABLE_EXT`
  * 
    If the [`extendedDynamicState3ColorBlendEquation`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-extendedDynamicState3ColorBlendEquation) feature is not enabled,
    there must be no element of the `pDynamicStates` member of
    `pDynamicState` set to
    `VK_DYNAMIC_STATE_COLOR_BLEND_EQUATION_EXT`
  * 
    If the [`extendedDynamicState3ColorWriteMask`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-extendedDynamicState3ColorWriteMask) feature is not enabled,
    there must be no element of the `pDynamicStates` member of
    `pDynamicState` set to `VK_DYNAMIC_STATE_COLOR_WRITE_MASK_EXT`
  * 
    If the [`extendedDynamicState3RasterizationStream`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-extendedDynamicState3RasterizationStream) feature is not enabled,
    there must be no element of the `pDynamicStates` member of
    `pDynamicState` set to
    `VK_DYNAMIC_STATE_RASTERIZATION_STREAM_EXT`
  * 
    If the [`extendedDynamicState3ConservativeRasterizationMode`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-extendedDynamicState3ConservativeRasterizationMode) feature is
    not enabled, there must be no element of the `pDynamicStates`
    member of `pDynamicState` set to
    `VK_DYNAMIC_STATE_CONSERVATIVE_RASTERIZATION_MODE_EXT`
  * 
    If the [`extendedDynamicState3ExtraPrimitiveOverestimationSize`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-extendedDynamicState3ExtraPrimitiveOverestimationSize) feature is
    not enabled, there must be no element of the `pDynamicStates`
    member of `pDynamicState` set to
    `VK_DYNAMIC_STATE_EXTRA_PRIMITIVE_OVERESTIMATION_SIZE_EXT`
  * 
    If the pipeline requires [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), `pDynamicState` includes
    `VK_DYNAMIC_STATE_CONSERVATIVE_RASTERIZATION_MODE_EXT`, and
    `pDynamicState` does not include
    `VK_DYNAMIC_STATE_EXTRA_PRIMITIVE_OVERESTIMATION_SIZE_EXT`,
    `pRasterizationState` must include a
    [VkPipelineRasterizationConservativeStateCreateInfoEXT](VkPipelineRasterizationConservativeStateCreateInfoEXT.md) in its
    `pNext` chain
  * 
    If the [`extendedDynamicState3DepthClipEnable`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-extendedDynamicState3DepthClipEnable) feature is not enabled,
    there must be no element of the `pDynamicStates` member of
    `pDynamicState` set to `VK_DYNAMIC_STATE_DEPTH_CLIP_ENABLE_EXT`
  * 
    If the [`extendedDynamicState3SampleLocationsEnable`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-extendedDynamicState3SampleLocationsEnable) feature is not
    enabled, there must be no element of the `pDynamicStates` member of
    `pDynamicState` set to
    `VK_DYNAMIC_STATE_SAMPLE_LOCATIONS_ENABLE_EXT`
  * 
    If the [`extendedDynamicState3ColorBlendAdvanced`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-extendedDynamicState3ColorBlendAdvanced) feature is not enabled,
    there must be no element of the `pDynamicStates` member of
    `pDynamicState` set to
    `VK_DYNAMIC_STATE_COLOR_BLEND_ADVANCED_EXT`
  * 
    If the [`extendedDynamicState3ProvokingVertexMode`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-extendedDynamicState3ProvokingVertexMode) feature is not enabled,
    there must be no element of the `pDynamicStates` member of
    `pDynamicState` set to
    `VK_DYNAMIC_STATE_PROVOKING_VERTEX_MODE_EXT`
  * 
    If the [`extendedDynamicState3LineRasterizationMode`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-extendedDynamicState3LineRasterizationMode) feature is not
    enabled, there must be no element of the `pDynamicStates` member of
    `pDynamicState` set to
    `VK_DYNAMIC_STATE_LINE_RASTERIZATION_MODE_EXT`
  * 
    If the [`extendedDynamicState3LineStippleEnable`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-extendedDynamicState3LineStippleEnable) feature is not enabled,
    there must be no element of the `pDynamicStates` member of
    `pDynamicState` set to
    `VK_DYNAMIC_STATE_LINE_STIPPLE_ENABLE_EXT`
  * 
    If the [`extendedDynamicState3DepthClipNegativeOneToOne`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-extendedDynamicState3DepthClipNegativeOneToOne) feature is not
    enabled, there must be no element of the `pDynamicStates` member of
    `pDynamicState` set to
    `VK_DYNAMIC_STATE_DEPTH_CLIP_NEGATIVE_ONE_TO_ONE_EXT`
  * 
    If the [`extendedDynamicState3ViewportWScalingEnable`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-extendedDynamicState3ViewportWScalingEnable) feature is not
    enabled, there must be no element of the `pDynamicStates` member of
    `pDynamicState` set to
    `VK_DYNAMIC_STATE_VIEWPORT_W_SCALING_ENABLE_NV`
  * 
    If the [`extendedDynamicState3ViewportSwizzle`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-extendedDynamicState3ViewportSwizzle) feature is not enabled,
    there must be no element of the `pDynamicStates` member of
    `pDynamicState` set to `VK_DYNAMIC_STATE_VIEWPORT_SWIZZLE_NV`
  * 
    If the [`extendedDynamicState3CoverageToColorEnable`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-extendedDynamicState3CoverageToColorEnable) feature is not
    enabled, there must be no element of the `pDynamicStates` member of
    `pDynamicState` set to
    `VK_DYNAMIC_STATE_COVERAGE_TO_COLOR_ENABLE_NV`
  * 
    If the [`extendedDynamicState3CoverageToColorLocation`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-extendedDynamicState3CoverageToColorLocation) feature is not
    enabled, there must be no element of the `pDynamicStates` member of
    `pDynamicState` set to
    `VK_DYNAMIC_STATE_COVERAGE_TO_COLOR_LOCATION_NV`
  * 
    If the [`extendedDynamicState3CoverageModulationMode`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-extendedDynamicState3CoverageModulationMode) feature is not
    enabled, there must be no element of the `pDynamicStates` member of
    `pDynamicState` set to
    `VK_DYNAMIC_STATE_COVERAGE_MODULATION_MODE_NV`
  * 
    If the [`extendedDynamicState3CoverageModulationTableEnable`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-extendedDynamicState3CoverageModulationTableEnable) feature is
    not enabled, there must be no element of the `pDynamicStates`
    member of `pDynamicState` set to
    `VK_DYNAMIC_STATE_COVERAGE_MODULATION_TABLE_ENABLE_NV`
  * 
    If the [`extendedDynamicState3CoverageModulationTable`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-extendedDynamicState3CoverageModulationTable) feature is not
    enabled, there must be no element of the `pDynamicStates` member of
    `pDynamicState` set to
    `VK_DYNAMIC_STATE_COVERAGE_MODULATION_TABLE_NV`
  * 
    If the [`extendedDynamicState3CoverageReductionMode`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-extendedDynamicState3CoverageReductionMode) feature is not
    enabled, there must be no element of the `pDynamicStates` member of
    `pDynamicState` set to
    `VK_DYNAMIC_STATE_COVERAGE_REDUCTION_MODE_NV`
  * 
    If the [`extendedDynamicState3RepresentativeFragmentTestEnable`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-extendedDynamicState3RepresentativeFragmentTestEnable) feature is
    not enabled, there must be no element of the `pDynamicStates`
    member of `pDynamicState` set to
    `VK_DYNAMIC_STATE_REPRESENTATIVE_FRAGMENT_TEST_ENABLE_NV`
  * 
    If the [`extendedDynamicState3ShadingRateImageEnable`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-extendedDynamicState3ShadingRateImageEnable) feature is not
    enabled, there must be no element of the `pDynamicStates` member of
    `pDynamicState` set to
    `VK_DYNAMIC_STATE_SHADING_RATE_IMAGE_ENABLE_NV`
  * 
    `flags` must not include
    `VK_PIPELINE_CREATE_RAY_TRACING_OPACITY_MICROMAP_BIT_KHR`
  * 
    If `flags` includes
    `VK_PIPELINE_CREATE_2_OPACITY_MICROMAP_DISALLOW_MIXED_SPECIAL_INDEX_BIT_KHR`,
    each element of `VkPipelineLibraryCreateInfoKHR`::`pLibraries`
    must have been created with the
    `VK_PIPELINE_CREATE_2_OPACITY_MICROMAP_DISALLOW_MIXED_SPECIAL_INDEX_BIT_KHR`
    bit set
  * 
    If the
    [`VkPhysicalDeviceOpacityMicromapFeaturesKHR`::`micromap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-micromap)
    feature is not enabled, `flags` must not include
    `VK_PIPELINE_CREATE_2_OPACITY_MICROMAP_DISALLOW_MIXED_SPECIAL_INDEX_BIT_KHR`
  * 
    `flags` must not include
    `VK_PIPELINE_CREATE_RAY_TRACING_DISPLACEMENT_MICROMAP_BIT_NV`
  * 
    If the [`multiviewPerViewViewports`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-multiviewPerViewViewports) feature is enabled, `renderpass`
    is not dlink:VK_NULL_HANDLE, the pipeline requires
    [pre-rasterization shader
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), and no element of the `pDynamicStates` member of
    `pDynamicState` is `VK_DYNAMIC_STATE_VIEWPORT_WITH_COUNT`, then
    the index of the most significant bit in each element of
    [VkRenderPassMultiviewCreateInfo](VkRenderPassMultiviewCreateInfo.md)::`pViewMasks` must be less
    than `pViewportState`->viewportCount
  * 
    If the [`multiviewPerViewViewports`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-multiviewPerViewViewports) feature is enabled, `renderpass`
    is not dlink:VK_NULL_HANDLE, the pipeline requires
    [pre-rasterization shader
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), and no element of the `pDynamicStates` member of
    `pDynamicState` is `VK_DYNAMIC_STATE_SCISSOR_WITH_COUNT`, then
    the index of the most significant bit in each element of
    [VkRenderPassMultiviewCreateInfo](VkRenderPassMultiviewCreateInfo.md)::`pViewMasks` must be less
    than `pViewportState`->scissorCount
  * 
    If the [`multiviewPerViewViewports`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-multiviewPerViewViewports) feature is enabled, `renderpass`
    is dlink:VK_NULL_HANDLE, the pipeline requires
    [pre-rasterization shader
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), and no element of the `pDynamicStates` member of
    `pDynamicState` is `VK_DYNAMIC_STATE_VIEWPORT_WITH_COUNT`, then
    the index of the most significant bit in
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`viewMask` must be less than
    `pViewportState`->viewportCount
  * 
    If the [`multiviewPerViewViewports`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-multiviewPerViewViewports) feature is enabled, `renderpass`
    is dlink:VK_NULL_HANDLE, the pipeline requires
    [pre-rasterization shader
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), and no element of the `pDynamicStates` member of
    `pDynamicState` is `VK_DYNAMIC_STATE_SCISSOR_WITH_COUNT`, then
    the index of the most significant bit in
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`viewMask` must be less than
    `pViewportState`->scissorCount
  * 
    If `pStages` includes a fragment shader stage,
    `VK_DYNAMIC_STATE_DEPTH_WRITE_ENABLE` is not set in
    [VkPipelineDynamicStateCreateInfo](VkPipelineDynamicStateCreateInfo.md)::`pDynamicStates`, and the
    fragment shader declares the `EarlyFragmentTests` execution mode and
    uses `OpDepthAttachmentReadEXT`, the `depthWriteEnable` member of
    [VkPipelineDepthStencilStateCreateInfo](VkPipelineDepthStencilStateCreateInfo.md) must be `VK_FALSE`
  * 
    If `pStages` includes a fragment shader stage,
    `VK_DYNAMIC_STATE_STENCIL_WRITE_MASK` is not set in
    [VkPipelineDynamicStateCreateInfo](VkPipelineDynamicStateCreateInfo.md)::`pDynamicStates`, and the
    fragment shader declares the `EarlyFragmentTests` execution mode and
    uses `OpStencilAttachmentReadEXT`, the value of
    [VkStencilOpState](VkStencilOpState.md)::`writeMask` for both `front` and
    `back` in [VkPipelineDepthStencilStateCreateInfo](VkPipelineDepthStencilStateCreateInfo.md) must be `0`
  * 
    If [VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md)::`flags` includes
    `VK_GRAPHICS_PIPELINE_LIBRARY_VERTEX_INPUT_INTERFACE_BIT_EXT`,
    [pre-rasterization shader
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) is specified either in a library or by the inclusion of
    `VK_GRAPHICS_PIPELINE_LIBRARY_PRE_RASTERIZATION_SHADERS_BIT_EXT`,
    and that state includes a vertex shader stage in `pStages`, the
    pipeline must define [vertex
    input state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-vertex-input)
  * 
    If [VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md)::`flags` includes
    `VK_GRAPHICS_PIPELINE_LIBRARY_VERTEX_INPUT_INTERFACE_BIT_EXT`, and
    [pre-rasterization shader
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) is not specified, the pipeline must define
    [vertex input state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-vertex-input)
  * 
    If `flags` does not include
    `VK_PIPELINE_CREATE_LIBRARY_BIT_KHR`,
    [pre-rasterization shader
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) is specified either in a library or by the inclusion of
    `VK_GRAPHICS_PIPELINE_LIBRARY_PRE_RASTERIZATION_SHADERS_BIT_EXT`,
    and that state includes a vertex shader stage in `pStages`, the
    pipeline must either define [vertex input state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-vertex-input) or include that state in a linked pipeline library
  * 
    If [VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md)::`flags` includes
    `VK_GRAPHICS_PIPELINE_LIBRARY_PRE_RASTERIZATION_SHADERS_BIT_EXT` the
    pipeline must define [pre-rasterization shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization)
  * 
    If `flags` does not include
    `VK_PIPELINE_CREATE_LIBRARY_BIT_KHR`, the pipeline must either
    define [pre-rasterization
    shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) or include that state in a linked pipeline library
  * 
    If [VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md)::`flags` includes
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`,
    [pre-rasterization shader
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) is specified either in a library or by the inclusion of
    `VK_GRAPHICS_PIPELINE_LIBRARY_PRE_RASTERIZATION_SHADERS_BIT_EXT`,
    and that state
    either includes `VK_DYNAMIC_STATE_RASTERIZER_DISCARD_ENABLE` or
    has `pRasterizationState`->rasterizerDiscardEnable set to
    `VK_FALSE`, the pipeline must define
    [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader)
  * 
    If [VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md)::`flags` includes
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_SHADER_BIT_EXT`, and
    [pre-rasterization shader
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) is not specified, the pipeline must define
    [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader)
  * 
    If [VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md)::`flags` includes
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_OUTPUT_INTERFACE_BIT_EXT`,
    [pre-rasterization shader
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) is specified either in a library or by the inclusion of
    `VK_GRAPHICS_PIPELINE_LIBRARY_PRE_RASTERIZATION_SHADERS_BIT_EXT`,
    and that state
    either includes `VK_DYNAMIC_STATE_RASTERIZER_DISCARD_ENABLE` or
    has `pRasterizationState`->rasterizerDiscardEnable set to
    `VK_FALSE`, the pipeline must define
    [fragment output interface
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output)
  * 
    If [VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md)::`flags` includes
    `VK_GRAPHICS_PIPELINE_LIBRARY_FRAGMENT_OUTPUT_INTERFACE_BIT_EXT`,
    and [pre-rasterization
    shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) is not specified, the pipeline must define
    [fragment output interface
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output)
  * 
    If `flags` does not include
    `VK_PIPELINE_CREATE_LIBRARY_BIT_KHR`,
    [pre-rasterization shader
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) is specified either in a library or by the inclusion of
    `VK_GRAPHICS_PIPELINE_LIBRARY_PRE_RASTERIZATION_SHADERS_BIT_EXT`,
    and that state
    either includes `VK_DYNAMIC_STATE_RASTERIZER_DISCARD_ENABLE` or
    has `pRasterizationState`->rasterizerDiscardEnable set to
    `VK_FALSE`, the pipeline must define
    [fragment output interface
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output) and [fragment
    shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader) or include those states in linked pipeline libraries
  * 
    If
    `pDynamicState`->pDynamicStates does not include
    `VK_DYNAMIC_STATE_COLOR_WRITE_MASK_EXT`, and
    the format of any color attachment is
    `VK_FORMAT_E5B9G9R9_UFLOAT_PACK32`, the `colorWriteMask` member
    of the corresponding element of `pColorBlendState`->pAttachments
    must either include all of `VK_COLOR_COMPONENT_R_BIT`,
    `VK_COLOR_COMPONENT_G_BIT`, `VK_COLOR_COMPONENT_B_BIT`, and
    `VK_COLOR_COMPONENT_A_BIT`, or none of them
  * 
    If the [`externalFormatResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-externalFormatResolve)
    feature is enabled, the pipeline requires
    [fragment output interface
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), `renderPass` is dlink:VK_NULL_HANDLE, and
    [VkExternalFormatANDROID](VkExternalFormatANDROID.md)::`externalFormat` is not `0`,
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`viewMask` must be `0`
  * 
    If the [`externalFormatResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-externalFormatResolve)
    feature is enabled, the pipeline requires
    [fragment output interface
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), `renderPass` is dlink:VK_NULL_HANDLE,
    [VkExternalFormatANDROID](VkExternalFormatANDROID.md)::`externalFormat` is not `0`, and
    `rasterizationSamples` is not dynamic,
    [VkPipelineMultisampleStateCreateInfo](VkPipelineMultisampleStateCreateInfo.md)::`rasterizationSamples`
    must be `1`
  * 
    If the [`externalFormatResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-externalFormatResolve)
    feature is enabled, the pipeline requires
    [fragment output interface
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), `renderPass` is dlink:VK_NULL_HANDLE, and
    [VkExternalFormatANDROID](VkExternalFormatANDROID.md)::`externalFormat` is not `0`, and
    `blendEnable` is not dynamic, the `blendEnable` member of each
    element of `pColorBlendState`->pAttachments must be `VK_FALSE`
  * 
    If the [`externalFormatResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-externalFormatResolve)
    feature is enabled, the pipeline requires
    [fragment output interface
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), `renderPass` is dlink:VK_NULL_HANDLE, and
    [VkExternalFormatANDROID](VkExternalFormatANDROID.md)::`externalFormat` is not `0`, and
    `pDynamicState`->pDynamicStates does not include
    `VK_DYNAMIC_STATE_FRAGMENT_SHADING_RATE_KHR`,
    [VkPipelineFragmentShadingRateStateCreateInfoKHR](VkPipelineFragmentShadingRateStateCreateInfoKHR.md)::`fragmentSize`.width
    must be `1`
  * 
    If the [`externalFormatResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-externalFormatResolve)
    feature is enabled, the pipeline requires
    [fragment output interface
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), `renderPass` is dlink:VK_NULL_HANDLE, and
    [VkExternalFormatANDROID](VkExternalFormatANDROID.md)::`externalFormat` is not `0`, and
    `pDynamicState`->pDynamicStates does not include
    `VK_DYNAMIC_STATE_FRAGMENT_SHADING_RATE_KHR`,
    [VkPipelineFragmentShadingRateStateCreateInfoKHR](VkPipelineFragmentShadingRateStateCreateInfoKHR.md)::`fragmentSize`.height
    must be `1`
  * 
    If the [`externalFormatResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-externalFormatResolve)
    feature is enabled, the pipeline requires
    [pre-rasterization shader
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) and [fragment
    output interface state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), `renderPass` is dlink:VK_NULL_HANDLE, and
    [VkExternalFormatANDROID](VkExternalFormatANDROID.md)::`externalFormat` is not `0`, the last
    [pre-rasterization shader
    stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) must not statically use a variable with the
    `PrimitiveShadingRateKHR` built-in
  * 
    If the [`externalFormatResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-externalFormatResolve)
    feature is enabled, the pipeline requires
    [fragment output interface
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), `renderPass` is dlink:VK_NULL_HANDLE, and
    [VkExternalFormatANDROID](VkExternalFormatANDROID.md)::`externalFormat` is not `0`,
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`colorAttachmentCount` must be
    `1`
  * 
    If the [`externalFormatResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-externalFormatResolve)
    feature is enabled, the pipeline requires
    [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader)
    and [fragment output
    interface state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), `renderPass` is dlink:VK_NULL_HANDLE, and
    [VkExternalFormatANDROID](VkExternalFormatANDROID.md)::`externalFormat` is not `0`, the
    fragment shader must not declare the `DepthReplacing` or
    `StencilRefReplacingEXT` execution modes
  * 
    If the [`externalFormatResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-externalFormatResolve)
    feature is enabled, the pipeline requires
    [fragment output interface
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), `renderPass` is not dlink:VK_NULL_HANDLE, `subpass`
    includes an external format resolve attachment, and
    `rasterizationSamples` is not dynamic,
    [VkPipelineMultisampleStateCreateInfo](VkPipelineMultisampleStateCreateInfo.md)::`rasterizationSamples`
    must be `VK_SAMPLE_COUNT_1_BIT`
  * 
    If the [`externalFormatResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-externalFormatResolve)
    feature is enabled, the pipeline requires
    [fragment output interface
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), `renderPass` is not dlink:VK_NULL_HANDLE, `subpass`
    includes an external format resolve attachment, and `blendEnable` is
    not dynamic, the `blendEnable` member of each element of
    `pColorBlendState`->pAttachments must be `VK_FALSE`
  * 
    If the [`externalFormatResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-externalFormatResolve)
    feature is enabled, the pipeline requires
    [fragment output interface
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), `renderPass` is not dlink:VK_NULL_HANDLE, `subpass`
    includes an external format resolve attachment, and
    `pDynamicState`->pDynamicStates does not include
    `VK_DYNAMIC_STATE_FRAGMENT_SHADING_RATE_KHR`,
    [VkPipelineFragmentShadingRateStateCreateInfoKHR](VkPipelineFragmentShadingRateStateCreateInfoKHR.md)::`fragmentSize`.width
    must be `1`
  * 
    If the [`externalFormatResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-externalFormatResolve)
    feature is enabled, the pipeline requires
    [fragment output interface
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), `renderPass` is not dlink:VK_NULL_HANDLE, `subpass`
    includes an external format resolve attachment, and
    `pDynamicState`->pDynamicStates does not include
    `VK_DYNAMIC_STATE_FRAGMENT_SHADING_RATE_KHR`,
    [VkPipelineFragmentShadingRateStateCreateInfoKHR](VkPipelineFragmentShadingRateStateCreateInfoKHR.md)::`fragmentSize`.height
    must be `1`
  * 
    If the [`externalFormatResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-externalFormatResolve)
    feature is enabled, the pipeline requires
    [pre-rasterization shader
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) and [fragment
    output interface state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), `renderPass` is not dlink:VK_NULL_HANDLE,
    and `subpass` includes an external format resolve attachment, the
    last [pre-rasterization
    shader stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) must not statically use a variable with the
    `PrimitiveShadingRateKHR` built-in
  * 
    If the pipeline is being created with
    [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader)
    and [fragment output
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), the value of `renderPass` is dlink:VK_NULL_HANDLE, and
    [VkRenderingInputAttachmentIndexInfo](VkRenderingInputAttachmentIndexInfo.md) is included,
    [VkRenderingInputAttachmentIndexInfo](VkRenderingInputAttachmentIndexInfo.md)::`colorAttachmentCount`
    must be equal to
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`colorAttachmentCount`
  * 
    If the pipeline is being created with
    [fragment shader state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-shader)
    and [fragment output
    state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output), the value of `renderPass` is dlink:VK_NULL_HANDLE, and
    [VkRenderingInputAttachmentIndexInfo](VkRenderingInputAttachmentIndexInfo.md) is not included, the fragment
    shader must not contain any input attachments with a
    `InputAttachmentIndex` greater than or equal to
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`colorAttachmentCount`
  * 
    If the pipeline is being created with
    [fragment output state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-fragment-output),
    and the value of `renderPass` is dlink:VK_NULL_HANDLE,
    [VkRenderingAttachmentLocationInfo](VkRenderingAttachmentLocationInfo.md)::`colorAttachmentCount`
    must be equal to
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`colorAttachmentCount`
  * 
    If `VkPipelineCreateFlags2CreateInfoKHR`::`flags` includes
    `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT`, all libraries linked
    to this pipeline must also have that flag set
  * 
    If `VkPipelineCreateFlags2CreateInfoKHR`::`flags` does not
    include `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT`, all
    libraries linked to this pipeline must also not have that flag set
  * 
    If `flags` includes
    `VK_PIPELINE_CREATE_DESCRIPTOR_BUFFER_BIT_EXT`, all libraries linked
    to this pipeline must also have that flag set
  * 
    If `flags` does not include
    `VK_PIPELINE_CREATE_DESCRIPTOR_BUFFER_BIT_EXT`, all libraries linked
    to this pipeline must also not have that flag set
  * 
    If `flags` includes
    `VK_PIPELINE_CREATE_NO_PROTECTED_ACCESS_BIT`, all libraries linked
    to this pipeline must also have that flag set
  * 
    If `flags` does not include
    `VK_PIPELINE_CREATE_NO_PROTECTED_ACCESS_BIT`, all libraries linked
    to this pipeline must also not have that flag set
  * 
    If `flags` includes
    `VK_PIPELINE_CREATE_PROTECTED_ACCESS_ONLY_BIT`, all libraries linked
    to this pipeline must also have that flag set
  * 
    If `flags` does not include
    `VK_PIPELINE_CREATE_PROTECTED_ACCESS_ONLY_BIT`, all libraries linked
    to this pipeline must also not have that flag set

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_GRAPHICS_PIPELINE_CREATE_INFO`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkAttachmentSampleCountInfoAMD](VkAttachmentSampleCountInfoAMD.md), [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md), [VkExternalFormatANDROID](VkExternalFormatANDROID.md), [VkExternalFormatOHOS](VkExternalFormatOHOS.md), [VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md), [VkGraphicsPipelineShaderGroupsCreateInfoNV](VkGraphicsPipelineShaderGroupsCreateInfoNV.md), [VkMultiviewPerViewAttributesInfoNVX](VkMultiviewPerViewAttributesInfoNVX.md), [VkPipelineBinaryInfoKHR](VkPipelineBinaryInfoKHR.md), `VkPipelineCompilerControlCreateInfoAMD`, [VkPipelineCreateFlags2CreateInfo](VkPipelineCreateFlags2CreateInfo.md), [VkPipelineCreationFeedbackCreateInfo](VkPipelineCreationFeedbackCreateInfo.md), [VkPipelineDiscardRectangleStateCreateInfoEXT](VkPipelineDiscardRectangleStateCreateInfoEXT.md), `VkPipelineFragmentDensityMapLayeredCreateInfoVALVE`, [VkPipelineFragmentShadingRateEnumStateCreateInfoNV](VkPipelineFragmentShadingRateEnumStateCreateInfoNV.md), [VkPipelineFragmentShadingRateStateCreateInfoKHR](VkPipelineFragmentShadingRateStateCreateInfoKHR.md), `VkPipelineLibraryCreateInfoKHR`, [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md), [VkPipelineRepresentativeFragmentTestStateCreateInfoNV](VkPipelineRepresentativeFragmentTestStateCreateInfoNV.md), [VkPipelineRobustnessCreateInfo](VkPipelineRobustnessCreateInfo.md), [VkRenderingAttachmentLocationInfo](VkRenderingAttachmentLocationInfo.md), [VkRenderingInputAttachmentIndexInfo](VkRenderingInputAttachmentIndexInfo.md), or [VkValidationFeaturesEXT](VkValidationFeaturesEXT.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `pDynamicState` is not `NULL`, `pDynamicState` must be a valid pointer to a valid [VkPipelineDynamicStateCreateInfo](VkPipelineDynamicStateCreateInfo.md) structure
*  Each of `basePipelineHandle`, `layout`, and `renderPass` that are valid handles of non-ignored parameters must have been created, allocated, or retrieved from the same `VkDevice`

### Structure Chaining
Extends the structure::
  * `VkPipelineCreateInfoKHR`

## See Also

reflink:VK_VERSION_1_0, `VkPipeline`, [VkPipelineColorBlendStateCreateInfo](VkPipelineColorBlendStateCreateInfo.md), tlink:VkPipelineCreateFlags, [VkPipelineDepthStencilStateCreateInfo](VkPipelineDepthStencilStateCreateInfo.md), [VkPipelineDynamicStateCreateInfo](VkPipelineDynamicStateCreateInfo.md), [VkPipelineInputAssemblyStateCreateInfo](VkPipelineInputAssemblyStateCreateInfo.md), [VkPipelineLayout](VkPipelineLayout.md), [VkPipelineMultisampleStateCreateInfo](VkPipelineMultisampleStateCreateInfo.md), [VkPipelineRasterizationStateCreateInfo](VkPipelineRasterizationStateCreateInfo.md), [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md), `VkPipelineTessellationStateCreateInfo`, [VkPipelineVertexInputStateCreateInfo](VkPipelineVertexInputStateCreateInfo.md), [VkPipelineViewportStateCreateInfo](VkPipelineViewportStateCreateInfo.md), `VkRenderPass`, [VkStructureType](VkStructureType.md), [vkCreateGraphicsPipelines](vkCreateGraphicsPipelines.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkGraphicsPipelineCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkApplicationInfo](VkApplicationInfo.md), [VkAttachmentSampleCountInfoAMD](VkAttachmentSampleCountInfoAMD.md), [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md), [VkExternalFormatANDROID](VkExternalFormatANDROID.md), [VkExternalFormatOHOS](VkExternalFormatOHOS.md), [VkFormat](VkFormat.md), [VkFragmentShadingRateCombinerOpKHR](VkFragmentShadingRateCombinerOpKHR.md), [VkFragmentShadingRateNV](VkFragmentShadingRateNV.md), [VkGraphicsPipelineLibraryCreateInfoEXT](VkGraphicsPipelineLibraryCreateInfoEXT.md), [VkGraphicsPipelineShaderGroupsCreateInfoNV](VkGraphicsPipelineShaderGroupsCreateInfoNV.md), [VkMultisampledRenderToSingleSampledInfoEXT](VkMultisampledRenderToSingleSampledInfoEXT.md), [VkMultiviewPerViewAttributesInfoNVX](VkMultiviewPerViewAttributesInfoNVX.md), [VkPhysicalDeviceDeviceGeneratedCommandsFeaturesEXT](VkPhysicalDeviceDeviceGeneratedCommandsFeaturesEXT.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkPhysicalDeviceProperties](VkPhysicalDeviceProperties.md), [VkPipelineBinaryInfoKHR](VkPipelineBinaryInfoKHR.md), [VkPipelineColorBlendStateCreateInfo](VkPipelineColorBlendStateCreateInfo.md), [VkPipelineCoverageReductionStateCreateInfoNV](VkPipelineCoverageReductionStateCreateInfoNV.md), [VkPipelineCreateFlagBits](VkPipelineCreateFlagBits.md), [VkPipelineCreateFlags2CreateInfo](VkPipelineCreateFlags2CreateInfo.md), [VkPipelineCreationFeedbackCreateInfo](VkPipelineCreationFeedbackCreateInfo.md), [VkPipelineDepthStencilStateCreateInfo](VkPipelineDepthStencilStateCreateInfo.md), [VkPipelineDiscardRectangleStateCreateInfoEXT](VkPipelineDiscardRectangleStateCreateInfoEXT.md), [VkPipelineDynamicStateCreateInfo](VkPipelineDynamicStateCreateInfo.md), [VkPipelineFragmentShadingRateEnumStateCreateInfoNV](VkPipelineFragmentShadingRateEnumStateCreateInfoNV.md), [VkPipelineFragmentShadingRateStateCreateInfoKHR](VkPipelineFragmentShadingRateStateCreateInfoKHR.md), [VkPipelineInputAssemblyStateCreateInfo](VkPipelineInputAssemblyStateCreateInfo.md), [VkPipelineLayout](VkPipelineLayout.md), [VkPipelineMultisampleStateCreateInfo](VkPipelineMultisampleStateCreateInfo.md), [VkPipelineRasterizationConservativeStateCreateInfoEXT](VkPipelineRasterizationConservativeStateCreateInfoEXT.md).
