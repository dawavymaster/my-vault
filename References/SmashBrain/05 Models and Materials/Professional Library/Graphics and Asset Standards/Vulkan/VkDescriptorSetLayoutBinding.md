---
title: "VkDescriptorSetLayoutBinding"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc"
license: "CC-BY-4.0"
---

# VkDescriptorSetLayoutBinding

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDescriptorSetLayoutBinding - Structure specifying a descriptor set layout binding

## C Specification

The `VkDescriptorSetLayoutBinding` structure is defined as:

```c
typedef struct VkDescriptorSetLayoutBinding {
    uint32_t              binding;
    VkDescriptorType      descriptorType;
    uint32_t              descriptorCount;
    VkShaderStageFlags    stageFlags;
    const VkSampler*      pImmutableSamplers;
} VkDescriptorSetLayoutBinding;
```

## Members

  * `binding` is the binding number of this entry and corresponds to a
    resource of the same binding number in the shader stages.
  * `descriptorType` is a [VkDescriptorType](VkDescriptorType.md) specifying which type
    of resource descriptors are used for this binding.
  * `descriptorCount` is the number of descriptors contained in the
    binding, accessed in a shader as an
    array, except if `descriptorType` is
    `VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK` in which case
    `descriptorCount` is the size in bytes of the inline uniform block.
    If `descriptorCount` is zero this binding entry is reserved and the
    resource must not be accessed from any stage via this binding within
    any pipeline using the set layout.
  * `stageFlags` member is a bitmask of [VkShaderStageFlagBits](VkShaderStageFlagBits.md)
    specifying which pipeline shader stages can access a resource for this
    binding.
    `VK_SHADER_STAGE_ALL` is a shorthand specifying that all defined
    shader stages, including any additional stages defined by extensions,
    can access the resource.
If a shader stage is not included in `stageFlags`, then a resource must
not be accessed from that stage via this binding within any pipeline using
the set layout.
Other than input attachments which are limited to the fragment shader, there
are no limitations on what combinations of stages can use a descriptor
binding, and in particular a binding can be used by both graphics stages
and the compute stage.
  * `pImmutableSamplers` affects initialization of samplers.
    If `descriptorType` specifies a `VK_DESCRIPTOR_TYPE_SAMPLER` or
    `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER` type descriptor, then
    `pImmutableSamplers` can be used to initialize a set of _immutable
    samplers_.
    Immutable samplers are permanently bound into the set layout and must
    not be changed; updating a `VK_DESCRIPTOR_TYPE_SAMPLER` descriptor
    with immutable samplers is not allowed and updates to a
    `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER` descriptor with
    immutable samplers do not modify the samplers (the image views are
    updated, but the sampler updates are ignored).
    If `pImmutableSamplers` is not `NULL`, then it is a pointer to an
    array of sampler handles that will be copied into the set layout and
    used for the corresponding binding.
    Only the sampler handles are copied; the sampler objects must not be
    destroyed before the final use of the set layout and any descriptor
    pools and sets created using it.
    If `pImmutableSamplers` is `NULL`, then the sampler slots are
    dynamic and sampler handles must be bound into descriptor sets using
    this layout.
    If `descriptorType` is not one of these descriptor types, then
    `pImmutableSamplers` is ignored.

## Description

The above layout definition allows the descriptor bindings to be specified
sparsely such that not all binding numbers between 0 and the maximum binding
number need to be specified in the `pBindings` array.
Bindings that are not specified have a `descriptorCount` and
`stageFlags` of zero, and the value of `descriptorType` is
undefined:.
However, all binding numbers between 0 and the maximum binding number in the
[VkDescriptorSetLayoutCreateInfo](VkDescriptorSetLayoutCreateInfo.md)::`pBindings` array may consume
memory in the descriptor set layout even if not all descriptor bindings are
used, though it should not consume additional memory from the descriptor
pool.

**NOTE**
The maximum binding number specified should be as compact as possible to
avoid wasted memory.

### Valid Usage
  * 
    If `descriptorType` is `VK_DESCRIPTOR_TYPE_SAMPLER` or
    `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER`, and
    `descriptorCount` is not `0` and `pImmutableSamplers` is not
    `NULL`, `pImmutableSamplers` must be a valid pointer to an array of
    `descriptorCount` valid `VkSampler` handles
  * 
    If `descriptorType` is
    `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER`, and
    `descriptorCount` is not `0` and `pImmutableSamplers` is not
    `NULL`, either each element of `pImmutableSamplers` must be a
    `VkSampler` that enables [sampler {YCbCr}
    conversion](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#samplers-YCbCr-conversion) or none of them enable sampler {YCbCr} conversion
  * 
    If `descriptorType` is `VK_DESCRIPTOR_TYPE_SAMPLER`, each
    element of `pImmutableSamplers` must not be a `VkSampler`
    object that enables [sampler {YCbCr}
    conversion](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#samplers-YCbCr-conversion)
  * 
    If the [`inlineUniformBlock`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-inlineUniformBlock) feature
    is not enabled, `descriptorType` must not be
    `VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK`
  * 
    If `descriptorType` is `VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK`
    then `descriptorCount` must be a multiple of `4`
  * 
    If `descriptorType` is `VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK`
    and [VkDescriptorSetLayoutCreateInfo](VkDescriptorSetLayoutCreateInfo.md)::`flags` does not contain
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_DESCRIPTOR_BUFFER_BIT_EXT`
    then `descriptorCount` must be less than or equal to
    [VkPhysicalDeviceInlineUniformBlockProperties](VkPhysicalDeviceInlineUniformBlockProperties.md)::`maxInlineUniformBlockSize`
  * 
    If [VkDescriptorSetLayoutCreateInfo](VkDescriptorSetLayoutCreateInfo.md)::`flags` contains
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_EMBEDDED_IMMUTABLE_SAMPLERS_BIT_EXT`,
    `descriptorType` must be `VK_DESCRIPTOR_TYPE_SAMPLER`
  * 
    If [VkDescriptorSetLayoutCreateInfo](VkDescriptorSetLayoutCreateInfo.md)::`flags` contains
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_EMBEDDED_IMMUTABLE_SAMPLERS_BIT_EXT`,
    `descriptorCount` must be less than or equal to `1`
  * 
    If [VkDescriptorSetLayoutCreateInfo](VkDescriptorSetLayoutCreateInfo.md)::`flags` contains
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_EMBEDDED_IMMUTABLE_SAMPLERS_BIT_EXT`,
    and `descriptorCount` is equal to `1`, `pImmutableSamplers`
    must not be `NULL`
  * 
    If `descriptorCount` is not `0`, `stageFlags` must be
    `VK_SHADER_STAGE_ALL` or a valid combination of other
    [VkShaderStageFlagBits](VkShaderStageFlagBits.md) values
  * 
    If `descriptorType` is `VK_DESCRIPTOR_TYPE_INPUT_ATTACHMENT` and
    `descriptorCount` is not `0`, then `stageFlags` must be `0` or
    `VK_SHADER_STAGE_FRAGMENT_BIT`
  * 
    The sampler objects indicated by `pImmutableSamplers` must not have
    a `borderColor` with one of the values
    `VK_BORDER_COLOR_FLOAT_CUSTOM_EXT` or
    `VK_BORDER_COLOR_INT_CUSTOM_EXT`
  * 
    If `descriptorType` is `VK_DESCRIPTOR_TYPE_MUTABLE_EXT`, then
    `pImmutableSamplers` must be `NULL`
  * 
    If [VkDescriptorSetLayoutCreateInfo](VkDescriptorSetLayoutCreateInfo.md)::`flags` contains
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_PER_STAGE_BIT_NV`, and
    `descriptorCount` is not `0`, then `stageFlags` must be 0 or a
    valid combination of `VK_SHADER_STAGE_VERTEX_BIT`,
    `VK_SHADER_STAGE_TESSELLATION_CONTROL_BIT`,
    `VK_SHADER_STAGE_TESSELLATION_EVALUATION_BIT`,
    `VK_SHADER_STAGE_GEOMETRY_BIT`, `VK_SHADER_STAGE_FRAGMENT_BIT`
    and `VK_SHADER_STAGE_COMPUTE_BIT` values

### Valid Usage (Implicit)
*  `descriptorType` must be a valid [VkDescriptorType](VkDescriptorType.md) value

## See Also

reflink:VK_VERSION_1_0, [VkDescriptorSetLayoutCreateInfo](VkDescriptorSetLayoutCreateInfo.md), [VkDescriptorType](VkDescriptorType.md), `VkSampler`, tlink:VkShaderStageFlags

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDescriptorSetLayoutBinding).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDescriptorSetLayoutCreateInfo](VkDescriptorSetLayoutCreateInfo.md), [VkDescriptorType](VkDescriptorType.md), [VkPhysicalDeviceInlineUniformBlockProperties](VkPhysicalDeviceInlineUniformBlockProperties.md), [VkShaderStageFlagBits](VkShaderStageFlagBits.md).
