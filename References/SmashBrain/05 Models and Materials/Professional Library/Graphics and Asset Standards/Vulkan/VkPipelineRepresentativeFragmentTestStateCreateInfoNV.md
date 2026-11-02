---
title: "VkPipelineRepresentativeFragmentTestStateCreateInfoNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fragops.adoc"
license: "CC-BY-4.0"
---

# VkPipelineRepresentativeFragmentTestStateCreateInfoNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fragops.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPipelineRepresentativeFragmentTestStateCreateInfoNV - Structure specifying representative fragment test

## C Specification

If the `pNext` chain of [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md) includes a
`VkPipelineRepresentativeFragmentTestStateCreateInfoNV` structure, then
that structure includes parameters controlling the representative fragment
test.

The `VkPipelineRepresentativeFragmentTestStateCreateInfoNV` structure is
defined as:

```c
typedef struct VkPipelineRepresentativeFragmentTestStateCreateInfoNV {
    VkStructureType    sType;
    const void*        pNext;
    VkBool32           representativeFragmentTestEnable;
} VkPipelineRepresentativeFragmentTestStateCreateInfoNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `representativeFragmentTestEnable` controls whether the
    representative fragment test is enabled.

## Description

If this structure is not included in the `pNext` chain,
`representativeFragmentTestEnable` is considered to be `VK_FALSE`,
and the representative fragment test is disabled.

If the active fragment shader does not specify the `EarlyFragmentTests`
execution mode, the representative fragment shader test has no effect, even
if enabled.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PIPELINE_REPRESENTATIVE_FRAGMENT_TEST_STATE_CREATE_INFO_NV`

### Structure Chaining
Extends the structure::
  * [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md)

## See Also

reflink:VK_NV_representative_fragment_test, `VkBool32`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineRepresentativeFragmentTestStateCreateInfoNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), [VkStructureType](VkStructureType.md).
